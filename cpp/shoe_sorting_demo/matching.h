// SPDX-License-Identifier: Apache-2.0
#pragma once

#include <robot_sdk/robot_sdk.h>

#include <string>
#include <vector>

namespace shoe_sorting {

/// 自定义跨视图匹配（对应 Python matching.custom_match_obj_views）。
/// 6D pose 空间距离 + 长轴方向 + visual embedding 联合打分。
/// @return 匹配的臂图 bbox [x1,y1,x2,y2]；无匹配时返回空 vector。
std::vector<int> CustomMatchObjViews(
    const robot_sdk::ImageQueryNotifyData& head_image,
    const std::vector<int>& ref_bbox,
    const robot_sdk::ImageQueryNotifyData& arm_image,
    const std::vector<robot_sdk::ObjectDetection>& arm_items,
    const robot_sdk::RobotPos& robot_pos,
    float threshold = 0.10f);

}  // namespace shoe_sorting
