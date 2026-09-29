# 八界机器人 SDK 开发文档（C++）

**中文** | [English](README_EN.md)

- 本文档面向最终使用者，介绍如何获取并安装 `robot_sdk`（C++）、如何快速调用机器人能力，以及如何查看接口与字段说明。
- 目前为 SDK 的 **v3.0.0** 版本。
- 建议开发者选用 ubuntu 系统 x86_64 的 PC 进行开发及调试，其余环境可自行配置，本文以 ubuntu 系统为例进行讲解。

---

## 目录

- 1. 概述
    - 1.1 SDK 是什么
    - 1.2 连接地址
    - 1.3 建图前提
    - 1.4 SDK 技术栈

- 2. 环境要求
    - 2.1 系统与工具
    - 2.2 安装基础构建环境
    - 2.3 交叉编译工具（ARM）
    - 2.4 ARM 版 OpenCV 说明
    - 2.5 SDK 依赖文件

- 3. 获取交付包
    - 3.1 目录结构
    - 3.2 各目录用途

- 4. 构建及运行
    - 4.1 快速构建
    - 4.2 使用 CMake 直接构建
    - 4.3 ARM 交叉编译说明
    - 4.4 运行 demo
    - 4.5 清理构建产物

- 5. 快速开始
    - 5.1 连接与基础调用
    - 5.2 协作式取消（Ctrl+C 响应）
    - 5.3 关于 CLI
    - 5.4 常见 API 调用模式

- 6. `robot_sdk::eco_*` 接口一览（全量）

    - 6.1 感知
        - 6.1.1 `eco_DetectObjects`
        - 6.1.2 `eco_ImageEmbeddingExtract`
        - 6.1.3 `eco_FusedSimilarityHybrid`
        - 6.1.4 `eco_PairwiseMatch`
        - 6.1.5 `eco_ShoesIntentPlan`
        - 6.1.6 `eco_DeskIntentPlan`
        - 6.1.7 `eco_DeskIntentPerception`
        - 6.1.8 `eco_DeskIntentMatch`
        - 6.1.9 `eco_DeskIntentPrePerception`
        - 6.1.10 `eco_DeskIntentJudgeAction`
        - 6.1.11 `eco_PutWhere`

    - 6.2 建图与导航
        - 6.2.1 `eco_AutoMapCreate`
        - 6.2.2 `eco_SemanticMapCreate`
        - 6.2.3 `eco_SemanticMapManager`
        - 6.2.4 `eco_ChassisMove`
        - 6.2.5 `eco_PointNavigation`
        - 6.2.6 `eco_SemanticNavigation`
        - 6.2.7 `eco_DockDown`
        - 6.2.8 `eco_MapRelocation`
        - 6.2.9 `eco_Recharge`

    - 6.3 图像与位姿
        - 6.3.1 `eco_ImageQuery`
        - 6.3.2 `eco_GetPose`

    - 6.4 高层任务
        - 6.4.1 `eco_FindPerson`
        - 6.4.2 `eco_Search`
        - 6.4.3 `eco_RobotPreparePose`
        - 6.4.4 `eco_RobotEndingPose`
        - 6.4.5 `eco_LookTo`
        - 6.4.6 `eco_AccurateGrab`
        - 6.4.7 `eco_MatchObjViews`
        - 6.4.8 `eco_PickWithArmReview`
        - 6.4.9 `eco_AccuratePlace`
        - 6.4.10 `eco_PlaceWithView`
        - 6.4.11 `eco_PlaceIn`
        - 6.4.12 `eco_Speech`

    - 6.5 本体控制
        - 6.5.1 `eco_RobotHeightCtrl`
        - 6.5.2 `eco_RobotHeadCtrl`
        - 6.5.3 `eco_RobotArmCtrl`
        - 6.5.4 `eco_RobotPoseCtrl`
        - 6.5.5 `eco_GetArmCurrentPose`
        - 6.5.6 `eco_ArmMoveToPose`

    - 6.6 任务暂停/恢复/取消
        - 6.6.1 `eco_StopAll`
        - 6.6.2 `eco_PauseMission` / `eco_ResumeMission` / `eco_CancelMission`

    - 6.7 机器状态
        - 6.7.1 `eco_RobotInfo`
        - 6.7.2 `eco_RefreshRobotInfo`
        - 6.7.3 `eco_RobotWorkState` \~ `eco_RobotFurniture`
        - 6.7.4 `eco_RegisterRobotInfoCallback` / `eco_UnregisterRobotInfoCallback`

    - 6.8 C++ 文档额外接口
        - 6.8.1 `eco_GetDefaultLinkUrl`
        - 6.8.2 `eco_SetCancellationFlag`

- 7. 学习路径建议

- 8. 故障排查
    - 8.1 连接失败
    - 8.2 找不到动态库
    - 8.3 ARM 构建失败
    - 8.4 任务无法中断
    - 8.5 HTTP 返回空指针

---

## 1. 概述

在开始使用 SDK 之前，先了解以下关键概念。

### 1.1 SDK 是什么

`robot_sdk` 是八界机器人 C++ 开发套件，提供：
- **机身控制**：通过 WebSocket 连接机器人，控制移动、机械臂、导航等
- **感知能力**：通过 HTTP 调用视觉检测、VLM 等 AI 服务
- **状态查询**：获取机器人电量、位置、告警等实时状态

### 1.2 连接地址

|项目|说明|
|---|---|
|机身控制|WebSocket，默认 `ws://10.10.10.11:9900`|
|感知 HTTP 服务|从同一主机 IP 按端口拼接（OVD=`30081`, DeskIntent=`8555`, PutWhere=`9527`, ImgMatch=`6002`）|
|环境变量|使用 **`ECO_ROBOT_HOST`** 设置机器人 IP|
|默认 IP|`10.10.10.11`（以机器人屏幕底部 `http://10.10.10.11:17890` 显示的 IP 为准）|

**设置示例**：
```Bash
export ECO_ROBOT_HOST=192.168.1.100
```

### 1.3 建图前提

- **导航、语义区域、家具地图**相关能力通常需要先建图。可通过屏幕按钮、可视化平台或 `eco_AutoMapCreate` API 建图。
- **VLM 相关能力**需要先在机器人可视化平台配置页面设置 VLM API KEY。

### 1.4 SDK 技术栈

|项目|说明|
|---|---|
|命名空间|`robot_sdk`|
|开发语言|C++17|
|构建工具|CMake 3.14+|
|运行时|Linux（推荐 Ubuntu x86_64）|
|可选依赖|OpenCV 4.x（`shoe_sorting_demo` 图像处理与可视化需要）|
|内部依赖的系统库|Boost\(system\)、zlib、pthread|

---

## 2. 环境要求

### 2.1 系统与工具

- Linux（推荐 Ubuntu x86_64）
- CMake 3.14 及以上
- C++17 编译器（g++ 8+）
- `make`
- OpenCV 4.x（`shoe_sorting_demo` 的图像解码与可视化需要）
- 已准备好的 `robot_sdk` 头文件与动态库（由交付包 `depend/` 提供）

### 2.2 安装基础构建环境

本文以 Ubuntu x86_64 为例。若只在当前 PC 上构建并运行默认的 `x86` 版本，安装下面这些基础工具即可：

```Bash
sudo apt update
sudo apt install -y build-essential cmake make libopencv-dev
```

安装完成后可检查版本：

```Bash
cmake --version
g++ --version
make --version
pkg-config --modversion opencv4
```

### 2.3 交叉编译工具（ARM）

如果需要在 x86_64 PC 上构建给机器人运行的 `arm` 版本，即执行 `make build ARCH=arm` 或 CMake 中传入 `-DARCH=arm`，还需要额外安装 aarch64 交叉编译工具链：

```Bash
sudo apt install -y gcc-aarch64-linux-gnu g++-aarch64-linux-gnu
```

检查安装：

```Bash
aarch64-linux-gnu-g++ --version
```

> `aarch64-linux-gnu-g++` 不是默认 `x86` 构建的必需项，只有 `ARCH=arm` 交叉编译时才需要。若编译器不在 `PATH` 中，可在构建时通过 `CPP_SDK_ARM_C_COMPILER` 和 `CPP_SDK_ARM_CXX_COMPILER` 手动指定，见 4.3 ARM 交叉编译说明。

### 2.4 ARM 版 OpenCV 说明

交叉编译 `arm` 版本时，OpenCV 也需要使用目标架构的库。上面安装的 `libopencv-dev` 默认是宿主机 x86_64 版本，只能用于 `x86` 构建。如果需要构建 `shoe_sorting_demo` 的 `arm` 版本，请准备 ARM/aarch64 版本的 OpenCV。

如果使用 Ubuntu 多架构包，建议先模拟安装：

```Bash
sudo dpkg --add-architecture arm64
sudo apt update
apt-get install -s libopencv-dev:arm64
sudo apt install -y libopencv-dev:arm64
```

如果模拟结果显示会卸载现有 `amd64` OpenCV 包，建议改用独立目录安装自行交叉编译好的 OpenCV，构建时通过 `OpenCV_DIR` 指向 ARM 版 OpenCV 的 CMake 配置目录，见 4.3 ARM 交叉编译说明。

