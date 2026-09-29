# Bajie Robot SDK Developer Guide (C++)

[中文](README.md) | **English** | [English documentation index](../README_EN.md#english-documentation)

> This is the English reference for SDK **v3.0.0**. API names and executable statements are preserved from the Chinese reference. Explanations and code comments are translated; Chinese object labels and protocol literals retain their original values.

- This guide explains how to obtain and install `robot_sdk` (C++), call robot capabilities, and inspect interfaces and fields.
- The current SDK version is **v3.0.0**.
- An Ubuntu x86_64 PC is recommended for development and debugging. Other environments can be configured separately; this guide uses Ubuntu.

---

## Contents

- [1. Overview](#1-overview)
  - [1.1 What is the SDK?](#11-what-is-the-sdk)
  - [1.2 Connection endpoints](#12-connection-endpoints)
  - [1.3 Mapping prerequisites](#13-mapping-prerequisites)
  - [1.4 SDK technology stack](#14-sdk-technology-stack)
- [2. Environment requirements](#2-environment-requirements)
  - [2.1 System and tools](#21-system-and-tools)
  - [2.2 Install the basic build environment](#22-install-the-basic-build-environment)
  - [2.3 ARM cross-compilation tools](#23-arm-cross-compilation-tools)
  - [2.4 OpenCV for ARM](#24-opencv-for-arm)
  - [2.5 SDK dependency files](#25-sdk-dependency-files)
- [3. SDK distribution](#3-sdk-distribution)
  - [3.1 Directory structure](#31-directory-structure)
  - [3.2 Directory purposes](#32-directory-purposes)
- [4. Build and run](#4-build-and-run)
  - [4.1 Quick build](#41-quick-build)
  - [4.2 Build directly with CMake](#42-build-directly-with-cmake)
  - [4.3 ARM cross-compilation](#43-arm-cross-compilation)
  - [4.4 Run demos](#44-run-demos)
  - [4.5 Clean build outputs](#45-clean-build-outputs)
- [5. Quick start](#5-quick-start)
  - [5.1 Connect and make basic calls](#51-connect-and-make-basic-calls)
  - [5.2 Cooperative cancellation with Ctrl+C](#52-cooperative-cancellation-with-ctrlc)
  - [5.3 CLI availability](#53-cli-availability)
  - [5.4 Common API call patterns](#54-common-api-call-patterns)
- [6. Complete robot_sdk::eco_* API reference](#6-complete-robot_sdkeco_-api-reference)
  - [6.1 Perception](#61-perception)
    - [6.1.1 `eco_DetectObjects`](#611-eco_detectobjects)
    - [6.1.2 `eco_ImageEmbeddingExtract`](#612-eco_imageembeddingextract)
    - [6.1.3 `eco_FusedSimilarityHybrid`](#613-eco_fusedsimilarityhybrid)
    - [6.1.4 `eco_PairwiseMatch`](#614-eco_pairwisematch)
    - [6.1.5 `eco_ShoesIntentPlan`](#615-eco_shoesintentplan)
    - [6.1.6 `eco_DeskIntentPlan`](#616-eco_deskintentplan)
    - [6.1.7 `eco_DeskIntentPerception`](#617-eco_deskintentperception)
    - [6.1.8 `eco_DeskIntentMatch`](#618-eco_deskintentmatch)
    - [6.1.9 `eco_DeskIntentPrePerception`](#619-eco_deskintentpreperception)
    - [6.1.10 `eco_DeskIntentJudgeAction`](#6110-eco_deskintentjudgeaction)
    - [6.1.11 `eco_PutWhere`](#6111-eco_putwhere)
  - [6.2 Mapping and navigation](#62-mapping-and-navigation)
    - [6.2.1 `eco_AutoMapCreate`](#621-eco_automapcreate)
    - [6.2.2 `eco_SemanticMapCreate`](#622-eco_semanticmapcreate)
    - [6.2.3 `eco_SemanticMapManager`](#623-eco_semanticmapmanager)
    - [6.2.4 `eco_ChassisMove`](#624-eco_chassismove)
    - [6.2.5 `eco_PointNavigation`](#625-eco_pointnavigation)
    - [6.2.6 `eco_SemanticNavigation`](#626-eco_semanticnavigation)
    - [6.2.7 `eco_DockDown`](#627-eco_dockdown)
    - [6.2.8 `eco_MapRelocation`](#628-eco_maprelocation)
    - [6.2.9 `eco_Recharge`](#629-eco_recharge)
  - [6.3 Images and poses](#63-images-and-poses)
    - [6.3.1 `eco_ImageQuery`](#631-eco_imagequery)
    - [6.3.2 `eco_GetPose`](#632-eco_getpose)
  - [6.4 High-level tasks](#64-high-level-tasks)
    - [6.4.1 `eco_FindPerson`](#641-eco_findperson)
    - [6.4.2 `eco_Search`](#642-eco_search)
    - [6.4.3 `eco_RobotPreparePose`](#643-eco_robotpreparepose)
    - [6.4.4 `eco_RobotEndingPose`](#644-eco_robotendingpose)
    - [6.4.5 `eco_LookTo`](#645-eco_lookto)
    - [6.4.6 `eco_AccurateGrab`](#646-eco_accurategrab)
    - [6.4.7 `eco_MatchObjViews`](#647-eco_matchobjviews)
    - [6.4.8 `eco_PickWithArmReview`](#648-eco_pickwitharmreview)
    - [6.4.9 `eco_AccuratePlace`](#649-eco_accurateplace)
    - [6.4.10 `eco_PlaceWithView`](#6410-eco_placewithview)
    - [6.4.11 `eco_PlaceIn`](#6411-eco_placein)
    - [6.4.12 `eco_Speech`](#6412-eco_speech)
  - [6.5 Body control](#65-body-control)
    - [6.5.1 `eco_RobotHeightCtrl`](#651-eco_robotheightctrl)
    - [6.5.2 `eco_RobotHeadCtrl`](#652-eco_robotheadctrl)
    - [6.5.3 `eco_RobotArmCtrl`](#653-eco_robotarmctrl)
    - [6.5.4 `eco_RobotPoseCtrl`](#654-eco_robotposectrl)
    - [6.5.5 `eco_GetArmCurrentPose`](#655-eco_getarmcurrentpose)
    - [6.5.6 `eco_ArmMoveToPose`](#656-eco_armmovetopose)
  - [6.6 Pause, resume, and cancel tasks](#66-pause-resume-and-cancel-tasks)
    - [6.6.1 `eco_StopAll`](#661-eco_stopall)
    - [6.6.2 `eco_PauseMission` / `eco_ResumeMission` / `eco_CancelMission`](#662-eco_pausemission--eco_resumemission--eco_cancelmission)
  - [6.7 Robot state](#67-robot-state)
    - [6.7.1 `eco_RobotInfo`](#671-eco_robotinfo)
    - [6.7.2 `eco_RefreshRobotInfo`](#672-eco_refreshrobotinfo)
    - [6.7.3 `eco_RobotWorkState` \~ `eco_RobotFurniture`](#673-eco_robotworkstate--eco_robotfurniture)
    - [6.7.4 `eco_RegisterRobotInfoCallback` / `eco_UnregisterRobotInfoCallback`](#674-eco_registerrobotinfocallback--eco_unregisterrobotinfocallback)
  - [6.8 Additional C++ interfaces](#68-additional-c-interfaces)
    - [6.8.1 `eco_GetDefaultLinkUrl`](#681-eco_getdefaultlinkurl)
    - [6.8.2 `eco_SetCancellationFlag`](#682-eco_setcancellationflag)
- [7. Suggested learning path](#7-suggested-learning-path)
- [8. Troubleshooting](#8-troubleshooting)
  - [8.1 Connection failure](#81-connection-failure)
  - [8.2 Shared library not found](#82-shared-library-not-found)
  - [8.3 ARM build failure](#83-arm-build-failure)
  - [8.4 Task cannot be interrupted](#84-task-cannot-be-interrupted)
  - [8.5 HTTP API returns a null pointer](#85-http-api-returns-a-null-pointer)

---

## 1. Overview

Review these key concepts before using the SDK.

### 1.1 What is the SDK?

`robot_sdk` is the Bajie Robot C++ development kit. It provides:
- **Body control**: connect over WebSocket to control movement, the arm, navigation, and other actions.
- **Perception**: call AI services, such as visual detection and VLM, over HTTP.
- **State queries**: read battery, position, alarms, and other real-time robot state.

### 1.2 Connection endpoints

|Item|Description|
|---|---|
|Body control|WebSocket; default `ws://10.10.10.11:9900`|
|Perception HTTP services|Use the same host IP with service-specific ports: OVD=`30081`, DeskIntent=`8555`, PutWhere=`9527`, ImgMatch=`6002`|
|Environment variable|Set the robot IP with **`ECO_ROBOT_HOST`**|
|Default IP|`10.10.10.11`; use the IP shown in `http://10.10.10.11:17890` at the bottom of the robot screen|

**Configuration example**:
```Bash
export ECO_ROBOT_HOST=192.168.1.100
```

### 1.3 Mapping prerequisites

- **Navigation, semantic regions, and furniture maps** generally require mapping first. Use the robot screen, the visual platform, or `eco_AutoMapCreate`.
- **VLM capabilities** require a VLM API key configured on the robot's visual platform settings page.

### 1.4 SDK technology stack

|Item|Description|
|---|---|
|Namespace|`robot_sdk`|
|Language|C++17|
|Build system|CMake 3.14+|
|Runtime|Linux (Ubuntu x86_64 recommended)|
|Optional dependency|OpenCV 4.x, required by `shoe_sorting_demo` for image processing and visualization|
|Internal system-library dependencies|Boost (system), zlib, pthread|

---

## 2. Environment requirements

### 2.1 System and tools

- Linux (Ubuntu x86_64 recommended)
- CMake 3.14 or later
- C++17 compiler (g++ 8+)
- `make`
- OpenCV 4.x for image decoding and visualization in `shoe_sorting_demo`
- Prepared `robot_sdk` headers and shared libraries, supplied in `depend/`

### 2.2 Install the basic build environment

On Ubuntu x86_64, install these tools to build and run the default `x86` target on your PC:

```Bash
sudo apt update
sudo apt install -y build-essential cmake make libopencv-dev
```

Check versions after installation:

```Bash
cmake --version
g++ --version
make --version
pkg-config --modversion opencv4
```

### 2.3 ARM cross-compilation tools

To build the `arm` target on an x86_64 PC for deployment on the robot, using `make build ARCH=arm` or CMake's `-DARCH=arm`, also install an aarch64 cross-compilation toolchain:

```Bash
sudo apt install -y gcc-aarch64-linux-gnu g++-aarch64-linux-gnu
```

Verify the installation:

```Bash
aarch64-linux-gnu-g++ --version
```

> `aarch64-linux-gnu-g++` is needed only for `ARCH=arm`, not for the default `x86` build. If the compilers are not in `PATH`, set `CPP_SDK_ARM_C_COMPILER` and `CPP_SDK_ARM_CXX_COMPILER` explicitly; see §4.3.

### 2.4 OpenCV for ARM

When cross-compiling for `arm`, OpenCV must also target ARM. The `libopencv-dev` package installed above normally provides host x86_64 libraries, usable only for `x86` builds. Prepare ARM/aarch64 OpenCV when building the ARM version of `shoe_sorting_demo`.

When using Ubuntu multiarch packages, simulate installation first:

```Bash
sudo dpkg --add-architecture arm64
sudo apt update
apt-get install -s libopencv-dev:arm64
sudo apt install -y libopencv-dev:arm64
```

If the simulation would remove existing `amd64` OpenCV packages, use a separate installation of cross-compiled OpenCV instead. Point `OpenCV_DIR` to its ARM CMake configuration directory during the build; see §4.3.

### 2.5 SDK dependency files

The repository already includes these dependencies:

- Headers: `depend/include/robot_sdk/*.h`
- x86 library: `depend/lib/x86/librobot_sdk.so`, linking through `librobot_sdk.so.3` to `librobot_sdk.so.3.0.0`
- ARM library: `depend/lib/arm/librobot_sdk.so`, linking through `librobot_sdk.so.3` to `librobot_sdk.so.3.0.0`

---

## 3. SDK distribution

### 3.1 Directory structure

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

### 3.2 Directory purposes

|Path|Purpose|
|---|---|
|`depend/include/robot_sdk/`|Public SDK headers: `robot_sdk.h`, `robot_func.h`, `robot_info.h`, `ovd.h`, `types.h`, and others|
|`depend/lib/x86/librobot_sdk.so`|x86 shared library, v3.0.0|
|`depend/lib/arm/librobot_sdk.so`|ARM/aarch64 shared library, v3.0.0|
|`delivery_demo/`|Toy-delivery demo|
|`desk_demo/`|Desk-organization demo|
|`toy_storage_demo/`|Toy-storage demo|
|`shoe_sorting_demo/`|Shoe-organization demo; requires OpenCV|
|`cmake/`|CMake import configuration|

---

## 4. Build and run

### 4.1 Quick build

Use the **quick build** unless you need custom configuration.

Build `x86` by default:

```Bash
make build
```

To select the architecture explicitly:

```Bash
make build ARCH=x86
make build ARCH=arm
```

Build outputs are written to:

- `build/<arch>`: CMake build directory.
- `out/<arch>`: executables and automatically bundled `librobot_sdk.so*` runtime files.

For example:

```Bash
out/x86/toy_storage_demo
out/x86/delivery_demo
out/x86/desk_demo
out/x86/shoe_sorting_demo
out/x86/librobot_sdk.so
out/x86/librobot_sdk.so.3
out/x86/librobot_sdk.so.3.0.0
```

Distribute the entire `out/<arch>/` directory as a self-contained runtime directory.

### 4.2 Build directly with CMake

You can invoke CMake directly instead of using the Makefile:

Build `x86`:

```Bash
cmake -S . -B build/x86 -DARCH=x86 -DCPP_SDK_OUTPUT_DIR=$PWD/out/x86
cmake --build build/x86
```

Build `arm`:

```Bash
cmake -S . -B build/arm -DARCH=arm -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

### 4.3 ARM cross-compilation

With `ARCH=arm`, the project selects the `aarch64-linux-gnu` toolchain. If the compilers are not in `PATH`, specify them explicitly:

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DCPP_SDK_ARM_C_COMPILER=/path/to/aarch64-linux-gnu-gcc \
  -DCPP_SDK_ARM_CXX_COMPILER=/path/to/aarch64-linux-gnu-g++
cmake --build build/arm
```

`shoe_sorting_demo` depends on OpenCV. For cross-compilation, ensure CMake finds ARM/aarch64 OpenCV rather than the host x86_64 version. For a custom ARM OpenCV installation, specify:

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DOpenCV_DIR=/path/to/opencv-arm/lib/cmake/opencv4 \
  -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

If ARM OpenCV is installed in the system's multiarch directory:

```Bash
cmake -S . -B build/arm \
  -DARCH=arm \
  -DOpenCV_DIR=/usr/lib/aarch64-linux-gnu/cmake/opencv4 \
  -DCPP_SDK_OUTPUT_DIR=$PWD/out/arm
cmake --build build/arm
```

> The target device also needs ARM/aarch64 OpenCV shared libraries to run `shoe_sorting_demo`. Install the corresponding runtime packages or deploy the required OpenCV `.so` files with the program.

### 4.4 Run demos

Set the robot address through the shared environment variable:

```Bash
export ECO_ROBOT_HOST=10.10.10.11
```

Each demo accepts an optional connection URL. When omitted, `robot_sdk::eco_GetDefaultLinkUrl()` reads the environment variable and falls back to `10.10.10.11` if it is unset.

Run toy storage:

```Bash
./out/x86/toy_storage_demo
./out/x86/toy_storage_demo ws://127.0.0.1:9900
```

Press `Ctrl+C` to interrupt the program.

### 4.5 Clean build outputs

```Bash
make clean
```

This removes `build/` and `out/`.

---

## 5. Quick start

### 5.1 Connect and make basic calls

This minimal example connects, enters the preparation pose, returns to the ending pose, and disconnects.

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

### 5.2 Cooperative cancellation with Ctrl+C

For long-running tasks that must respond to interruption, combine `eco_SetCancellationFlag` with signal handling:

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

  // Long-running task: Ctrl+C makes the internal wait return code==4 (interrupted)
  robot_sdk::ErrorCode st = robot_sdk::eco_AutoMapCreate(600000);

  client.Disconnect();
  return 0;
}
```

> After `eco_SetCancellationFlag` is set, SDK wait loops return promptly when the flag becomes `true`. This does not cancel the robot-side task. To stop that task, also use `eco_StopAll()` or `eco_CancelMission(task_id)`.

### 5.3 CLI availability

**The C++ SDK does not currently provide a general-purpose CLI** equivalent to Python's `python -m bajie_sdk ...`. C++ developers can:

- Run the delivered demos directly (see §4.4).
- Add a `main(int argc, char** argv)` entry point to demo or application code.
- Use the [Python SDK CLI](../python/README_EN.md#4-cli-guide) to inspect interface fields quickly.

### 5.4 Common API call patterns

All `eco_*` task interfaces, except HTTP perception capabilities, require a connection first:

```C++
auto& client = robot_sdk::Client::GetInstance();
client.Connect(robot_sdk::eco_GetDefaultLinkUrl());
// ... Call task interfaces ...
client.Disconnect();
```

- Set the timeout parameter to `0` to wait without a time limit.
- Synchronous interfaces block until completion. Asynchronous interfaces (the `*Async` suffix) return a `task_id` immediately and deliver results through callbacks.
- Most public `robot_func` interfaces accept an optional trailing `timeout_ms`. Defaults are `kDefaultTaskCompletionTimeoutMs = 180000` for completion and `kDefaultTaskResponseTimeoutMs = 10000` for response acknowledgment.

---

## 6. Complete robot_sdk::eco_* API reference

This section groups all public SDK interfaces by capability, including full signatures, parameters, and return values.

> **Usage notes**:
- Most `eco_*` task interfaces, except HTTP capabilities (§6.1), require `robot_sdk::Client::GetInstance().Connect(...)` first.
- HTTP perception interfaces (§6.1) do not depend on `Client::Connect`. By default, they use the appropriate port on `ECO_ROBOT_HOST`. Each provides both a default-service-address form and an overload accepting `base_url`.

### 6.1 Perception

These HTTP perception interfaces do not require `Client::Connect(...)`. They use the appropriate port on `ECO_ROBOT_HOST` by default. Set `base_url` to override the HTTP service base URL; `timeout_ms` defaults to `10000`.

```Bash
export ECO_ROBOT_HOST=192.168.1.100
```

#### 6.1.1 `eco_DetectObjects`

**Signatures** (`ovd.h`):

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

**Overview**:

Open-vocabulary detection (OVD / SHOE). The default path is `/ovd`; use `req.entry` to select `/shoe`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req`|`DetectObjectsRequest`; see the fields below|
|`items`|Simple variant only: receives detections on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Fields within `req`**:

|Field|Description|
|---|---|
|`rgb_image`|Base64 image, obtainable directly from `eco_ImageQuery`|
|`labels`|List of object labels to detect|
|`position_region`|Location region|
|`payload`|Supporting object|
|`ovd_property.color/shape/person`|Attribute constraints for color, shape, person, and similar properties|
|`ovd_obj_thresh`|OVD object threshold; default `0.35`|
|`box_obj_thresh`|Box object threshold; default `0.35`|
|`entry`|Service endpoint: `OvdEndpoint::OVD` for `/ovd`, `OvdEndpoint::SHOE` for `/shoe`|

**Returns**:

The full variant returns `std::unique_ptr<DetectObjectsResponse>`, which may be `nullptr` after a network or parsing failure. Otherwise inspect `code` / `msg` for the business result, and read `items` and `items_unknown` on success. The Simple variant returns `bool`, where `true` means success. Each `ObjectDetection` contains `index`, `uuid`, `name`, `bbox` (`[x1,y1,x2,y2]`), and `ovd_property`.

**C++ example**:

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

**Signatures** (`img_match.h`):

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

**Overview**:

Extract image features.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.image_list`|List of base64 images|
|`embeddings`|Simple variant only: receives the feature-vector list on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<ImageEmbeddingResponse>`; the Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`img_match.h`):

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

**Overview**:

Compute fused similarity.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.image_a`|Optional image input A|
|`req.embedding_a`|Optional embedding input A|
|`req.image_b`|Optional image input B|
|`req.embedding_b`|Optional embedding input B|
|`similarity`|Simple variant only: receives the similarity score on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<FusedSimilarityResponse>`; the Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`img_match.h`):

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

**Overview**:

Pairwise matching.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.user_id`|Optional user identifier|
|`req.images`|Collection of images and detection boxes|
|`items`|Simple variant only: receives matching results on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<PairwiseResponse>`; the Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`shoes_intent.h`):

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

**Overview**:

Plan shoe organization. With `move_all=true`, call `/v038/test/shoes_intent/plan` to generate a complete plan. With `move_all=false`, call `/v038/test/shoes_intent/check` to check whether shoes need adjustment.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req`|`ShoesIntentPlanRequest`; see the fields below|
|`move_all`|`true` generates a complete plan; `false` selects check mode|
|`steps`|Simple variant only: receives the step sequence on success|
|`final_bboxes`|Simple variant only: receives the final layout on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Fields within `req`**:

|Field|Description|
|---|---|
|`shoes`|List of shoes, each containing `bbox`, `pair_id`, and `is_tilted`|
|`shoes[].bbox`|Single-shoe detection box `[xmin, ymin, xmax, ymax]`|
|`shoes[].pair_id`|Pair ID; may be `0` if unpaired|
|`shoes[].is_tilted`|Whether the shoe is misaligned; used only in `move_all=false` check mode|
|`place_line`|Wall-line points, each `[x, y]`|
|`place_plane`|Points defining the temporary placement area|

**Returns**:

The full variant returns `std::unique_ptr<ShoesIntentPlanResponse>`. For a non-null response, inspect `code` / `msg` and read `steps` and `final_bboxes` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`desk_intent.h`):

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

**Overview**:

Plan desk-object placement, returning sequential `from_bbox` / `to_bbox` pairs with semantic descriptions. Optional `judge_input` supplies desk-organization evaluation feedback; `memory_input` supplies memory such as past user preferences.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.image`|Base64 image|
|`req.user_input`|User's natural-language organization intent|
|`req.perception`|Desk perception results, each containing `name` and `bbox`|
|`req.judge_input`|Optional evaluation input, such as “the center of the desk must stay clear”|
|`req.memory_input`|Optional memory input, such as “the user prefers dolls grouped on the left”|
|`steps`|Simple variant only: receives the step sequence on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<DeskIntentPlanResponse>`. For a non-null response, inspect `code` / `msg` and read `user_input`, `plan`, and `steps` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`desk_intent.h`):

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

**Overview**:

Desk perception returns names and pixel boxes for the desk and its objects.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.image`|Base64 image|
|`objects`|Simple variant only: receives objects containing `name` and `bbox` on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<DeskIntentPerceptionResponse>`. For a non-null response, inspect `code` / `msg` and read `objects` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`desk_intent.h`):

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

**Overview**:

Map a bounding box in the head-camera image to the corresponding box in the arm-camera image.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.arm_image`|Base64 arm-camera image|
|`req.base_image`|Base64 head-camera image|
|`req.bbox`|Head-image box to match, `[x1, y1, x2, y2]`|
|`out_bbox`|Simple variant only: receives the four-value arm-image box on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<DeskIntentMatchResponse>`. For a non-null response, inspect `code` / `msg` and read `bbox` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`desk_intent.h`):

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

**Overview**:

Desk pre-perception recommends the head-camera angle with the largest desk view from images captured at different head angles.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req.images`|Input images, each containing `image_base64` and its capture `angle`|
|`angle`|Simple variant only: receives the recommended angle on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

The full variant returns `std::unique_ptr<DeskIntentPrePerceptionResponse>`. For a non-null response, inspect `code` / `msg` and read `angle` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`desk_intent.h`):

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

**Overview**:

Evaluate desk organization, corresponding to Python's `eco_vlm_judge`: use the post-organization image and the original user requirement to determine whether the goal is met.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req`|`DeskIntentJudgeActionRequest`; see the fields below|
|`is_tidy`|Simple variant only: receives whether the requirement is met|
|`reason`|Simple variant only: receives the evaluation explanation|
|`score`|Simple variant only: receives the score on success|
|`error_msg`|Simple variant only: receives the error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Fields within `req`**:

|Field|Description|
|---|---|
|`tidy_image`|Base64 image|
|`user_input`|User's original organization requirement|

**Returns**:

The full variant returns `std::unique_ptr<DeskIntentJudgeActionResponse>`. For a non-null response, inspect `code` / `msg` and read `is_tidy`, `reason`, and `score` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

**Signatures** (`put_where.h`):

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

**Overview**:

Recommend a placement location and return the complete response structure.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`req`|`PutWhereRequest`; see the fields below|
|`final_answer`|Simple variant only: receives the final recommendation text on success|
|`timeout_ms`|HTTP timeout in milliseconds|

**Fields within `req`**:

|Field|Description|
|---|---|
|`carrier`|Name or description of the supporting object or container|
|`carrier_direct`|Orientation information for the carrier|
|`image`|Base64 image|
|`image_height`|Image height|
|`image_width`|Image width|
|`placeholder`|Name of the object to place|
|`summary`|Nonempty task summary, such as “put the toy on the table”|

**Returns**:

The full variant returns `std::unique_ptr<PutWhereResponse>`, which may be `nullptr` after a network or parsing failure. Otherwise inspect `code` / `msg` and read `final_answer` on success. The Simple variant returns `bool`, with `true` indicating success.

**C++ example**:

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

### 6.2 Mapping and navigation

Call `Client::Connect(...)` before using these interfaces.

#### 6.2.1 `eco_AutoMapCreate`

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_AutoMapCreate(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_AutoMapCreateAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Automatic mapping task.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds; default `180000`|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Semantic mapping task.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.area_info`|Semantic regions, each containing `area_id` and `area_name`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Add, query, update, or delete semantic-map objects.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.cmd`|Management command: `0` add, `1` query, `2` modify, `4` delete|
|`data.object_info`|Map object information, including `id`, `model_level`, `mssid`, `model_name`, `name`, `content`, and `direction`|
|`notify_out`|Synchronous variant only: receives `objects_info`; may be `nullptr`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` and `SemanticMapManagerNotifyData`|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Control chassis movement.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.move_distance`|Movement distance in meters|
|`data.move_angle`|Rotation angle in radians|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Navigate to a point.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`nav_data.x`|Target `x` coordinate in meters|
|`nav_data.y`|Target `y` coordinate in meters|
|`nav_data.yaw`|Target heading in radians|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Semantic navigation.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.area_id`|Semantic region ID|
|`data.area_name`|Semantic region name|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_DockDown(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_DockDownAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Leave the charging dock.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_MapRelocation(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_MapRelocationAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Relocalize within the map.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_Recharge(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RechargeAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Return to the charging dock.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

### 6.3 Images and poses

Call `Client::Connect(...)` before using these interfaces.

#### 6.3.1 `eco_ImageQuery`

**Signatures** (`robot_func.h`):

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

**Overview**:

Capture an image.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.camera_type` / `camera_type`|`CameraType::ARM` for the arm camera; `CameraType::HEAD` for the head camera|
|`result`|Synchronous variant only: receives `rgb_image`, `depth_image`, `tf_goal`, and `camera_info_k`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` and `ImageQueryNotifyData`|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Estimate poses.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.bbox`|List of 2D boxes|
|`data.rgb_image`|RGB image|
|`data.depth_image`|Depth image|
|`data.tf_map`|Pose information in the map coordinate frame|
|`notify_out`|Synchronous variant only: receives `pose_results`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` and `GetPoseNotifyData`|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

### 6.4 High-level tasks

Call `Client::Connect(...)` before using these interfaces.

#### 6.4.1 `eco_FindPerson`

**Signatures** (`robot_func.h`):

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

**Overview**:

Find a person.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.user_name`|User name|
|`data.user_id`|User ID|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Search for an object.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`search_data.object`|Semantic object description, including `item`, `color`, and `shape`|
|`search_data.filter_boxes`|List of exclusion boxes|
|`search_data.area`|Region constraint containing `area_id` and `area_name`|
|`result`|Synchronous variant only: receives the matching `BoxData`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` and `BoxData`|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_RobotPreparePose(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotPreparePoseAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Enter the robot's preparation pose.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_RobotEndingPose(int timeout_ms = kDefaultTaskCompletionTimeoutMs);
ErrorCode eco_RobotEndingPoseAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskCompletionTimeoutMs);
```

**Overview**:

Enter the robot's ending pose.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Aim for observation (`hand_observe` / `head_observe`), selecting the arm or head with `target`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`target`|Observation target: `LookToTarget::HAND` for the arm, `LookToTarget::HEAD` for the head|
|`data.position/orientation/box_length/frame_id`|6D box of the observation target|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Perform a precise grasp.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.rgb_image`|RGB image|
|`data.depth_image`|Depth image|
|`data.tf_goal`|Coordinate-frame pose|
|`data.bbox`|Target grasp box|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`img_match.h`):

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

**Overview**:

Match the same object across views using a head-view reference box, an arm-view image, and arm-view detections.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`head_image`|Head-camera RGBD image, usually from `eco_ImageQuery(CameraType::HEAD)`|
|`ref_bbox`|Reference box in the head-camera image, `[x1,y1,x2,y2]`|
|`arm_image`|Arm-camera RGBD image, usually from `eco_ImageQuery(CameraType::ARM)`|
|`arm_items`|Arm-view detections of type `ObjectDetection`|
|`out`|Receives the matched arm-view target on success|
|`error_msg`|Error-reporting variant: receives an error description on failure|
|`timeout_ms`|HTTP timeout in milliseconds|

**Returns**:

`bool`: `true` means matching succeeded; the matched result is written to `out`.

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Composite grasping with arm-camera review: observe the reference-view box with the arm, capture a new arm image, rerun OVD, match across views, then call `eco_AccurateGrab`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`view`|Reference-view image, usually from head-camera `eco_ImageQuery(CameraType::HEAD)`|
|`object_bbox`<br>|Reference-view target box; `name` supplies the arm-image OVD label and defaults to `object` when empty|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Task-completion timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Perform precise placement.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.object`|Semantic object description|
|`data.position`|Placement position|
|`data.orientation`|Placement orientation|
|`data.box_length`|Target dimensions|
|`data.frame_id`|Target coordinate frame|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Place using a head-view pixel point or box. By default, this uses `semantic_place`. With `recapture_place=true`, back-project the pixel into 3D and perform `accurate_place`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`view`|Head-camera RGBD image, usually from `eco_ImageQuery(CameraType::HEAD)`|
|`place_ref`|Two values for pixel point `[x,y]`, or four for box `[x1,y1,x2,y2]`, whose center is used|
|`recapture_place`|`false` uses `semantic_place`; `true` back-projects the pixel and uses `accurate_place`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Recommend placement inside a container. Use the first four values of `carrier_bbox` as the container box, and execute the `semantic_place` protocol with the literal `"里"` (inside).

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`view`|Head-camera RGBD image, usually from `eco_ImageQuery(CameraType::HEAD)`|
|`carrier_bbox`|Container box with at least four numbers, interpreted as `[x1,y1,x2,y2]`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Task-completion timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_Speech(const std::string& text);
```

**Overview**:

App text-to-speech. Use it at the end of a demo, on task failure, or whenever spoken feedback is needed.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`text`|Text to speak|

**Returns**:

`ErrorCode`。

**C++ example**:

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

### 6.5 Body control

Call `Client::Connect(...)` before using these interfaces.

#### 6.5.1 `eco_RobotHeightCtrl`

**Signatures** (`robot_func.h`):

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

**Overview**:

Control body height.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.value`|Height in `[0, 0.44]` meters|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Control the head.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.value`|Head angle in `[0, 1.3]` radians|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Control the arm.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.mode`|Control mode: `2` home, `6` gripper open, `7` gripper close, `9` unboxing pose, `40` maintenance pose|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Control the arm pose.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.object_pose`|Target poses, each containing `frame_id`, `position`, and `orientation`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Query the current end-effector pose (mission `arm_get_current_pose`). `data.frame_id` is required and must be nonempty, for example `"base_link"`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.frame_id`|Requested pose frame, such as `"base_link"`; must not be empty|
|`result`|Synchronous variant only: receives `GetArmCurrentPoseResult` on success|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `const ErrorCode&` and `const GetArmCurrentPoseResult&`|
|`timeout_ms`|Timeout in milliseconds; defaults to `kDefaultTaskCompletionTimeoutMs` (180000); `0` waits indefinitely|

**Returns**:

`ErrorCode`. The synchronous variant fills `result` only on success and leaves it unchanged on failure. An asynchronous failure callback receives a default result; check `ErrorCode` before using it.

`GetArmCurrentPoseResult` contains `result`, `message`, and `current_pose`. The latter is a `PoseStamped`: its frame is `current_pose.header.frame_id`, position is `current_pose.pose.position`, and orientation is `current_pose.pose.orientation`.

**C++ example**:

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

**Signatures** (`robot_func.h`):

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

**Overview**:

Move the end effector to a specified 6D pose (mission `arm_move_to_pose`). `data.object_pose` is a single pose, and `data.object_pose.header.frame_id` is required and must be nonempty.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`data.object_pose`|Target `PoseStamped`, containing `header` and `pose`|
|`data.object_pose.header.frame_id`|Target pose frame, such as `"base_link"`; must be nonempty and match the frame used for position and orientation|
|`data.object_pose.pose.position`|Target position with `x`, `y`, and `z`|
|`data.object_pose.pose.orientation`|Target quaternion with `x`, `y`, `z`, and `w`|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Timeout in milliseconds; defaults to `kDefaultTaskCompletionTimeoutMs` (180000); `0` waits indefinitely|

**Returns**:

`ErrorCode`。

**C++ example**:

Read the current end-effector pose; on success, apply a small offset along that frame's z axis and send the updated pose:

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

### 6.6 Pause, resume, and cancel tasks

Call `Client::Connect(...)` before using these interfaces.

#### 6.6.1 `eco_StopAll`

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_StopAll(int timeout_ms = kDefaultTaskResponseTimeoutMs);
ErrorCode eco_StopAllAsync(
    std::string& out_task_id,
    RobotTaskCallback on_done,
    int timeout_ms = kDefaultTaskResponseTimeoutMs);
```

**Overview**:

Cancel all tasks.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_task_id`|Asynchronous variant only: receives the task ID|
|`on_done`|Asynchronous variant only: callback with `ErrorCode` when the task completes|
|`timeout_ms`|Response timeout in milliseconds; default `10000`|

**Returns**:

`ErrorCode`。

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
ErrorCode eco_PauseMission(const std::string& task_id);
ErrorCode eco_ResumeMission(const std::string& task_id);
ErrorCode eco_CancelMission(const std::string& task_id);
```

**Overview**:

Pause, resume, or cancel a specified task, corresponding to `pause` / `resume` / `cancel` in Python's `eco_missionControl`. For tasks controlled by pause/resume, the SDK's completion `timeout_ms` timer is frozen while paused and continues after resuming.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`task_id`|Task ID, usually obtained from an asynchronous interface's `out_task_id`|

**Returns**:

`ErrorCode`。

**C++ example**:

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

### 6.7 Robot state

Call `Client::Connect(...)` first. The SDK retrieves and caches a complete RobotInfo snapshot after connecting, then applies incremental fields from subsequent `robot_info` reports.

#### 6.7.1 `eco_RobotInfo`

**Signatures** (`robot_info.h`):

```C++
ErrorCode eco_RobotInfo(RobotInfoData& out);
```

**Overview**:

Read the latest robot-state cache maintained by the SDK.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out`|Receives the latest complete cache snapshot|

**Returns**:

`ErrorCode`: `code==0` means the cache was retrieved; a nonzero code means the cache is uninitialized or internal state is unavailable.

**C++ example**:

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

**Signatures** (`robot_info.h`):

```C++
ErrorCode eco_RefreshRobotInfo(const std::vector<std::string>& topics);
```

**Overview**:

Refresh selected fields in the SDK's RobotInfo cache manually. Empty `topics` refreshes all fields.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`topics`|State topics to refresh, such as `battery`, `pos`, and `workState`; empty means all topics|

**Returns**:

`ErrorCode`: `code==0` means the one-shot request succeeded and its result was merged into the cache.

**C++ example**:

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

These interfaces read the corresponding state from the cache:

|Interface|Output type|Key fields|
|---|---|---|
|`eco_RobotWorkState(WorkState& out)`|`WorkState`|`task_id`, `name`, `cmd`|
|`eco_RobotBattery(BatteryInfo& out)`|`BatteryInfo`|`value`, `is_charge`, `mode`|
|`eco_RobotAlarm(std::vector<int>& out)`|Alarm-code list|Alarm codes|
|`eco_RobotPosition(RobotPos& out)`|`RobotPos`|`room`, `x`, `y`, `yaw`|
|`eco_RobotMapInfo(MapInfo& out)`|`MapInfo`|`mid`, `mname`, dimensions, origin, grid data|
|`eco_RobotFurniture(FurnitureInfo& out)`|`FurnitureInfo`|Furniture list (`fid`, `fname`, `mssid`)|

All return `ErrorCode`. A nonzero code means the cache is uninitialized or the requested field is unavailable.

**C++ example**:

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

**Signatures** (`robot_info.h`):

```C++
ErrorCode eco_RegisterRobotInfoCallback(
    std::string& out_registration_id,
    RobotInfoReportCallback on_report);
ErrorCode eco_UnregisterRobotInfoCallback(const std::string& registration_id);
```

**Overview**:

Register or unregister a local callback for incremental `robot_info` updates. The callback receives `RobotInfoPartial`.

**Fields** (request / arguments):

|Name|Description|
|---|---|
|`out_registration_id`|Receives the local registration ID|
|`on_report`|Callback receiving `RobotInfoPartial`|
|`registration_id`|ID returned during registration, used to unsubscribe|

**Returns**:

`ErrorCode`。

**C++ example**:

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

### 6.8 Additional C++ interfaces

These interfaces are exposed only in the C++ public headers and are grouped here.

#### 6.8.1 `eco_GetDefaultLinkUrl`

**Signature** (`client.h`):

```C++
std::string eco_GetDefaultLinkUrl();
```

**Overview**:

Return the SDK's default connection URL, assembled from `ECO_ROBOT_HOST` (default `10.10.10.11`) and port `9900`.

**C++ example**:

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

**Signatures** (`robot_func.h`):

```C++
void eco_SetCancellationFlag(std::atomic<bool>* flag);
```

**Overview**:

Set a cooperative-cancellation flag. Once the external `atomic<bool>` becomes `true`, SDK wait loops exit promptly with `code==4` (interrupted). See §5.2 for usage.

**C++ example**:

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

## 7. Suggested learning path

For your first experience with the C++ SDK, work through these stages:

|Stage|Goal|What to study|
|---|---|---|
|**1. Environment**|Compile successfully|§1 Overview → §2 Environment requirements → §3 SDK distribution|
|**2. Build and run**|Run a demo|§4 Build and run|
|**3. First connection**|Connect from code|The example in §5.1 Connect and make basic calls|
|**4. Basic control**|Move and capture images|§6.2.4 `eco_ChassisMove` and §6.3.1 `eco_ImageQuery`|
|**5. Perception**|Detect objects|§6.1.1 `eco_DetectObjects`|
|**6. Pick and place**|Complete a pick-and-place cycle|§6.4.5 `eco_LookTo` → §6.4.6 `eco_AccurateGrab` → §6.4.11 `eco_PlaceIn`; see §6.4.8 `eco_PickWithArmReview` for the composite workflow|
|**7. Mapping and navigation**|Move autonomously|§6.2.1, §6.2.5, and §6.2.6|
|**8. VLM desk organization**|Organize with AI|§6.1.6 `eco_DeskIntentPlan` and related call sequences|
|**9. Advanced usage**|Use asynchronous calls and state subscriptions|§5.2 (cancellation) and §6.7 (state callbacks)|

> **Troubleshooting**: if you encounter a problem, start with §8.

---

## 8. Troubleshooting

Find common issues by category below.

### 8.1 Connection failure

- Check connectivity to `ws://<robot_ip>:9900/`, robot-side services, and firewalls.
- Set `ECO_ROBOT_HOST` to the IP shown on the robot screen.
- Confirm the robot's body-control service (WebSocket/9900) is running.

### 8.2 Shared library not found

Typical error:

```Plaintext
error while loading shared libraries: librobot_sdk.so
```

Actions:
- Distribute the entire `out/<arch>/` directory, including `librobot_sdk.so.3.0.0` and the `librobot_sdk.so.3` / `librobot_sdk.so` symlinks pointing to it.
- Set `LD_LIBRARY_PATH`:

```Bash
export LD_LIBRARY_PATH=$PWD/out/x86:$LD_LIBRARY_PATH
```

- Or configure rpath during compilation:

```Bash
# Set rpath during compilation
g++ ... -Wl,-rpath,'$ORIGIN/../lib' -lrobot_sdk
```

### 8.3 ARM build failure

- Check the `aarch64-linux-gnu` toolchain and CMake compiler arguments.
- Confirm `ARCH=arm` is set correctly.
- When cross-compiling with OpenCV, ensure `OpenCV_DIR` points to libraries for the target architecture.

### 8.4 Task cannot be interrupted

Combine `eco_SetCancellationFlag` with signal handling for cooperative cancellation:

```C++
std::atomic<bool> cancelled{false};
robot_sdk::eco_SetCancellationFlag(&cancelled);
// Set this in the Ctrl+C handler:
cancelled = true;
```

To ensure the robot-side task also stops, call `eco_StopAll()` or `eco_CancelMission(task_id)`.

### 8.5 HTTP API returns a null pointer

- Check the HTTP service URL and `ECO_ROBOT_HOST`.
- Ensure all required request fields are supplied and images use valid base64 encoding.
- A `nullptr` from a full API such as `eco_PutWhere` usually indicates a network/parsing issue. Try the Simple variant and inspect `error_msg`.
