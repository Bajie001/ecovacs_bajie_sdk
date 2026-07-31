// SPDX-License-Identifier: Apache-2.0
#include "matching.h"

#include <algorithm>
#include <iostream>

#include <opencv2/core.hpp>
#include <opencv2/imgcodecs.hpp>
#include <opencv2/imgproc.hpp>

#include <robot_sdk/math_utils.h>

namespace shoe_sorting {
namespace {

// ---- 图像工具 ----

/// 从 base64 图像数据解码并裁剪 bbox 区域，再编码为 base64 PNG。
static std::string CropBboxToBase64Png(const std::string& image_data,
                                        const std::vector<int>& bbox) {
  std::vector<uint8_t> raw = robot_sdk::Base64Decode(image_data);
  cv::Mat img = cv::imdecode(raw, cv::IMREAD_COLOR);
  int x1 = std::max(0, bbox[0]), y1 = std::max(0, bbox[1]);
  int x2 = std::min(img.cols, bbox[2]), y2 = std::min(img.rows, bbox[3]);
  if (x2 <= x1 || y2 <= y1) return {};
  cv::Mat crop = img(cv::Rect(x1, y1, x2 - x1, y2 - y1));
  std::vector<uint8_t> png_buf;
  std::vector<int> png_params = {cv::IMWRITE_PNG_COMPRESSION, 3};
  cv::imencode(".png", crop, png_buf, png_params);
  return robot_sdk::Base64Encode(png_buf);
}

// ---- 数学工具 ----

static double CosineSimilarity(const std::vector<float>& a,
                                const std::vector<float>& b) {
  if (a.size() != b.size() || a.empty()) return 0.0;
  double dot = 0.0, na = 0.0, nb = 0.0;
  for (size_t i = 0; i < a.size(); ++i) {
    dot += static_cast<double>(a[i]) * static_cast<double>(b[i]);
    na += static_cast<double>(a[i]) * static_cast<double>(a[i]);
    nb += static_cast<double>(b[i]) * static_cast<double>(b[i]);
  }
  if (na < 1e-12 || nb < 1e-12) return 0.0;
  return dot / (std::sqrt(na) * std::sqrt(nb));
}

/// 物体长轴在 XOY 平面投影的单位方向 (dir_x, dir_y)。
/// 对应 Python matching._long_axis_xoy。
static bool LongAxisXOY(const std::vector<double>& R,
                         double len_x, double len_y, double len_z,
                         double& out_dir_x, double& out_dir_y) {
  struct Proj { double length, xoy_norm, wx, wy; };
  std::vector<Proj> projs;
  // 三条轴旋转到世界系
  double axes[3][3] = {{1,0,0},{0,1,0},{0,0,1}};
  double lens[3] = {len_x, len_y, len_z};
  for (int i = 0; i < 3; ++i) {
    if (lens[i] <= 0) continue;
    // R 为列主序 9 元素：R[0]=R11, R[3]=R12, R[6]=R13
    double wx = R[0]*axes[i][0] + R[3]*axes[i][1] + R[6]*axes[i][2];
    double wy = R[1]*axes[i][0] + R[4]*axes[i][1] + R[7]*axes[i][2];
    double xoy_norm = std::sqrt(wx*wx + wy*wy);
    projs.push_back({lens[i], xoy_norm, wx, wy});
  }
  if (projs.size() < 2) return false;
  // 移除 XOY 投影最小的（垂直轴）
  auto min_it = std::min_element(projs.begin(), projs.end(),
      [](const Proj& a, const Proj& b) { return a.xoy_norm < b.xoy_norm; });
  projs.erase(min_it);
  // 取剩余中最长的轴
  auto best = std::max_element(projs.begin(), projs.end(),
      [](const Proj& a, const Proj& b) { return a.length < b.length; });
  if (best->xoy_norm < 1e-9) return false;
  out_dir_x = best->wx / best->xoy_norm;
  out_dir_y = best->wy / best->xoy_norm;
  return true;
}

// ---- 特征提取 ----

struct ShoeFeature {
  ShoeFeature()
      : has_pos(false),
        pos_x(0),
        pos_y(0),
        pos_z(0),
        has_dir(false),
        dir_x(0),
        dir_y(0),
        embedding() {}