### 2.5 SDK 依赖文件

仓库默认已包含以下依赖（无需额外获取）：

- 头文件：`depend/include/robot_sdk/*.h`
- x86 动态库：`depend/lib/x86/librobot_sdk.so`（通过 `librobot_sdk.so.3` 指向 `librobot_sdk.so.3.0.0`）
- arm 动态库：`depend/lib/arm/librobot_sdk.so`（通过 `librobot_sdk.so.3` 指向 `librobot_sdk.so.3.0.0`）

---

## 3. 获取交付包

### 3.1 目录结构

```Plaintext
.
├── CMakeLists.txt
├── Makefile
├── cmake/
│   ├── robot_sdk_prebuilt.cmake
│   └── robot_sdk_target.cmake
├── delivery_demo/
│   ├── CMakeLists.txt
│   └── delivery_demo.cpp
├── desk_demo/
│   ├── CMakeLists.txt
│   └── desk_demo.cpp
├── toy_storage_demo/
│   ├── CMakeLists.txt
│   └── toy_storage_demo.cpp
├── shoe_sorting_demo/
│   ├── CMakeLists.txt
│   └── shoe_sorting_demo.cpp
└── depend/
    ├── include/robot_sdk/
    └── lib/
        ├── x86/
        └── arm/
```

### 3.2 各目录用途

|路径|用途|
|---|---|
|`depend/include/robot_sdk/`|SDK 公开头文件（`robot_sdk.h`、`robot_func.h`、`robot_info.h`、`ovd.h`、`types.h` 等）|
|`depend/lib/x86/librobot_sdk.so`|x86 动态库（版本 v3.0.0）|
|`depend/lib/arm/librobot_sdk.so`|ARM/aarch64 动态库（版本 v3.0.0）|
|`delivery_demo/`|玩具递送场景 demo|
|`desk_demo/`|桌面整理场景 demo|
|`toy_storage_demo/`|玩具收纳场景 demo|
|`shoe_sorting_demo/`|鞋子整理场景 demo（依赖 OpenCV）|
|`cmake/`|CMake 导入配置文件|

---

## 4. 构建及运行

### 4.1 快速构建

若没有特殊要求，使用 **快速构建** 即可。

默认构建 `x86`：

```Bash
make build
```

若想显式指定架构：

```Bash
make build ARCH=x86
make build ARCH=arm
```

构建产物输出到：

- `build/<arch>`：CMake 构建目录
- `out/<arch>`：可执行文件输出目录，自动打包运行所需的 `librobot_sdk.so*`

例如：

```Bash
out/x86/toy_storage_demo
out/x86/delivery_demo
out/x86/desk_demo
out/x86/shoe_sorting_demo
out/x86/librobot_sdk.so
out/x86/librobot_sdk.so.3
out/x86/librobot_sdk.so.3.0.0
```

`out/<arch>/` 整个目录可以作为自包含运行目录直接分发。

### 4.2 使用 CMake 直接构建

如果你不想通过 `Makefile` 快速构建，也可以直接调用 CMake：

构建 `x86`：

```Bash
cmake -S . -B build/x86 -DARCH=x86 -DCPP_SDK_OUTPUT_DIR=$PWD/out/x86
cmake --build build/x86
```

构建 `arm`：

```Bash
cmake -S . -B build/arm -DARCH=arm -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

### 4.3 ARM 交叉编译说明

当 `ARCH=arm` 时，工程会切换到 `aarch64-linux-gnu` 工具链。若编译器不在 `PATH` 中，可手动指定：

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DCPP_SDK_ARM_C_COMPILER=/path/to/aarch64-linux-gnu-gcc \
  -DCPP_SDK_ARM_CXX_COMPILER=/path/to/aarch64-linux-gnu-g++
cmake --build build/arm
```

`shoe_sorting_demo` 依赖 OpenCV。交叉编译时请确保 CMake 找到的是 ARM/aarch64 版本的 OpenCV，而不是宿主机 x86_64 版本。若使用自行准备的 ARM OpenCV，可显式指定：

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DOpenCV_DIR=/path/to/opencv-arm/lib/cmake/opencv4 \
  -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

如果 ARM OpenCV 安装在系统多架构目录中：

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DOpenCV_DIR=/usr/lib/aarch64-linux-gnu/cmake/opencv4 \
  -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

> 目标设备运行 `shoe_sorting_demo` 时也需要能找到 ARM/aarch64 版本的 OpenCV 动态库。可以在目标设备上安装对应 OpenCV 运行库，或随程序一起部署所需的 OpenCV `.so` 文件。

### 4.4 运行 demo

设置机器人地址（通过环境变量统一设置）：

```Bash
export ECO_ROBOT_HOST=10.10.10.11
```

各 demo 都支持可选的"连接地址"参数；未传参时，会使用 SDK 中获取连接地址的函数 `robot_sdk::eco_GetDefaultLinkUrl()`查看环境变量，未设置时默认为10.10.10.11。

运行玩具收纳：

```Bash
./out/x86/toy_storage_demo
./out/x86/toy_storage_demo ws://127.0.0.1:9900
```

程序运行中可通过 `Ctrl+C` 中断。

### 4.5 清理构建产物

```Bash
make clean
```

会删除 `build/` 和 `out/`。

---

## 5. 快速开始

### 5.1 连接与基础调用

以下是最简可运行示例：连接机器人、执行准备姿态、恢复结束姿态、断开连接。

```C++
#include <robot_sdk/robot_sdk.h>
#include <iostream>

int main() {
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode st = robot_sdk::eco_RobotPreparePose();
  if (st.code != 0) {
    std::cerr << "prepare failed: " << st.code << " " << st.msg << "\n";
    client.Disconnect();
    return 2;
  }

  st = robot_sdk::eco_RobotEndingPose();
  client.Disconnect();
  return st.code == 0 ? 0 : 3;
}
```

### 5.2 协作式取消（Ctrl+C 响应）

长时间任务需要响应中断时，使用 `eco_SetCancellationFlag` 配合信号处理：

```C++
#include <csignal>
#include <atomic>

std::atomic<bool> stop{false};

void signal_handler(int) { stop = true; }

int main() {
  std::signal(SIGINT, signal_handler);
  robot_sdk::eco_SetCancellationFlag(&stop);

  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  // 长时间任务 —— Ctrl+C 后内部等待尽快返回 code==4（interrupted）
  robot_sdk::ErrorCode st = robot_sdk::eco_AutoMapCreate(600000);

  client.Disconnect();
  return 0;
}
```

> 提示：`eco_SetCancellationFlag` 设置后，SDK 内部等待循环会在标志为 `true` 时尽快返回。这不替代机器人端任务取消——如需确保机器人任务停止，应配合 `eco_StopAll()` 或 `eco_CancelMission(task_id)`。

### 5.3 关于 CLI

**C++ SDK 当前不提供通用 CLI**（Python `python -m bajie_sdk ...` 的对应功能）。C++ 开发者建议：

- 直接运行交付 demo（见 4.4 运行 demo）
- 在 demo 或业务代码基础上，用 `main(int argc, char** argv)` 自行封装命令行入口
- 如需快速查询接口字段，可参考 Python SDK 的 CLI 用法（见 Python 开发文档）

### 5.4 常见 API 调用模式

所有 `eco_*` 任务接口（除 HTTP 感知能力外）都要求先建立连接：

```C++
auto& client = robot_sdk::Client::GetInstance();
client.Connect(robot_sdk::eco_GetDefaultLinkUrl());
// ... 调用任务接口 ...
client.Disconnect();
```

- 不限制超时时间的方法为，将超时参数设置为 `0`。
- 同步接口直接阻塞等待任务完成；异步接口（`*Async` 后缀）立即返回 `task_id`，通过回调接收结果。
- 大多数 `robot_func` 的对外接口都支持末尾可选参数 `timeout_ms`，默认值见 `kDefaultTaskCompletionTimeoutMs = 180000`（任务完成超时）和 `kDefaultTaskResponseTimeoutMs = 10000`（应答超时）。

---

## 6. `robot_sdk::eco_*` 接口一览（全量）

本节按功能模块组织 SDK 所有公开接口。各模块的接口说明包括：完整签名、字段说明、返回值说明。

> **使用提示**：
- 除 HTTP 能力（§6.1）外，大多数 `eco_*` 任务接口都要求先建立连接：`robot_sdk::Client::GetInstance().Connect(...)`。
- HTTP 感知接口（§6.1）不依赖 `Client::Connect`，默认访问 `ECO_ROBOT_HOST` 指定 IP 上的对应端口；所有 HTTP 接口都提供默认服务地址版本和带 `base_url` 的重载。

### 6.1 感知

以下 HTTP 感知能力不依赖 `Client::Connect(...)`。默认访问 `ECO_ROBOT_HOST` 指定 IP 上的对应端口；`base_url` 用于显式指定 HTTP 服务基地址，`timeout_ms` 默认 `10000`。

```Bash
export ECO_ROBOT_HOST=192.168.1.100
```

