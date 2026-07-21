[简体中文](README.md) | [English](README_EN.md)

# toy_storage_demo (C++ Demo)

基于 `robot_sdk` 共享库的玩具收纳 C++ 示例，实现"搜索收纳筐、搜索玩具、抓取玩具并放入收纳筐"的闭环流程。

## 目录结构

```text
toy_storage_demo/
├── CMakeLists.txt          # 独立 CMake 构建配置
├── toy_storage_demo.cpp    # CLI 入口及完整业务流程
└── README.md               # 本文件
```

## 依赖

- Linux
- CMake 3.14+
- C++17 编译器
- `robot_sdk` 头文件与预编译动态库（默认使用 `../depend/`）

## 工作流程

1. 连接机器人技能服务：`robot_sdk::Client::Connect`
2. 准备姿态：`eco_RobotPreparePose`
3. 定位更新：`eco_MapRelocation`
4. 搜索收纳筐：`eco_Search`
5. 循环收纳玩具：
   - 搜索玩具：`eco_Search`，并用收纳筐位姿作为 `filter_boxes`
   - 手部观测玩具：`eco_LookTo(HAND)`
   - 手部拍照：`eco_ImageQuery(camera_type=1)`
   - OVD 检测玩具：`eco_DetectObjectsSimple`
   - 精准抓取：`eco_AccurateGrab`
   - 头部观测收纳筐：`eco_LookTo(HEAD)`
   - 头部拍照：`eco_ImageQuery(camera_type=2)`
   - PutWhere 推荐放置区域：`PutWhereWithError`
   - 放入收纳筐：`eco_PlaceIn`

## 重试策略

- 每轮搜索到玩具后，抓取流程最多重试 3 次。
- 每次抓取重试都会重新执行手部观测、手部拍照、OVD 检测和精准抓取。
- 抓取成功后，放置流程最多重试 3 次。
- 每次放置重试都会重新执行头部观测、头部拍照、PutWhere 和 `eco_PlaceIn`。
- 连续 3 次抓取失败或连续 3 次放置失败时，任务结束并返回失败。
- 已经搜索到过玩具后，下一轮再次搜索玩具失败会认为没有新玩具需要收纳，任务成功结束。
- 程序注册了 `SIGINT` / `SIGTERM`，运行中可通过 `Ctrl+C` 中断。

## 构建

### 在 `cpp/` 根目录构建

```bash
cd bajie_demo/cpp
make build              # 构建 x86（默认）
make build ARCH=arm     # 交叉编译 ARM
```

产物默认输出到：

```text
out/x86/toy_storage_demo
out/arm/toy_storage_demo
```

### 在本目录独立构建

```bash
cd bajie_demo/cpp/toy_storage_demo
cmake -S . -B build && cmake --build build
```

构建 ARM：

```bash
cmake -S . -B build -DARCH=arm && cmake --build build
```

如果 SDK 头文件和库不在默认位置，可指定：

```bash
cmake -S . -B build -DCPP_SDK_ROOT=/path/to/sdk && cmake --build build
```

## 运行

在 `cpp/` 根目录构建后运行：

```bash
./out/x86/toy_storage_demo
./out/x86/toy_storage_demo ws://10.10.10.12:9900/
```

在本目录独立构建后运行：

```bash
./build/bin/toy_storage_demo
./build/bin/toy_storage_demo ws://10.10.10.12:9900/
```

查看帮助：

```bash
./out/x86/toy_storage_demo --help
```

## 连接与环境变量

- 未传连接地址时，程序使用 `robot_sdk::eco_GetDefaultLinkUrl()`。
- 默认连接地址受 `ECO_ROBOT_HOST` 影响，通常连接机器人技能服务的 `9900` 端口。
- 程序会从传入的 WebSocket 地址中解析主机 IP，并自动设置 `ECO_ROBOT_HOST`，供 PutWhere / 感知 HTTP 服务使用。
- 若自动解析失败，可在运行前手动设置 `ECO_ROBOT_HOST`。

示例：

```bash
export ECO_ROBOT_HOST=10.10.10.12
```

## 说明

- 本 demo 只包含业务示例源码，通过 `robot_sdk::robot_sdk_prebuilt` 链接预编译 `librobot_sdk.so`。
- PutWhere 结果当前从 `carrier_bbox` 字段解析放置框。
- 若首次搜索玩具失败，程序会尝试执行结束姿态后按失败退出；若此前已经搜索到过玩具，则按成功结束。
