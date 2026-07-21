[简体中文](README.md) | [English](README_EN.md)

# toy_storage (Python Demo)

基于 `cpp/toy_storage_demo/toy_storage_demo.cpp` 的 Python 版本示例，使用 `python_sdk` 的 `BajieRobot.eco_*` 接口实现"玩具收纳"完整闭环。

## 功能概览

| 步骤 | 能力 |
|------|------|
| 1 | 搜索收纳筐：`eco_findObject` |
| 2 | 搜索玩具（过滤筐内）：`eco_findObject(filter_boxes=...)` |
| 3 | 手部观测：`eco_lookto(CameraType.ARM)` |
| 4 | 手臂拍照：`eco_captureImages(CameraType.ARM)` |
| 5 | OVD 检测玩具框：`eco_detect_objects` |
| 6 | 精准抓取：`eco_pick` |
| 7 | 头部观测收纳筐：`eco_lookto(CameraType.HEAD)` |
| 8 | 头部拍照：`eco_captureImages(CameraType.HEAD)` |
| 9 | PutWhere 摘要：`eco_put_where_summary` |
| 10 | 语义放置：`eco_place_in` |

## 重试策略

- 每轮先搜索收纳筐，再搜索玩具；搜索玩具时会用收纳筐位姿作为 `filter_boxes`，避免重复抓取筐内玩具。
- 抓取流程最多重试 3 次。每次重试都会重新执行手部观测、手臂拍照、OVD 检测和精准抓取。
- 放置流程最多重试 3 次。每次重试都会重新执行头部观测、头部拍照、PutWhere 摘要和语义放置。
- 抓取中遇到 36897/物体掉落时，仅判定为本次抓取尝试失败，继续进入下一次抓取重试。
- 若连续 3 次抓取失败或连续 3 次放置失败，流程抛出 `RobotMissionError` 并结束。
- 若搜索不到玩具，会执行 `eco_finishRobotPose`，然后正常结束收纳流程。

## 文件

- `toy_storage_demo.py`：CLI 入口（参数解析）
- `workflow.py`：流程编排（连接、循环、收尾）
- `planning.py`：搜索与位姿选择
- `execution.py`：观测、抓取、放置执行
- `models.py`：配置数据结构
- `errors.py`：异常定义

## 运行

在仓库根目录执行：

```bash
python3 bajie_demo/python/toy_storage/toy_storage_demo.py \
  --ws-url ws://10.10.10.12:9900/ \
  --max-rounds 1
```

## 常用参数

- `--ws-url`：机器人 WebSocket 地址，不传则走 SDK 默认配置。
- `--area-name`：可选语义区域名，不传表示全局搜索。
- `--user-id`：PutWhere 请求里的用户标识，默认 `toy_demo_user`。
- `--direction`：语义放置方向，默认 `里`。
- `--carrier`：PutWhere 的 `carrier` 字段，默认空串（贴近当前 C++ demo 行为）。
- `--carrier-direct`：PutWhere 的 `carrier_direct` 字段，默认空串。
- `--pick-index`：OVD 结果中用于抓取的目标索引，默认 `0`（第一项）。
- `--search-pose-index`：search 返回多位姿时的选择索引，默认 `-1`（最后一个，贴近 C++ 最终位姿）。
- `--max-rounds`：最大轮数，`0` 表示无限循环直到 Ctrl+C。
- `--connect-timeout-sec`：连接超时秒数，默认 `15`。

## 说明

- 文档风格与 `cpp_sdk/README.md` 保持一致，便于 C++/Python 示例对照。
- 本示例偏"流程打通"，若部署环境里的 OVD/PutWhere 服务策略不同，可调整标签词、`summary`、`carrier` 与 `carrier_direct` 等参数。
- 已对 mission 失败抛出的 `RuntimeError` 做统一包装，避免直接 traceback 中断流程。