#### 6.1.1 `eco_DetectObjects`

**签名**（`ovd.h`）：

```C++
std::unique_ptr<DetectObjectsResponse> eco_DetectObjects(
    const DetectObjectsRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DetectObjectsResponse> eco_DetectObjects(
    const DetectObjectsRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DetectObjectsSimple(
    const DetectObjectsRequest& req,
    std::vector<ObjectDetection>& items,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DetectObjectsSimple(
    const DetectObjectsRequest& req,
    std::vector<ObjectDetection>& items,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

开放词汇检测（OVD / SHOE），默认访问 `/ovd`，也可通过 `req.entry` 切换到 `/shoe`。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req`|`DetectObjectsRequest`，字段见下表。|
|`items`|仅 Simple 版本使用，成功时输出检测结果。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**「****`req`****」子字段**：

|字段|说明|
|---|---|
|`rgb_image`|base64图片，可直接由`eco_ImageQuery`获取。|
|`labels`|待检测目标标签列表。|
|`position_region`|位置区域。|
|`payload`|承载物。|
|`ovd_property.color/shape/person`|颜色、形状、人物等属性约束。|
|`ovd_obj_thresh`|OVD 目标阈值，默认 `0.35`。|
|`box_obj_thresh`|框目标阈值，默认 `0.35`。|
|`entry`|服务端点，`OvdEndpoint::OVD` 对应 `/ovd`，`OvdEndpoint::SHOE` 对应 `/shoe`。|

**返回值**：

