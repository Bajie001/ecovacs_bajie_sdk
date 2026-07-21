[简体中文](README.md) | [English](README_EN.md)

# 八界机器人 SDK 小白入门旅程

这是一套面向初学者的 Jupyter Notebook 教程，参考
`python_sdk/out/八界机器人 SDK 开发文档（Python）v0.3.0.md` 编写。

教程路线：

1. 背景认知
2. 安装连接
3. 观察状态
4. 查询接口
5. 拍照检测
6. 导航和本体控制
7. 异步任务
8. 抓取放置最小闭环
9. 现有 demo 导读

每章都包含：

- 学习目标
- 机器人背景知识
- 可运行代码
- 结果解读
- 故障排查卡片
- 小练习

## 使用方式

首次使用建议先运行安装/检查脚本：

```bash
cd bajie_demo/python/beginner_journey
./install.sh
```

脚本会检查 Python 3.10、pip、Jupyter Notebook；如果缺少 Jupyter，会自动执行
`python3 -m pip install --user notebook` 安装。需要指定解释器时：

```bash
PYTHON_BIN=python3.10 ./install.sh
```

在 `bajie_demo/python/beginner_journey` 目录启动 Jupyter：

```bash
cd bajie_demo/python/beginner_journey
python3 -m jupyter notebook
```

建议按文件名前缀顺序学习：

- `README_课程导览.ipynb`
- `00_认识八界机器人与SDK.ipynb`
- `01_准备环境与安装SDK.ipynb`
- `02_第一次连接机器人.ipynb`
- `03_学会查接口和字段.ipynb`
- `04_机器人状态与安全检查.ipynb`
- `05_拍照与图像理解.ipynb`
- `06_开放词检测入门.ipynb`
- `07_导航与基础本体控制.ipynb`
- `08_同步任务_异步回调与任务控制.ipynb`
- `09_抓取放置最小闭环.ipynb`
- `10_进阶任务与现有Demo导读.ipynb`

## 安全默认值

所有会让机器人真实运动或执行任务的 cell 都默认关闭，例如：

- `CONNECT_ROBOT = False`
- `ENABLE_MOVE = False`
- `ENABLE_PICK = False`
- `ENABLE_PLACE = False`

运行前请先阅读对应说明，确认场地安全，再把开关改为 `True`。

## 重新生成 Notebook

Notebook 由 `generate_notebooks.py` 生成：

```bash
cd bajie_demo/python/beginner_journey
python3 generate_notebooks.py
```

公共辅助函数在 `helpers.py` 中，包括连接、断开、状态打印、图像显示和 bbox 可视化。

## 学习完成标准

学完后应能做到：

- 解释 SDK 为什么连接 Linux 板 IP，以及如何从机器人网页配置页面查询或设置。
- 使用 `python3 -m bajie_sdk -m eco_xxx` 和 `-t TypeName` 自助查询接口。
- 看懂 `MissionStatus.task_id`、`error_info.code`、`error_info.message`。
- 区分 HEAD/ARM 相机用途，并根据图像和 bbox 判断是否适合继续抓取。
- 按“连接 → 状态 → 感知 → 规划 → 执行”拆解 demo 和排查失败。
