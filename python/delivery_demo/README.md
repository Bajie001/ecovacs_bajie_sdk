[简体中文](README.md) | [English](README_EN.md)

# delivery_demo (Python Demo)

Python 版本玩具配送示例，使用 `python_sdk` 的 `BajieRobot.eco_*` 接口实现"地面抓取玩具并配送到桌面放置"流程。

## 功能概览

| 步骤 | 能力 |
|------|------|
| 1 | 原地找玩具：`eco_findObject` |
| 2 | 手部观测：`eco_lookto(CameraType.ARM)` |
| 3 | 手部拍照：`eco_captureImages(CameraType.ARM)` |
| 4 | OVD 识别：`eco_detect_objects` |
| 5 | 精准抓取：`eco_pick` |
| 6 | 语义导航到桌子：`eco_navigateToSemanticArea` |
| 7 | 头部拍照：`eco_captureImages(CameraType.HEAD)` |
| 8 | PutWhere 推荐：`eco_put_where_summary` |
| 9 | 语义放置：`eco_place_with_view` |

## 重试策略

- 搜索不到玩具时，会执行 `eco_finishRobotPose`，然后正常结束配送流程。
- 抓取流程最多重试 3 次。每次重试都会重新执行手部观测、手部拍照、OVD 识别和精准抓取。
- 抓取中遇到 36897/物体掉落时，仅判定为本次抓取尝试失败，继续进入下一次抓取重试。
- 抓取成功后才会执行语义导航到桌子。
- 放置流程最多重试 3 次。每次重试都会重新执行头部拍照、PutWhere 推荐和语义放置。
- 若连续 3 次抓取失败或连续 3 次放置失败，流程抛出 `RobotMissionError` 并结束。

## 文件

- `delivery_demo.py`：CLI 入口（参数解析）
- `workflow.py`：流程编排（连接、单轮执行、收尾）
- `planning.py`：搜索与位姿选择
- `execution.py`：观测、抓取、导航、放置执行
- `models.py`：配置数据结构
- `errors.py`：异常定义

## 运行

在仓库根目录执行：

```bash
python3 bajie_demo/python/delivery_demo/delivery_demo.py \
  --ws-url ws://10.10.10.12:9900/
```

## 常用参数

- `--ws-url`：机器人 WebSocket 地址，不传则走 SDK 默认配置。
- `--user-id`：任务用户标识，默认 `delivery_demo_user`。
- `--table-area-name`：语义导航区域名，默认 `桌子`。
- `--place-direction`：语义放置方向，默认 `上`。
- `--pick-index`：OVD 结果中用于抓取的目标索引，默认 `0`（第一项）。
- `--search-pose-index`：search 返回多位姿时的选择索引，默认 `-1`（最后一个）。
- `--connect-timeout-sec`：连接超时，默认 `15` 秒。

## 说明

- 文档结构与 `toy_storage/README.md` 保持一致，便于两个 Python demo 横向对照。
- 当前目录已按 `shoe_sorting` 风格分层：`workflow/planning/execution/models/errors`。
- PutWhere 根地址由 SDK 根据 WebSocket 主机地址自动推导（默认 `http://<ws_host>:9527`），也可通过环境变量 `PUT_WHERE_BASE_URL` 覆盖。
- 当前放置请求使用空 `carrier` / `carrier_direct`，`summary` 为 `将玩具放到桌面上`。
- 已对 mission 失败抛出的 `RuntimeError` 做统一包装，避免直接 traceback 中断流程。