  bool has_pos;
  double pos_x;
  double pos_y;
  double pos_z;
  bool has_dir;
  double dir_x;
  double dir_y;
  std::vector<float> embedding;
};

/// 对一组 bbox 提取特征（位置 + 长轴方向 + visual embedding）。
/// 对应 Python matching._batch_extract_pose_and_emb。
static std::vector<ShoeFeature> ExtractFeatures(
    const robot_sdk::ImageQueryNotifyData& image,
    const std::vector<std::vector<int>>& bboxes,
    const robot_sdk::RobotPos& robot_pos) {
  size_t n = bboxes.size();
  std::vector<ShoeFeature> features(n);

  // 1. 裁剪 bbox 区域用于 embedding
  robot_sdk::ImageEmbeddingRequest emb_req;
  for (size_t i = 0; i < n; ++i) {
    auto png_b64 = CropBboxToBase64Png(image.rgb_image.data, bboxes[i]);
    if (!png_b64.empty()) emb_req.image_list.push_back(std::move(png_b64));
  }

  // 2. GetPose 获取 6D 位姿
  robot_sdk::GetPoseData gp;
  for (size_t i = 0; i < n; ++i) {
    robot_sdk::BboxItem fb;
    fb.id = static_cast<int>(i);
    fb.left_up_x = static_cast<float>(bboxes[i][0]);
    fb.left_up_y = static_cast<float>(bboxes[i][1]);
    fb.right_down_x = static_cast<float>(bboxes[i][2]);
    fb.right_down_y = static_cast<float>(bboxes[i][3]);
    gp.bbox.push_back(fb);
  }
  gp.rgb_image = image.rgb_image;
  gp.depth_image = image.depth_image;
  gp.tf_map = image.tf_goal;

  robot_sdk::GetPoseNotifyData result;
  bool pose_ok = (robot_sdk::eco_GetPose(gp, result).code == 0 &&
                  !result.pose_results.empty());

  if (pose_ok) {
    double cx = robot_pos.x, cy = robot_pos.y;
    double cos_yaw = std::cos(robot_pos.yaw), sin_yaw = std::sin(robot_pos.yaw);
    // base_footprint → map 的齐次旋转
    // R_yaw = [[cos_yaw, -sin_yaw, 0], [sin_yaw, cos_yaw, 0], [0, 0, 1]]

    for (size_t i = 0; i < result.pose_results.size() && i < n; ++i) {
      const auto& pr = result.pose_results[i];
      double px = static_cast<double>(pr.position.x);
      double py = static_cast<double>(pr.position.y);
      double pz = static_cast<double>(pr.position.z);

      // 将 orientation 转 rotation matrix
      std::vector<double> R = robot_sdk::QuatToRotMat(pr.orientation);
      std::string frame_id = pr.frame_id;

      if (frame_id != "map") {
        // base_footprint → map 变换
        features[i].pos_x = cos_yaw * px - sin_yaw * py + cx;
        features[i].pos_y = sin_yaw * px + cos_yaw * py + cy;
        features[i].pos_z = pz;
        // R = R_yaw @ R
        double new_R[9] = {
          cos_yaw * R[0] - sin_yaw * R[3],
          sin_yaw * R[0] + cos_yaw * R[3],
          R[6],
          cos_yaw * R[1] - sin_yaw * R[4],
          sin_yaw * R[1] + cos_yaw * R[4],
          R[7],
          cos_yaw * R[2] - sin_yaw * R[5],
          sin_yaw * R[2] + cos_yaw * R[5],
          R[8]
        };
        std::copy(new_R, new_R + 9, R.begin());
      } else {
        features[i].pos_x = px;
        features[i].pos_y = py;
        features[i].pos_z = pz;
      }
      features[i].has_pos = true;

      double dx = 0, dy = 0;
      if (LongAxisXOY(R, pr.box_length.x, pr.box_length.y, pr.box_length.z, dx, dy)) {
        features[i].has_dir = true;
        features[i].dir_x = dx;
        features[i].dir_y = dy;
      }
    }
  }

  // 3. 提取 visual embedding
  if (!emb_req.image_list.empty()) {
    std::vector<std::vector<float>> embeddings;
    std::string emb_err;
    if (robot_sdk::eco_ImageEmbeddingExtractSimple(emb_req, embeddings, emb_err)) {
      for (size_t i = 0; i < embeddings.size() && i < n; ++i)
        features[i].embedding = std::move(embeddings[i]);
    } else {
      std::cout << "    [matching] embedding 提取失败: " << emb_err << std::endl;
    }
  }

  return features;
}

/// 联合打分（空间距离 + 方向 + 视觉）。
/// 对应 Python matching._score_candidate。
static double ScoreCandidate(const ShoeFeature& head_ref,
                              const ShoeFeature& candidate) {
  const double kSpatialSigma = 0.8;
  const double kDirSigmaRad = 80.0 * M_PI / 180.0;
  const double kWSpatial = 0.40;
  const double kWDirection = 0.30;
  const double kWVisual = 0.30;

  double spatial_raw = 0.0;
  double dir_score = 1.0;
  double visual_raw = 0.0;

  if (head_ref.has_pos && candidate.has_pos) {
    double dx = head_ref.pos_x - candidate.pos_x;
    double dy = head_ref.pos_y - candidate.pos_y;
    double dz = head_ref.pos_z - candidate.pos_z;
    double dist = std::sqrt(dx*dx + dy*dy + dz*dz);
    spatial_raw = std::exp(-dist * dist / (2.0 * kSpatialSigma * kSpatialSigma));

    if (head_ref.has_dir && candidate.has_dir) {
      double dot = std::abs(head_ref.dir_x * candidate.dir_x +
                            head_ref.dir_y * candidate.dir_y);
      dot = std::max(-1.0, std::min(1.0, dot));
      double angle = std::acos(dot);
      dir_score = std::exp(-angle * angle / (2.0 * kDirSigmaRad * kDirSigmaRad));
    }
  }

  if (!head_ref.embedding.empty() && !candidate.embedding.empty()) {
    visual_raw = CosineSimilarity(head_ref.embedding, candidate.embedding);
  }

  return kWSpatial * spatial_raw + kWDirection * dir_score + kWVisual * visual_raw;
}

}  // namespace

// ======== CustomMatchObjViews ========

std::vector<int> CustomMatchObjViews(
    const robot_sdk::ImageQueryNotifyData& head_image,
    const std::vector<int>& ref_bbox,
    const robot_sdk::ImageQueryNotifyData& arm_image,
    const std::vector<robot_sdk::ObjectDetection>& arm_items,
    const robot_sdk::RobotPos& robot_pos,
    float threshold) {
  // 1. 提取头图参考框特征
  auto head_feats = ExtractFeatures(head_image, {ref_bbox}, robot_pos);
  if (head_feats.empty()) return {};
  const auto& head_ref = head_feats[0];
  if (!head_ref.has_pos && head_ref.embedding.empty()) return {};

  // 2. 构建臂图候选 bbox 列表
  std::vector<std::vector<int>> arm_bboxes;
  for (const auto& item : arm_items) {
    if (item.bbox.size() >= 4)
      arm_bboxes.push_back({item.bbox[0], item.bbox[1], item.bbox[2], item.bbox[3]});
  }
  if (arm_bboxes.empty()) return {};

  // 3. 提取臂图候选特征
  auto cand_feats = ExtractFeatures(arm_image, arm_bboxes, robot_pos);

  // 4. 打分，选最佳
  int best_idx = -1;
  double best_score = -1.0;
  for (size_t i = 0; i < cand_feats.size() && i < arm_bboxes.size(); ++i) {
    double score = ScoreCandidate(head_ref, cand_feats[i]);
    std::cout << "    [matching] candidate " << i << " score=" << score << std::endl;
    if (score > best_score) {
      best_score = score;
      best_idx = static_cast<int>(i);
    }
  }

  if (best_idx < 0 || best_score < static_cast<double>(threshold)) {
    std::cout << "    [matching] 无可信匹配 (best_score=" << best_score
              << " < threshold=" << threshold << ")" << std::endl;
    return {};
  }
  return arm_bboxes[static_cast<size_t>(best_idx)];
}

}  // namespace shoe_sorting
