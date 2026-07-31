// SPDX-License-Identifier: Apache-2.0
#pragma once

#include <string>

/** 固定文案语音播报（eco_Speech 非阻塞），失败不中断主流程。对齐 python/desk_demo/speech.py */
namespace speech {

inline constexpr char kRelocating[sizeof(u8"正在重定位")] = u8"正在重定位";
inline constexpr char kPreparePose[sizeof(u8"正在准备姿态")] = u8"正在准备姿态";
inline constexpr char kNavigating[sizeof(u8"正在导航")] = u8"正在导航";
inline constexpr char kRaising[sizeof(u8"正在升高")] = u8"正在升高";
inline constexpr char kHeadAngle[sizeof(u8"正在调整头部角度")] = u8"正在调整头部角度";
inline constexpr char kPerceiving[sizeof(u8"正在识别物品")] = u8"正在识别物品";
inline constexpr char kPlanning[sizeof(u8"正在规划")] = u8"正在规划";
inline constexpr char kExecution[sizeof(u8"开始整理")] = u8"开始整理";
inline constexpr char kGrabbing[sizeof(u8"正在抓取")] = u8"正在抓取";
inline constexpr char kPlacing[sizeof(u8"正在放置")] = u8"正在放置";
inline constexpr char kJudging[sizeof(u8"正在评判")] = u8"正在评判";
inline constexpr char kDone[sizeof(u8"整理完成")] = u8"整理完成";

void Speak(const std::string& text);

}  // namespace speech
