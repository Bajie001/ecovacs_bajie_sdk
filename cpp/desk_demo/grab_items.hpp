// SPDX-License-Identifier: Apache-2.0
#pragma once

#include <filesystem>
#include <string>
#include <vector>

namespace grab_items {

inline const char kMarkerGrab[sizeof(u8"【可抓清单】")] = u8"【可抓清单】";
inline const char kMarkerExperience[sizeof(u8"【记忆经验】")] = u8"【记忆经验】";

/** 默认可抓清单（与 Python DEFAULT_GRAB_LIST 一致） */
std::vector<std::string> default_grab_list();

/** grab_items.md 默认路径：与 grab_items.cpp 同目录 */
std::filesystem::path default_grab_items_path();

/**
 * 读 grab_items.md（内容为 JSON 数组）；失败仅 stderr warning，返回默认清单，不抛异常。
 * path 为空时使用 default_grab_items_path()。
 */
std::vector<std::string> load_grab_list(const std::filesystem::path& path = {});

/**
 * 拼 plan/v2 的 memory_input：前缀【可抓清单】+ 可选【记忆经验】。
 * user_memory_experience 为用户 CLI 传入的经验（可空）。
 */
std::string build_memory_input_for_plan(
    const std::string& user_memory_experience = "",
    const std::vector<std::string>* grab_list = nullptr,
    const std::filesystem::path& grab_items_path = {});

}  // namespace grab_items