完整版本返回 `std::unique_ptr<DetectObjectsResponse>`：网络或解析失败时可能为 `nullptr`；非空时通过 `code` / `msg` 判断业务结果，成功时读取 `items` 和 `items_unknown`。Simple 版本返回 `bool`，`true` 表示成功。单个 `ObjectDetection` 包含 `index`、`uuid`、`name`、`bbox`（`[x1,y1,x2,y2]`）和 `ovd_property`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DetectObjectsRequest req;
  req.rgb_image = image.rgb_image.data;
  req.labels = {"玩具"};
  req.entry = robot_sdk::OvdEndpoint::OVD;

  std::unique_ptr<robot_sdk::DetectObjectsResponse> resp =
      robot_sdk::eco_DetectObjects(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", items=" << resp->items.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.2 `eco_ImageEmbeddingExtract`

**签名**（`img_match.h`）：

```C++
std::unique_ptr<ImageEmbeddingResponse> eco_ImageEmbeddingExtract(
    const ImageEmbeddingRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<ImageEmbeddingResponse> eco_ImageEmbeddingExtract(
    const ImageEmbeddingRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_ImageEmbeddingExtractSimple(
    const ImageEmbeddingRequest& req,
    std::vector<std::vector<float>>& embeddings,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_ImageEmbeddingExtractSimple(
    const ImageEmbeddingRequest& req,
    std::vector<std::vector<float>>& embeddings,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

图像特征提取。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.image_list`|图像 base64 列表。|
|`embeddings`|仅 Simple 版本使用，成功时输出向量列表。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<ImageEmbeddingResponse>`；Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::ImageEmbeddingRequest req;
  req.image_list = {image.rgb_image.data};

  std::unique_ptr<robot_sdk::ImageEmbeddingResponse> resp =
      robot_sdk::eco_ImageEmbeddingExtract(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code
            << ", embeddings=" << resp->embeddings.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.3 `eco_FusedSimilarityHybrid`

**签名**（`img_match.h`）：

```C++
std::unique_ptr<FusedSimilarityResponse> eco_FusedSimilarityHybrid(
    const HybridFusedSimRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<FusedSimilarityResponse> eco_FusedSimilarityHybrid(
    const HybridFusedSimRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_FusedSimilarityHybridSimple(
    const HybridFusedSimRequest& req,
    double& similarity,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_FusedSimilarityHybridSimple(
    const HybridFusedSimRequest& req,
    double& similarity,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

融合相似度计算。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.image_a`|可选图像输入 A。|
|`req.embedding_a`|可选向量输入 A。|
|`req.image_b`|可选图像输入 B。|
|`req.embedding_b`|可选向量输入 B。|
|`similarity`|仅 Simple 版本使用，成功时输出相似度。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<FusedSimilarityResponse>`；Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ImageQueryNotifyData arm_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code == 0) {
    ec = robot_sdk::eco_ImageQuery(robot_sdk::CameraType::ARM, arm_image, 30000);
  }
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::HybridFusedSimRequest req;
  req.image_a = head_image.rgb_image.data;
  req.image_b = arm_image.rgb_image.data;

  std::unique_ptr<robot_sdk::FusedSimilarityResponse> resp =
      robot_sdk::eco_FusedSimilarityHybrid(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code
            << ", similarity=" << resp->similarity << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.4 `eco_PairwiseMatch`

**签名**（`img_match.h`）：

```C++
std::unique_ptr<PairwiseResponse> eco_PairwiseMatch(
    const PairwiseRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<PairwiseResponse> eco_PairwiseMatch(
    const PairwiseRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_PairwiseMatchSimple(
    const PairwiseRequest& req,
    std::vector<PairwiseMatchedItem>& items,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_PairwiseMatchSimple(
    const PairwiseRequest& req,
    std::vector<PairwiseMatchedItem>& items,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

配对匹配。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.user_id`|可选用户标识。|
|`req.images`|图像与检测框集合。|
|`items`|仅 Simple 版本使用，成功时输出匹配结果。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<PairwiseResponse>`；Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = image.rgb_image.data;
  detect_req.labels = {"鞋"};
  detect_req.entry = robot_sdk::OvdEndpoint::SHOE;
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::PairwiseSceneImage scene;
  scene.image = image.rgb_image.data;
  for (const auto& det : detections->items) {
    robot_sdk::PairwiseItemBBox item;
    item.id = det.uuid.empty() ? std::to_string(det.index) : det.uuid;
    item.item = det.name;
    item.color = det.ovd_property.color;
    item.shape = det.ovd_property.shape;
    item.person = det.ovd_property.person;
    item.bbox = det.bbox;
    scene.items.push_back(item);
  }

  robot_sdk::PairwiseRequest req;
  req.user_id = "demo_user";
  req.images = {scene};

  std::unique_ptr<robot_sdk::PairwiseResponse> resp =
      robot_sdk::eco_PairwiseMatch(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", pairs=" << resp->data.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.5 `eco_ShoesIntentPlan`

**签名**（`shoes_intent.h`）：

```C++
std::unique_ptr<ShoesIntentPlanResponse> eco_ShoesIntentPlan(
    const ShoesIntentPlanRequest& req,
    bool move_all,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<ShoesIntentPlanResponse> eco_ShoesIntentPlan(
    const ShoesIntentPlanRequest& req,
    bool move_all,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_ShoesIntentPlanSimple(
    const ShoesIntentPlanRequest& req,
    bool move_all,
    std::vector<ShoesIntentStep>& steps,
    std::vector<ShoesIntentFinalBbox>& final_bboxes,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_ShoesIntentPlanSimple(
    const ShoesIntentPlanRequest& req,
    bool move_all,
    std::vector<ShoesIntentStep>& steps,
    std::vector<ShoesIntentFinalBbox>& final_bboxes,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

鞋子意图规划。`move_all=true` 时调用 `/v038/test/shoes_intent/plan` 生成全量整理方案；`move_all=false` 时调用 `/v038/test/shoes_intent/check` 检查鞋子是否需要调整。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req`|`ShoesIntentPlanRequest`，字段见下表。|
|`move_all`|`true` 表示生成全量整理方案；`false` 表示检查模式。|
|`steps`|仅 Simple 版本使用，成功时输出步骤序列。|
|`final_bboxes`|仅 Simple 版本使用，成功时输出最终布局。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**「****`req`****」子字段**：

|字段|说明|
|---|---|
|`shoes`|鞋子列表，每项包含 `bbox`、`pair_id` 和 `is_tilted`。|
|`shoes[].bbox`|单只鞋检测框，格式 `[xmin, ymin, xmax, ymax]`。|
|`shoes[].pair_id`|成双 ID；未配对可为 `0`。|
|`shoes[].is_tilted`|鞋子是否摆歪，仅 `move_all=false` 检查模式使用。|
|`place_line`|墙线点列，每点为 `[x, y]`。|
|`place_plane`|临时摆放区点列。|

**返回值**：

完整版本返回 `std::unique_ptr<ShoesIntentPlanResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `steps` 和 `final_bboxes`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = image.rgb_image.data;
  detect_req.labels = {"鞋"};
  detect_req.entry = robot_sdk::OvdEndpoint::SHOE;
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::ShoesIntentPlanRequest req;
  int pair_id = 1;
  for (const auto& det : detections->items) {
    robot_sdk::ShoesIntentShoeItem shoe;
    shoe.bbox = det.bbox;
    shoe.pair_id = pair_id++;
    shoe.is_tilted = false;
    req.shoes.push_back(shoe);
  }
  req.place_line = {{50, 300}, {300, 300}};
  req.place_plane = {{50, 320}, {300, 320}, {300, 420}, {50, 420}};

  std::unique_ptr<robot_sdk::ShoesIntentPlanResponse> resp =
      robot_sdk::eco_ShoesIntentPlan(req, true);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", steps=" << resp->steps.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.6 `eco_DeskIntentPlan`

**签名**（`desk_intent.h`）：

```C++
std::unique_ptr<DeskIntentPlanResponse> eco_DeskIntentPlan(
    const DeskIntentPlanRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DeskIntentPlanResponse> eco_DeskIntentPlan(
    const DeskIntentPlanRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPlanSimple(
    const DeskIntentPlanRequest& req,
    std::vector<DeskIntentPlanStep>& steps,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPlanSimple(
    const DeskIntentPlanRequest& req,
    std::vector<DeskIntentPlanStep>& steps,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

桌面物品摆放意图规划，返回带语义说明的逐步 `from_bbox` / `to_bbox`。`judge_input` 与 `memory_input` 为可选输入，分别用于桌面整理评估结果和用户历史偏好等记忆信息。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.image`|base64图像。|
|`req.user_input`|用户自然语言整理意图。|
|`req.perception`|桌面感知结果列表，每项包含 `name` 和 `bbox`。|
|`req.judge_input`|可选评估输入，例如"桌面中间区域需要留空"。|
|`req.memory_input`|可选记忆输入，例如"用户偏好将玩偶集中放在左侧"。|
|`steps`|仅 Simple 版本使用，成功时输出步骤序列。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<DeskIntentPlanResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `user_input`、`plan` 和 `steps`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentPerceptionRequest perception_req;
  perception_req.image = image.rgb_image.data;
  std::unique_ptr<robot_sdk::DeskIntentPerceptionResponse> perception =
      robot_sdk::eco_DeskIntentPerception(perception_req);
  if (!perception || perception->code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentPlanRequest req;
  req.image = image.rgb_image.data;
  req.user_input = "帮我把桌面整理整齐";
  req.perception = perception->objects;

  std::unique_ptr<robot_sdk::DeskIntentPlanResponse> resp =
      robot_sdk::eco_DeskIntentPlan(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", steps=" << resp->steps.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.7 `eco_DeskIntentPerception`

**签名**（`desk_intent.h`）：

```C++
std::unique_ptr<DeskIntentPerceptionResponse> eco_DeskIntentPerception(
    const DeskIntentPerceptionRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DeskIntentPerceptionResponse> eco_DeskIntentPerception(
    const DeskIntentPerceptionRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPerceptionSimple(
    const DeskIntentPerceptionRequest& req,
    std::vector<DeskIntentPerceptionObject>& objects,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPerceptionSimple(
    const DeskIntentPerceptionRequest& req,
    std::vector<DeskIntentPerceptionObject>& objects,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

桌面感知，返回桌面及物品名称与像素框。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.image`|base64图片。|
|`objects`|仅 Simple 版本使用，成功时输出物品列表，每项包含 `name` 和 `bbox`。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<DeskIntentPerceptionResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `objects`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentPerceptionRequest req;
  req.image = image.rgb_image.data;

  std::unique_ptr<robot_sdk::DeskIntentPerceptionResponse> resp =
      robot_sdk::eco_DeskIntentPerception(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code
            << ", objects=" << resp->objects.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.8 `eco_DeskIntentMatch`

**签名**（`desk_intent.h`）：

```C++
std::unique_ptr<DeskIntentMatchResponse> eco_DeskIntentMatch(
    const DeskIntentMatchRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DeskIntentMatchResponse> eco_DeskIntentMatch(
    const DeskIntentMatchRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentMatchSimple(
    const DeskIntentMatchRequest& req,
    std::vector<int>& out_bbox,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentMatchSimple(
    const DeskIntentMatchRequest& req,
    std::vector<int>& out_bbox,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

将头部相机图中的 bbox 映射到手部相机图像中的 bbox。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.arm_image`|手部相机图像 base64。|
|`req.base_image`|头部相机图像 base64。|
|`req.bbox`|头部相机图中待匹配框 `[x1, y1, x2, y2]`。|
|`out_bbox`|仅 Simple 版本使用，成功时输出手部相机图中的 4 元 bbox。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<DeskIntentMatchResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `bbox`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ImageQueryNotifyData arm_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code == 0) {
    ec = robot_sdk::eco_ImageQuery(robot_sdk::CameraType::ARM, arm_image, 30000);
  }
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentMatchRequest req;
  req.base_image = head_image.rgb_image.data;
  req.arm_image = arm_image.rgb_image.data;
  req.bbox = {100, 50, 300, 250};

  std::unique_ptr<robot_sdk::DeskIntentMatchResponse> resp =
      robot_sdk::eco_DeskIntentMatch(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", bbox_size=" << resp->bbox.size() << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.9 `eco_DeskIntentPrePerception`

**签名**（`desk_intent.h`）：

```C++
std::unique_ptr<DeskIntentPrePerceptionResponse> eco_DeskIntentPrePerception(
    const DeskIntentPrePerceptionRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DeskIntentPrePerceptionResponse> eco_DeskIntentPrePerception(
    const DeskIntentPrePerceptionRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPrePerceptionSimple(
    const DeskIntentPrePerceptionRequest& req,
    double& angle,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentPrePerceptionSimple(
    const DeskIntentPrePerceptionRequest& req,
    double& angle,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

桌面预感知，根据多张不同头部角度的图片推荐桌面视野最大的头部摄像机角度。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req.images`|输入图片列表，每项包含 `image_base64` 和拍摄角度 `angle`。|
|`angle`|仅 Simple 版本使用，成功时输出推荐角度。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

完整版本返回 `std::unique_ptr<DeskIntentPrePerceptionResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `angle`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotHeadCtrlData head;
  head.value = 0.3f;
  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotHeadCtrl(head, 30000);

  robot_sdk::ImageQueryNotifyData view1;
  if (ec.code == 0) {
    ec = robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, view1, 30000);
  }

  head.value = 0.8f;
  if (ec.code == 0) {
    ec = robot_sdk::eco_RobotHeadCtrl(head, 30000);
  }

  robot_sdk::ImageQueryNotifyData view2;
  if (ec.code == 0) {
    ec = robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, view2, 30000);
  }
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentPrePerceptionRequest req;
  req.images = {{view1.rgb_image.data, 0.3}, {view2.rgb_image.data, 0.8}};

  std::unique_ptr<robot_sdk::DeskIntentPrePerceptionResponse> resp =
      robot_sdk::eco_DeskIntentPrePerception(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code << ", angle=" << resp->angle << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.10 `eco_DeskIntentJudgeAction`

**签名**（`desk_intent.h`）：

```C++
std::unique_ptr<DeskIntentJudgeActionResponse> eco_DeskIntentJudgeAction(
    const DeskIntentJudgeActionRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<DeskIntentJudgeActionResponse> eco_DeskIntentJudgeAction(
    const DeskIntentJudgeActionRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentJudgeActionSimple(
    const DeskIntentJudgeActionRequest& req,
    bool& is_tidy,
    std::string& reason,
    double& score,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_DeskIntentJudgeActionSimple(
    const DeskIntentJudgeActionRequest& req,
    bool& is_tidy,
    std::string& reason,
    double& score,
    std::string& error_msg,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

桌面整理结果判定，对应 Python `eco_vlm_judge`：输入整理后的桌面图片与用户原始需求，判断是否符合整理目标。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req`|`DeskIntentJudgeActionRequest`，字段见下表。|
|`is_tidy`|仅 Simple 版本使用，成功时输出是否符合整理需求。|
|`reason`|仅 Simple 版本使用，成功时输出判定原因。|
|`score`|仅 Simple 版本使用，成功时输出评分。|
|`error_msg`|仅 Simple 版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**「****`req`****」子字段**：

|字段|说明|
|---|---|
|`tidy_image`|base64图片 。|
|`user_input`|用户原始整理需求。|

**返回值**：

完整版本返回 `std::unique_ptr<DeskIntentJudgeActionResponse>`：非空时通过 `code` / `msg` 判断业务结果，成功时读取 `is_tidy`、`reason` 和 `score`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData tidy_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, tidy_image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DeskIntentJudgeActionRequest req;
  req.tidy_image = tidy_image.rgb_image.data;
  req.user_input = "帮我把桌面整理整齐";

  std::unique_ptr<robot_sdk::DeskIntentJudgeActionResponse> resp =
      robot_sdk::eco_DeskIntentJudgeAction(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code
            << ", is_tidy=" << resp->is_tidy
            << ", score=" << resp->score << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

#### 6.1.11 `eco_PutWhere`

**签名**（`put_where.h`）：

```C++
std::unique_ptr<PutWhereResponse> eco_PutWhere(
    const PutWhereRequest& req,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
std::unique_ptr<PutWhereResponse> eco_PutWhere(
    const PutWhereRequest& req,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_PutWhereSimple(
    const PutWhereRequest& req,
    std::string& final_answer,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_PutWhereSimple(
    const PutWhereRequest& req,
    std::string& final_answer,
    const std::string& base_url,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

放置推荐，返回完整响应结构。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`req`|`PutWhereRequest`，字段见下表。|
|`final_answer`|仅 Simple 版本使用，成功时输出最终推荐文本。|
|`timeout_ms`|HTTP 超时毫秒。|

**「****`req`****」子字段**：

|字段|说明|
|---|---|
|`carrier`|承载物名称或描述。|
|`carrier_direct`|承载物方向信息。|
|`image`|base64图片。|
|`image_height`|图像高。|
|`image_width`|图像宽。|
|`placeholder`|要放置的物品名。|
|`summary`|摘要信息， 例如"把玩具放到桌子上"。不能为空。|

**返回值**：

完整版本返回 `std::unique_ptr<PutWhereResponse>`：网络或解析失败时可能为 `nullptr`；非空时通过 `code` / `msg` 判断业务结果，成功时读取 `final_answer`。Simple 版本返回 `bool`，`true` 表示成功。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData scene;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, scene, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::PutWhereRequest req;
  req.carrier = "桌子";
  req.image = scene.rgb_image.data;
  req.placeholder = "玩具";
  req.summary = "把玩具放到桌子上";

  std::unique_ptr<robot_sdk::PutWhereResponse> resp =
      robot_sdk::eco_PutWhere(req);
  client.Disconnect();
  if (!resp) return 1;
  std::cout << "code=" << resp->code
            << ", answer=" << resp->final_answer << std::endl;
  return resp->code == 0 ? 0 : 1;
}
```

### 6.2 建图与导航

本节接口需要先 `Client::Connect(...)`。

#### 6.2.1 `eco_AutoMapCreate`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_AutoMapCreate(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_AutoMapCreateAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

自动建图任务。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒，默认 `180000`。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_AutoMapCreate(600000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.2 `eco_SemanticMapCreate`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_SemanticMapCreate(
    const SemanticMapCreateData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_SemanticMapCreateAsync(
    const SemanticMapCreateData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

语义建图任务。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.area_info`|语义区域列表，每项包含 `area_id`、`area_name`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::SemanticMapCreateData data;
  data.area_info = {{"living_room", "客厅"}, {"toy_area", "玩具区"}};

  robot_sdk::ErrorCode ec = robot_sdk::eco_SemanticMapCreate(data, 180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.3 `eco_SemanticMapManager`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_SemanticMapManager(
    const SemanticMapManagerData& data,
    SemanticMapManagerNotifyData* notify_out,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_SemanticMapManagerAsync(
    const SemanticMapManagerData& data,
    std::string& out_task_id,
    SemanticMapManagerCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

语义地图对象增删改查。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.cmd`|管理命令，`0` 添加，`1` 查询，`2` 修改，`4` 删除。|
|`data.object_info`|地图对象信息，包含 `id`、`model_level`、`mssid`、`model_name`、`name`、`content`、`direction` 等字段。|
|`notify_out`|仅同步版本使用，输出 `objects_info`，可传 `nullptr`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，回调 `ErrorCode` 和 `SemanticMapManagerNotifyData`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::FurnitureInfo furniture;
  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotFurniture(furniture);
  if (ec.code != 0 || furniture.info.empty()) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::SemanticMapManagerData data;
  data.cmd = 1;
  data.object_info.id = furniture.info.front().fid;

  robot_sdk::SemanticMapManagerNotifyData notify;
  ec = robot_sdk::eco_SemanticMapManager(data, &notify, 30000);
  std::cout << "code=" << ec.code
            << ", objects=" << notify.objects_info.size() << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.4 `eco_ChassisMove`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_ChassisMove(
    const ChassisMoveData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_ChassisMoveAsync(
    const ChassisMoveData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

底盘移动控制。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.move_distance`|移动距离，单位米。|
|`data.move_angle`|旋转角度，单位弧度。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ChassisMoveData data;
  data.move_distance = 0.2f;
  data.move_angle = 0.0f;

  robot_sdk::ErrorCode ec = robot_sdk::eco_ChassisMove(data, 30000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.5 `eco_PointNavigation`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_PointNavigation(
    const PointNavigationData& nav_data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_PointNavigationAsync(
    const PointNavigationData& nav_data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

定点导航。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`nav_data.x`|目标 `x` 坐标，单位米。|
|`nav_data.y`|目标 `y` 坐标，单位米。|
|`nav_data.yaw`|目标朝向，单位弧度。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::PointNavigationData nav;
  nav.x = 1.0f;
  nav.y = 2.0f;
  nav.yaw = 0.0f;

  robot_sdk::ErrorCode ec = robot_sdk::eco_PointNavigation(nav, 180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.6 `eco_SemanticNavigation`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_SemanticNavigation(
    const SemanticNavigationData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_SemanticNavigationAsync(
    const SemanticNavigationData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

语义导航。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.area_id`|语义区域 ID。|
|`data.area_name`|语义区域名称。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::SemanticNavigationData nav;
  nav.area_name = "客厅";

  robot_sdk::ErrorCode ec = robot_sdk::eco_SemanticNavigation(nav, 180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.7 `eco_DockDown`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_DockDown(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_DockDownAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

下桩。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_DockDown(180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.8 `eco_MapRelocation`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_MapRelocation(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_MapRelocationAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

地图重定位。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_MapRelocation(120000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.2.9 `eco_Recharge`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_Recharge(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RechargeAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

回充。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_Recharge(180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.3 图像与位姿

本节接口需要先 `Client::Connect(...)`。

#### 6.3.1 `eco_ImageQuery`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_ImageQuery(
    const ImageQueryData& data,
    ImageQueryNotifyData& result,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_ImageQueryAsync(
    const ImageQueryData& data,
    std::string& out_task_id,
    ImageQueryCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

图像采集。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.camera_type` / `camera_type`|相机类型：`CameraType::ARM` 手臂相机，`CameraType::HEAD` 头部相机。|
|`result`|仅同步版本使用，输出 `rgb_image`、`depth_image`、`tf_goal`、`camera_info_k`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，回调 `ErrorCode` 和 `ImageQueryNotifyData`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  std::cout << "code=" << ec.code
            << ", rgb_size=" << image.rgb_image.data.size() << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.3.2 `eco_GetPose`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_GetPose(
    const GetPoseData& data,
    GetPoseNotifyData& notify_out,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_GetPoseAsync(
    const GetPoseData& data,
    std::string& out_task_id,
    GetPoseCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

位姿解算。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.bbox`|2D 框列表。|
|`data.rgb_image`|RGB 图像。|
|`data.depth_image`|深度图像。|
|`data.tf_map`|地图坐标系下的位姿信息。|
|`notify_out`|仅同步版本使用，输出 `pose_results`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，回调 `ErrorCode` 和 `GetPoseNotifyData`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, image, 30000);
  if (ec.code != 0) return 1;

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = image.rgb_image.data;
  detect_req.labels = {"玩具"};
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::GetPoseData data;
  data.rgb_image = image.rgb_image;
  data.depth_image = image.depth_image;
  data.tf_map = image.tf_goal;
  const auto& bbox = detections->items.front().bbox;
  data.bbox = {{detections->items.front().index,
                static_cast<float>(bbox[0]),
                static_cast<float>(bbox[1]),
                static_cast<float>(bbox[2]),
                static_cast<float>(bbox[3])}};

  robot_sdk::GetPoseNotifyData result;
  ec = robot_sdk::eco_GetPose(data, result, 30000);
  std::cout << "code=" << ec.code
            << ", poses=" << result.pose_results.size() << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.4 高层任务

本节接口需要先 `Client::Connect(...)`。

#### 6.4.1 `eco_FindPerson`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_FindPerson(
    const FindPersonData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_FindPersonAsync(
    const FindPersonData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

找人任务。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.user_name`|用户名。|
|`data.user_id`|用户 ID。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::FindPersonData data;
  data.user_name = "张三";

  robot_sdk::ErrorCode ec = robot_sdk::eco_FindPerson(data, 180000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.2 `eco_Search`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_Search(
    const SearchData& search_data,
    BoxData& result,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_SearchAsync(
    const SearchData& search_data,
    std::string& out_task_id,
    SearchCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

搜索物体。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`search_data.object`|物体语义描述，包含 `item`、`color`、`shape`。|
|`search_data.filter_boxes`|过滤盒列表。|
|`search_data.area`|区域约束，包含 `area_id`、`area_name`。|
|`result`|仅同步版本使用，输出匹配到的 `BoxData`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，回调 `ErrorCode` 和 `BoxData`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::SearchData search;
  search.object.item = "玩具";
  search.area.area_name = "玩具收纳区";

  robot_sdk::BoxData result;
  robot_sdk::ErrorCode ec = robot_sdk::eco_Search(search, result, 180000);
  std::cout << "code=" << ec.code
            << ", frame_id=" << result.frame_id << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.3 `eco_RobotPreparePose`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotPreparePose(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotPreparePoseAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机身准备姿态。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotPreparePose(60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.4 `eco_RobotEndingPose`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotEndingPose(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotEndingPoseAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机身结束姿态。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotEndingPose(60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.5 `eco_LookTo`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_LookTo(
    LookToTarget target,
    const BoxData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_LookToAsync(
    LookToTarget target,
    const BoxData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

观测对准（`hand_observe` / `head_observe`），通过 `target` 指定手部或头部。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`target`|观测执行部位，`LookToTarget::HAND` 表示手部，`LookToTarget::HEAD` 表示头部。|
|`data.position/orientation/box_length/frame_id`|观测目标 6D box。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code != 0) {
    client.Disconnect();
    return 1;
  }

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = head_image.rgb_image.data;
  detect_req.labels = {"玩具"};
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  const auto& bbox = detections->items.front().bbox;
  robot_sdk::GetPoseData pose_req;
  pose_req.rgb_image = head_image.rgb_image;
  pose_req.depth_image = head_image.depth_image;
  pose_req.tf_map = head_image.tf_goal;
  pose_req.bbox = {{detections->items.front().index,
                    static_cast<float>(bbox[0]),
                    static_cast<float>(bbox[1]),
                    static_cast<float>(bbox[2]),
                    static_cast<float>(bbox[3])}};

  robot_sdk::GetPoseNotifyData pose_result;
  ec = robot_sdk::eco_GetPose(pose_req, pose_result, 30000);
  if (ec.code != 0 || pose_result.pose_results.empty()) {
    client.Disconnect();
    return 1;
  }

  const auto& pose = pose_result.pose_results.front();
  robot_sdk::BoxData box;
  box.frame_id = pose.frame_id;
  box.position = pose.position;
  box.orientation = pose.orientation;
  box.box_length = pose.box_length;

  ec = robot_sdk::eco_LookTo(robot_sdk::LookToTarget::HAND, box, 60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.6 `eco_AccurateGrab`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_AccurateGrab(
    const AccurateGrabData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_AccurateGrabAsync(
    const AccurateGrabData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

精准抓取。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.rgb_image`|RGB 图像。|
|`data.depth_image`|深度图像。|
|`data.tf_goal`|坐标系位姿。|
|`data.bbox`|抓取目标框。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData arm_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::ARM, arm_image, 30000);
  if (ec.code != 0) return 1;

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = arm_image.rgb_image.data;
  detect_req.labels = {"玩具"};
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  const auto& det = detections->items.front();
  const auto& bbox = det.bbox;

  robot_sdk::AccurateGrabData data;
  data.rgb_image = arm_image.rgb_image;
  data.depth_image = arm_image.depth_image;
  data.tf_goal = arm_image.tf_goal;
  data.bbox = {det.name,
               static_cast<float>(bbox[0]),
               static_cast<float>(bbox[1]),
               static_cast<float>(bbox[2]),
               static_cast<float>(bbox[3])};

  ec = robot_sdk::eco_AccurateGrab(data, 300000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.7 `eco_MatchObjViews`

**签名**（`img_match.h`）：

```C++
bool eco_MatchObjViews(
    const ImageQueryNotifyData& head_image,
    const std::vector<int>& ref_bbox,
    const ImageQueryNotifyData& arm_image,
    const std::vector<ObjectDetection>& arm_items,
    ObjectDetection& out,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
bool eco_MatchObjViews(
    const ImageQueryNotifyData& head_image,
    const std::vector<int>& ref_bbox,
    const ImageQueryNotifyData& arm_image,
    const std::vector<ObjectDetection>& arm_items,
    ObjectDetection& out,
    std::string& error_msg,
    int timeout_ms = kDefaultHttpRequestTimeoutMs);
```

**概述**：

跨视角目标匹配：根据头部视角参考 bbox、手臂视角图像和手臂视角检测结果，选出同一物体。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`head_image`|头部相机 RGBD 图，通常来自 `eco_ImageQuery(CameraType::HEAD)`。|
|`ref_bbox`|头部相机图中的参考框，`[x1,y1,x2,y2]`。|
|`arm_image`|手臂相机 RGBD 图，通常来自 `eco_ImageQuery(CameraType::ARM)`。|
|`arm_items`|手臂视角检测结果，元素类型为 `ObjectDetection`。|
|`out`|成功时输出匹配到的手臂视角目标。|
|`error_msg`|带错误信息版本使用，失败时输出错误描述。|
|`timeout_ms`|HTTP 超时毫秒。|

**返回值**：

`bool`：`true` 表示匹配成功，匹配结果写入 `out`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ImageQueryNotifyData arm_image;
  if (robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000).code != 0)
    return 1;
  if (robot_sdk::eco_ImageQuery(robot_sdk::CameraType::ARM, arm_image, 30000).code != 0)
    return 1;

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = arm_image.rgb_image.data;
  detect_req.labels = {"玩具"};
  std::vector<robot_sdk::ObjectDetection> arm_items;
  std::string error_msg;
  if (!robot_sdk::eco_DetectObjectsSimple(detect_req, arm_items, error_msg)) return 1;

  robot_sdk::ObjectDetection matched;
  const bool ok = robot_sdk::eco_MatchObjViews(
      head_image, {100, 120, 220, 260}, arm_image, arm_items, matched, error_msg);
  std::cout << "ok=" << ok << ", name=" << matched.name << std::endl;

  client.Disconnect();
  return ok ? 0 : 1;
}
```

#### 6.4.8 `eco_PickWithArmReview`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_PickWithArmReview(
    const ImageQueryNotifyData& view,
    const BoundingBox& object_bbox,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_PickWithArmReviewAsync(
    const ImageQueryNotifyData& view,
    const BoundingBox& object_bbox,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

带手臂复核的抓取复合流程：先按参考视角 bbox 做手部观测，再用手臂相机重拍、OVD 重检、跨视角匹配，最后执行 `eco_AccurateGrab`。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`view`|参考视角图像，通常为头部相机 `eco_ImageQuery(CameraType::HEAD)` 结果。|
|`object_bbox`<br>|参考视角目标框；`name` 用作手臂图 OVD label，空串时会默认设置为 `object`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|任务完成超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code != 0) return 1;

  robot_sdk::DetectObjectsRequest detect_req;
  detect_req.rgb_image = head_image.rgb_image.data;
  detect_req.labels = {"玩具"};
  std::unique_ptr<robot_sdk::DetectObjectsResponse> detections =
      robot_sdk::eco_DetectObjects(detect_req);
  if (!detections || detections->code != 0 || detections->items.empty()) {
    client.Disconnect();
    return 1;
  }

  const auto& det = detections->items.front();
  const auto& box = det.bbox;
  robot_sdk::BoundingBox bbox{det.name,
                              static_cast<float>(box[0]),
                              static_cast<float>(box[1]),
                              static_cast<float>(box[2]),
                              static_cast<float>(box[3])};
  ec = robot_sdk::eco_PickWithArmReview(head_image, bbox, 300000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.9 `eco_AccuratePlace`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_AccuratePlace(
    const AccuratePlaceData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_AccuratePlaceAsync(
    const AccuratePlaceData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

精准放置。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.object`|物体语义描述。|
|`data.position`|放置位置。|
|`data.orientation`|放置姿态。|
|`data.box_length`|目标尺寸。|
|`data.frame_id`|目标坐标系。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::AccuratePlaceData data;
  data.object.item = "玩具";
  data.frame_id = "map";
  data.position = {1.0, 2.0, 0.0};
  data.box_length = {0.12, 0.1, 0.05};

  robot_sdk::ErrorCode ec = robot_sdk::eco_AccuratePlace(data, 300000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.10 `eco_PlaceWithView`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_PlaceWithView(
    const ImageQueryNotifyData& view,
    const std::vector<float>& place_ref,
    bool recapture_place = false,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_PlaceWithViewAsync(
    const ImageQueryNotifyData& view,
    const std::vector<float>& place_ref,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_PlaceWithViewAsync(
    const ImageQueryNotifyData& view,
    const std::vector<float>& place_ref,
    bool recapture_place,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

按头部视角像素点或像素框执行放置：默认走 `semantic_place`，设置 `recapture_place=true` 时将像素反投影为 3D 后执行 `accurate_place`。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`view`|头部相机 RGBD 图，通常来自 `eco_ImageQuery(CameraType::HEAD)`。|
|`place_ref`|长度 2 表示像素点 `[x,y]`；长度 4 表示像素框 `[x1,y1,x2,y2]`，内部取中心点。|
|`recapture_place`|`false` 表示按 `semantic_place` 执行；`true` 表示像素反投影后按 `accurate_place` 执行。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code != 0) return 1;

  ec = robot_sdk::eco_PlaceWithView(head_image, {153.0f, 230.0f, 403.0f, 384.0f});
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.11 `eco_PlaceIn`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_PlaceIn(
    const ImageQueryNotifyData& view,
    const std::vector<float>& carrier_bbox,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_PlaceInAsync(
    const ImageQueryNotifyData& view,
    const std::vector<float>& carrier_bbox,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

容器内推荐放置：取 `carrier_bbox` 前 4 项作为容器框，按 `semantic_place` 的"里"协议执行放入。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`view`|头部相机 RGBD 图，通常来自 `eco_ImageQuery(CameraType::HEAD)`。|
|`carrier_bbox`|容器框，至少 4 个数，按 `[x1,y1,x2,y2]` 使用。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|任务完成超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ImageQueryNotifyData head_image;
  robot_sdk::ErrorCode ec =
      robot_sdk::eco_ImageQuery(robot_sdk::CameraType::HEAD, head_image, 30000);
  if (ec.code != 0) return 1;

  ec = robot_sdk::eco_PlaceIn(head_image, {153.0f, 230.0f, 403.0f, 384.0f});
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.4.12 `eco_Speech`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_Speech(const std::string& text);
```

**概述**：

机器人 app 语音播报。适合在 demo 流程结束、任务异常或需要现场提示时输出文本转语音内容。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`text`|需要播报的文本内容。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_Speech("请让一让");
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.5 本体控制

本节接口需要先 `Client::Connect(...)`。

#### 6.5.1 `eco_RobotHeightCtrl`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotHeightCtrl(
    const RobotHeightCtrlData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotHeightCtrlAsync(
    const RobotHeightCtrlData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机身高度控制。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.value`|高度值，范围 `[0, 0.44]` 米。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotHeightCtrlData data;
  data.value = 0.22f;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotHeightCtrl(data, 60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.5.2 `eco_RobotHeadCtrl`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotHeadCtrl(
    const RobotHeadCtrlData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotHeadCtrlAsync(
    const RobotHeadCtrlData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机身头部控制。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.value`|头部角度，范围 `[0, 1.3]` 弧度。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotHeadCtrlData data;
  data.value = 0.83f;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotHeadCtrl(data, 60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.5.3 `eco_RobotArmCtrl`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotArmCtrl(
    const RobotArmCtrlData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotArmCtrlAsync(
    const RobotArmCtrlData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机身手臂控制。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.mode`|控制模式，常见值：`2` 归位，`6` 夹爪打开，`7` 夹爪关闭，`9` 开箱姿态，`40` 维护姿态。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotArmCtrlData data;
  data.mode = 2;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotArmCtrl(data, 60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.5.4 `eco_RobotPoseCtrl`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_RobotPoseCtrl(
    const RobotPoseCtrlData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotPoseCtrlAsync(
    const RobotPoseCtrlData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

机械臂 pose 控制。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.object_pose`|目标 pose 列表，每项包含 `frame_id`、`position`、`orientation`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotPoseItem pose;
  pose.frame_id = "arm_camera_color_optical_frame";
  pose.position = {0.2f, 0.0f, 0.3f};
  pose.orientation.w = 1.0f;

  robot_sdk::RobotPoseCtrlData data;
  data.object_pose = {pose};

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotPoseCtrl(data, 60000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.5.5 `eco_GetArmCurrentPose`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_GetArmCurrentPose(
    const GetArmCurrentPoseData& data,
    GetArmCurrentPoseResult& result,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_GetArmCurrentPoseAsync(
    const GetArmCurrentPoseData& data,
    std::string& out_task_id,
    GetArmCurrentPoseCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

查询机械臂末端当前位姿（mission `arm_get_current_pose`）。`data.frame_id` 必填且非空，如 `"base_link"`。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.frame_id`|期望的位姿坐标系，如 `"base_link"`；不能为空。|
|`result`|仅同步版本使用，成功时输出 `GetArmCurrentPoseResult`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，回调 `const ErrorCode&` 和 `const GetArmCurrentPoseResult&`。|
|`timeout_ms`|超时毫秒，默认 `kDefaultTaskCompletionTimeoutMs`（180000）；0 表示无限等待。|

**返回值**：

`ErrorCode`。同步版本仅成功时填充 `result`，失败时保持其原值；异步版本失败回调中的结果为默认值，使用前须先检查 `ErrorCode`。

`GetArmCurrentPoseResult` 包含 `result`、`message` 和 `current_pose`。其中 `current_pose` 为 `PoseStamped`，坐标系在 `current_pose.header.frame_id`，位置和姿态分别在 `current_pose.pose.position`、`current_pose.pose.orientation`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::GetArmCurrentPoseData data;
  data.frame_id = "base_link";
  robot_sdk::GetArmCurrentPoseResult current;
  robot_sdk::ErrorCode ec = robot_sdk::eco_GetArmCurrentPose(data, current, 30000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;
  if (ec.code == 0) {
    const auto& position = current.current_pose.pose.position;
    std::cout << "result=" << current.result
              << ", frame_id=" << current.current_pose.header.frame_id
              << ", position=(" << position.x << ", " << position.y
              << ", " << position.z << ")" << std::endl;
  }

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.5.6 `eco_ArmMoveToPose`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_ArmMoveToPose(
    const ArmMoveToPoseData& data,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_ArmMoveToPoseAsync(
    const ArmMoveToPoseData& data,
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**概述**：

移动机械臂末端到指定 6D 位姿（mission `arm_move_to_pose`）。`data.object_pose` 为单个位姿，`data.object_pose.header.frame_id` 必填且非空。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`data.object_pose`|目标位姿 `PoseStamped`，包含 `header` 和 `pose`。|
|`data.object_pose.header.frame_id`|目标位姿所在坐标系，如 `"base_link"`；不能为空，须与位置和姿态同源。|
|`data.object_pose.pose.position`|目标位置，包含 `x`、`y`、`z`。|
|`data.object_pose.pose.orientation`|目标姿态四元数，包含 `x`、`y`、`z`、`w`。|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|超时毫秒，默认 `kDefaultTaskCompletionTimeoutMs`（180000）；0 表示无限等待。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

先获取末端当前位姿，成功后沿该坐标系的 z 轴小幅偏移再下发：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::GetArmCurrentPoseData query;
  query.frame_id = "base_link";
  robot_sdk::GetArmCurrentPoseResult current;
  robot_sdk::ErrorCode ec = robot_sdk::eco_GetArmCurrentPose(query, current, 30000);
  if (ec.code != 0) {
    std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;
    client.Disconnect();
    return 1;
  }

  robot_sdk::ArmMoveToPoseData data;
  data.object_pose = current.current_pose;
  data.object_pose.pose.position.z += 0.05f;
  ec = robot_sdk::eco_ArmMoveToPose(data, 30000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.6 任务暂停 / 恢复 / 取消

本节接口需要先 `Client::Connect(...)`。

#### 6.6.1 `eco_StopAll`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_StopAll(int timeout_ms = kDefaultTaskResponseTimeoutMs);
ErrorCode eco_StopAllAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskResponseTimeoutMs);
```

**概述**：

取消全部任务。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_task_id`|仅异步版本使用，输出任务 ID。|
|`on_done`|仅异步版本使用，任务结束后回调 `ErrorCode`。|
|`timeout_ms`|应答超时毫秒，默认 `10000`。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_StopAll();
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.6.2 `eco_PauseMission` / `eco_ResumeMission` / `eco_CancelMission`

**签名**（`robot_func.h`）：

```C++
ErrorCode eco_PauseMission(const std::string& task_id);
ErrorCode eco_ResumeMission(const std::string& task_id);
ErrorCode eco_CancelMission(const std::string& task_id);
```

**概述**：

暂停、恢复或取消指定任务，对应 Python `eco_missionControl` 的 `pause` / `resume` / `cancel` 功能。通过暂停 / 恢复接口控制的任务，SDK 等待完成时的 `timeout_ms` 会随暂停冻结并在恢复后继续计时。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`task_id`|任务 ID，通常来自异步接口输出的 `out_task_id`。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  const std::string task_id = "替换为异步接口返回的task_id";
  robot_sdk::ErrorCode ec = robot_sdk::eco_PauseMission(task_id);
  if (ec.code == 0) ec = robot_sdk::eco_ResumeMission(task_id);
  if (ec.code == 0) ec = robot_sdk::eco_CancelMission(task_id);

  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;
  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.7 机器状态

本节接口需要先 `Client::Connect(...)`。SDK 建立连接后会自动拉取一次全量 RobotInfo 并缓存，后续 `robot_info` 上报会按增量字段更新缓存。

#### 6.7.1 `eco_RobotInfo`

**签名**（`robot_info.h`）：

```C++
ErrorCode eco_RobotInfo(RobotInfoData& out);
```

**概述**：

获取 SDK 内部维护的最新机器状态缓存。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out`|输出最新全量缓存快照。|

**返回值**：

`ErrorCode`：`code==0` 表示已取得缓存；非 0 表示缓存尚未初始化或内部状态不可用。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::RobotInfoData info;
  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotInfo(info);
  std::cout << "code=" << ec.code
            << ", battery=" << info.battery.value << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.7.2 `eco_RefreshRobotInfo`

**签名**（`robot_info.h`）：

```C++
ErrorCode eco_RefreshRobotInfo(const std::vector<std::string>& topics);
```

**概述**：

手动刷新 SDK 内部 RobotInfo 缓存中的指定字段。`topics` 为空时刷新全量。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`topics`|要刷新的状态主题列表，如 `battery`、`pos`、`workState`；为空表示刷新全量。|

**返回值**：

`ErrorCode`：`code==0` 表示 oneshot 拉取成功且已合并进缓存。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RefreshRobotInfo({"battery", "pos"});
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.7.3 `eco_RobotWorkState` \~ `eco_RobotFurniture`

以下接口均从缓存中读取对应的子状态：

|接口|输出类型|关键字段|
|---|---|---|
|`eco_RobotWorkState(WorkState& out)`|`WorkState`|`task_id`, `name`, `cmd`|
|`eco_RobotBattery(BatteryInfo& out)`|`BatteryInfo`|`value`, `is_charge`, `mode`|
|`eco_RobotAlarm(std::vector<int>& out)`|告警码列表|异常编码|
|`eco_RobotPosition(RobotPos& out)`|`RobotPos`|`room`, `x`, `y`, `yaw`|
|`eco_RobotMapInfo(MapInfo& out)`|`MapInfo`|`mid`, `mname`, 尺寸, 原点, 栅格数据|
|`eco_RobotFurniture(FurnitureInfo& out)`|`FurnitureInfo`|家具列表\(`fid`, `fname`, `mssid`\)|

返回值均为 `ErrorCode`，非 0 表示缓存尚未初始化或对应字段不可用。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::WorkState work_state;
  robot_sdk::BatteryInfo battery;
  std::vector<int> alarm;
  robot_sdk::RobotPos pos;
  robot_sdk::MapInfo map;
  robot_sdk::FurnitureInfo furniture;

  robot_sdk::ErrorCode ec = robot_sdk::eco_RobotWorkState(work_state);
  if (ec.code == 0) ec = robot_sdk::eco_RobotBattery(battery);
  if (ec.code == 0) ec = robot_sdk::eco_RobotAlarm(alarm);
  if (ec.code == 0) ec = robot_sdk::eco_RobotPosition(pos);
  if (ec.code == 0) ec = robot_sdk::eco_RobotMapInfo(map);
  if (ec.code == 0) ec = robot_sdk::eco_RobotFurniture(furniture);

  std::cout << "code=" << ec.code
            << ", work=" << work_state.cmd
            << ", battery=" << battery.value
            << ", furniture=" << furniture.info.size() << std::endl;

  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

#### 6.7.4 `eco_RegisterRobotInfoCallback` / `eco_UnregisterRobotInfoCallback`

**签名**（`robot_info.h`）：

```C++
ErrorCode eco_RegisterRobotInfoCallback(
    std::string& out_registration_id,
    RobotInfoReportCallback on_report);
ErrorCode eco_UnregisterRobotInfoCallback(const std::string& registration_id);
```

**概述**：

注册 / 取消本地 `robot_info` 增量回调。回调参数为 `RobotInfoPartial`。

**字段**（请求 / 入参）：

|名称|说明|
|---|---|
|`out_registration_id`|输出本地注册 ID。|
|`on_report`|回调参数为 `RobotInfoPartial`。|
|`registration_id`|解绑时使用注册返回的 ID。|

**返回值**：

`ErrorCode`。

**C++ 示例**：

```C++
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  std::string registration_id;
  robot_sdk::ErrorCode ec = robot_sdk::eco_RegisterRobotInfoCallback(
      registration_id,
      [](const robot_sdk::RobotInfoPartial& partial) {
        if (partial.battery) {
          std::cout << "battery=" << partial.battery->value << std::endl;
        }
      });

  if (ec.code == 0) {
    std::this_thread::sleep_for(std::chrono::seconds(3));
    ec = robot_sdk::eco_UnregisterRobotInfoCallback(registration_id);
  }

  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;
  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

### 6.8 C++ 文档额外接口

以下接口仅存在于 C++ 公开头文件中，因此统一放在最后。

#### 6.8.1 `eco_GetDefaultLinkUrl`

**签名**（`client.h`）：

```C++
std::string eco_GetDefaultLinkUrl();
```

**概述**：

返回 SDK 默认连接地址。由环境变量 `ECO_ROBOT_HOST`（默认 `10.10.10.11`）和端口 `9900` 拼接。

**C++ 示例**：

```C++
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  std::cout << robot_sdk::eco_GetDefaultLinkUrl() << std::endl;
  return 0;
}
```

#### 6.8.2 `eco_SetCancellationFlag`

**签名**（`robot_func.h`）：

```C++
void eco_SetCancellationFlag(std::atomic<bool>* flag);
```

**概述**：

设置协作式取消标志。外部 `atomic<bool>` 指针置 `true` 后，SDK 内部等待循环会尽快结束（返回 `code==4` interrupted）。用法见 5.2 协作式取消。

**C++ 示例**：

```C++
#include <atomic>
#include <csignal>
#include <cstdlib>
#include <iostream>
#include <robot_sdk/robot_sdk.h>

std::atomic<bool> g_cancelled{false};

void OnSignal(int) {
  g_cancelled.store(true);
}

int main() {
  setenv("ECO_ROBOT_HOST", "10.10.10.11", 1);
  std::signal(SIGINT, OnSignal);
  robot_sdk::eco_SetCancellationFlag(&g_cancelled);

  auto& client = robot_sdk::Client::GetInstance();
  if (!client.Connect(robot_sdk::eco_GetDefaultLinkUrl())) return 1;

  robot_sdk::ErrorCode ec = robot_sdk::eco_AutoMapCreate(600000);
  std::cout << "code=" << ec.code << ", msg=" << ec.msg << std::endl;

  robot_sdk::eco_SetCancellationFlag(nullptr);
  client.Disconnect();
  return ec.code == 0 ? 0 : 1;
}
```

---

## 7. 学习路径建议

如果你是第一次使用 C++ SDK，建议按以下顺序逐步掌握：

|阶段|目标|学习内容|
|---|---|---|
|**1. 准备环境**|能编译|阅读 §1 概述 → §2 环境要求 → §3 获取交付包|
|**2. 构建运行**|demo 能跑起来|阅读 §4 构建及运行|
|**3. 首次连接**|代码连接上机器人|运行 §5.1 连接与基础调用 中的示例|
|**4. 基础控制**|移动 + 拍照|阅读 §6.2.4 `eco_ChassisMove` 和 §6.3.1 `eco_ImageQuery`|
|**5. 感知与检测**|识别物体|阅读 §6.1.1 `eco_DetectObjects`|
|**6. 抓取放置**|完成拾放闭环|阅读 §6.4.5 `eco_LookTo` → §6.4.6 `eco_AccurateGrab` → §6.4.11 `eco_PlaceIn`；省心写法见 §6.4.8 `eco_PickWithArmReview`|
|**7. 建图导航**|机器人自主移动|阅读 §6.2.1、§6.2.5、§6.2.6|
|**8. 桌面整理（VLM）**|AI 驱动整理|阅读 §6.1.6 `eco_DeskIntentPlan` 及其组合链|
|**9. 高级用法**|异步、状态订阅|阅读 §5.2（取消）、§6.7（状态回调）|

> **排障参考**：任何时候遇到问题，先看 §8 故障排查。

---

## 8. 故障排查

按问题分类，快速定位常见问题。

### 8.1 连接失败

- 检查 `ws://<robot_ip>:9900/` 连通性、端侧服务和防火墙。
- 确认 `ECO_ROBOT_HOST` 设置为机器人屏幕显示的 IP。
- 确认机器人端机身控制服务（WebSocket/9900）正常运行。

### 8.2 找不到动态库

现象通常是：

```Plaintext
error while loading shared libraries: librobot_sdk.so
```

处理：
- 确保 `out/<arch>/` 作为整体分发（含 `librobot_sdk.so.3.0.0` 以及指向它的 `librobot_sdk.so.3`、`librobot_sdk.so` 软链接）。
- 设置 `LD_LIBRARY_PATH`：

```Bash
export LD_LIBRARY_PATH=$PWD/out/x86:$LD_LIBRARY_PATH
```

- 或在编译时设置 rpath：

```Bash
# 编译期指定 rpath
g++ ... -Wl,-rpath,'$ORIGIN/../lib' -lrobot_sdk
```

### 8.3 ARM 构建失败

- 检查 `aarch64-linux-gnu` 工具链和 CMake 编译器参数。
- 确认 `ARCH=arm` 设置正确。
- 交叉编译 OpenCV 时确认 `OpenCV_DIR` 指向正确架构的库。

### 8.4 任务无法中断

使用 `eco_SetCancellationFlag` 进行协作式取消，再配合信号处理：

```C++
std::atomic<bool> cancelled{false};
robot_sdk::eco_SetCancellationFlag(&cancelled);
// Ctrl+C 处理器中设置:
cancelled = true;
```

如需确保机器人端任务也被终止，应配合 `eco_StopAll()` 或 `eco_CancelMission(task_id)`。

### 8.5 HTTP 返回空指针

- 检查 HTTP 服务地址和 `ECO_ROBOT_HOST` 是否正确。
- 检查请求字段是否完整、图像编码是否为正确的 base64 格式。
- 完整版本 API（如 `eco_PutWhere`）返回 `nullptr` 时，通常是网络/解析问题；可先试 Simple 版本看 `error_msg`。
