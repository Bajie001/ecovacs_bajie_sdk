# Bajie Robot SDK Developer Guide (Python)

[中文](README.md) | **English** | [English documentation index](../README_EN.md#english-documentation)

> This is the English reference for SDK **v3.0.0**. API names and executable statements are preserved from the Chinese reference. Explanations and code comments are translated; Chinese object labels and protocol literals retain their original values.

This guide explains how to obtain and install `bajie_sdk`, call robot capabilities, and use the CLI to inspect interfaces and fields.

- **An Ubuntu x86_64 PC is recommended for development and debugging. You may configure a Python environment on a Windows x86_64 PC yourself; this guide uses Ubuntu.**
- **Before testing APIs or developing demo scenarios, check that the robot has a map. If needed, create one using the mapping button on the robot screen, the robot controls in the visual development platform, or the automatic mapping API.**

---

## Contents

- [1. Overview](#1-overview)
  - [1.1 What is the SDK?](#11-what-is-the-sdk)
  - [1.2 Key concepts](#12-key-concepts)
  - [1.3 Mapping prerequisites](#13-mapping-prerequisites)
- [2. Preparation](#2-preparation)
  - [2.1 Obtain the wheel](#21-obtain-the-wheel)
  - [2.2 Install the SDK](#22-install-the-sdk)
  - [2.3 Verify the installation](#23-verify-the-installation)
  - [2.4 Configure command completion (optional)](#24-configure-command-completion-optional)
- [3. Quick start](#3-quick-start)
  - [3.1 First program: connect and read robot state](#31-first-program-connect-and-read-robot-state)
  - [3.2 Common task sequences](#32-common-task-sequences)
  - [3.3 Pick-and-place workflow](#33-pick-and-place-workflow)
  - [3.4 Asynchronous callbacks](#34-asynchronous-callbacks)
  - [3.5 Connection events and error handling](#35-connection-events-and-error-handling)
- [4. CLI guide](#4-cli-guide)
  - [4.1 Queries and help](#41-queries-and-help)
  - [4.2 Invoke an interface with run](#42-invoke-an-interface-with-run)
  - [4.3 Inline references and image placeholders](#43-inline-references-and-image-placeholders)
  - [4.4 Return-value encoding and image files](#44-return-value-encoding-and-image-files)
- [5. Complete BajieRobot.eco_* API reference](#5-complete-bajieroboteco_-api-reference)
  - [5.1 Perception](#51-perception)
    - [5.1.1 `eco_detect_objects`](#511-eco_detect_objects)
    - [5.1.2 `eco_build_embeddings`](#512-eco_build_embeddings)
    - [5.1.3 `eco_calc_similarity`](#513-eco_calc_similarity)
    - [5.1.4 `eco_pairwise`](#514-eco_pairwise)
    - [5.1.5 `eco_shoe_placement_plan`](#515-eco_shoe_placement_plan)
    - [5.1.6 `eco_vlm_desk_sort_plan`](#516-eco_vlm_desk_sort_plan)
    - [5.1.7 `eco_vlm_perception`](#517-eco_vlm_perception)
    - [5.1.8 `eco_vlm_detect_objects`](#518-eco_vlm_detect_objects)
    - [5.1.9 `eco_vlm_match`](#519-eco_vlm_match)
    - [5.1.10 `eco_vlm_suggest_angle`](#5110-eco_vlm_suggest_angle)
    - [5.1.11 `eco_vlm_judge`](#5111-eco_vlm_judge)
    - [5.1.12 `eco_put_where_summary`](#5112-eco_put_where_summary)
  - [5.2 Mapping and navigation](#52-mapping-and-navigation)
    - [5.2.1 `eco_autoMapBuild`](#521-eco_automapbuild)
    - [5.2.2 `eco_semanticMapBuild`](#522-eco_semanticmapbuild)
    - [5.2.3 `eco_manageSemanticMap`](#523-eco_managesemanticmap)
    - [5.2.4 `eco_moveChassis`](#524-eco_movechassis)
    - [5.2.5 `eco_navigateToPoint`](#525-eco_navigatetopoint)
    - [5.2.6 `eco_navigateToSemanticArea`](#526-eco_navigatetosemanticarea)
    - [5.2.7 `eco_leaveDock`](#527-eco_leavedock)
    - [5.2.8 `eco_relocate`](#528-eco_relocate)
    - [5.2.9 `eco_startRecharge`](#529-eco_startrecharge)
  - [5.3 Images and poses](#53-images-and-poses)
    - [5.3.1 `eco_captureImages`](#531-eco_captureimages)
    - [5.3.2 `eco_computeObjectPose`](#532-eco_computeobjectpose)
  - [5.4 High-level tasks](#54-high-level-tasks)
    - [5.4.1 `eco_locatePerson`](#541-eco_locateperson)
    - [5.4.2 `eco_robotSpeech`](#542-eco_robotspeech)
    - [5.4.3 `eco_findObject`](#543-eco_findobject)
    - [5.4.4 `eco_prepareRobotPose`](#544-eco_preparerobotpose)
    - [5.4.5 `eco_finishRobotPose`](#545-eco_finishrobotpose)
    - [5.4.6 `eco_lookto`](#546-eco_lookto)
    - [5.4.7 `eco_pick`](#547-eco_pick)
    - [5.4.8 `eco_match_obj_views`](#548-eco_match_obj_views)
    - [5.4.9 `eco_pick_with_arm_review`](#549-eco_pick_with_arm_review)
    - [5.4.10 `eco_place_3D`](#5410-eco_place_3d)
    - [5.4.11 `eco_place_with_view`](#5411-eco_place_with_view)
    - [5.4.12 `eco_place_in`](#5412-eco_place_in)
  - [5.5 Body control](#55-body-control)
    - [5.5.1 `eco_setRobotHeight`](#551-eco_setrobotheight)
    - [5.5.2 `eco_setRobotHead`](#552-eco_setrobothead)
    - [5.5.3 `eco_setRobotArmMode`](#553-eco_setrobotarmmode)
    - [5.5.4 `eco_setRobotPose`](#554-eco_setrobotpose)
    - [5.5.5 `eco_getArmCurrentPose`](#555-eco_getarmcurrentpose)
    - [5.5.6 `eco_armMoveToPose`](#556-eco_armmovetopose)
  - [5.6 Pause, resume, and cancel tasks](#56-pause-resume-and-cancel-tasks)
    - [5.6.1 `eco_cancelAllMissions`](#561-eco_cancelallmissions)
    - [5.6.2 `eco_missionControl`](#562-eco_missioncontrol)
  - [5.7 Robot state](#57-robot-state)
    - [5.7.1 `eco_robotInfo`](#571-eco_robotinfo)
    - [5.7.2 `eco_refreshRobotInfo`](#572-eco_refreshrobotinfo)
    - [5.7.3 `eco_robotWorkState` ~ `eco_robotFurniture`](#573-eco_robotworkstate--eco_robotfurniture)
    - [5.7.4 `eco_bindRobotInfo` / `eco_unbindRobotInfo`](#574-eco_bindrobotinfo--eco_unbindrobotinfo)
- [6. Suggested learning path](#6-suggested-learning-path)
- [7. Troubleshooting](#7-troubleshooting)
  - [7.1 Connect fails](#71-connect-fails)
  - [7.2 CLI command not found](#72-cli-command-not-found)
  - [7.3 Unsure how to write JSON arguments](#73-unsure-how-to-write-json-arguments)
  - [7.4 Task failure](#74-task-failure)
  - [7.5 Task timeout](#75-task-timeout)
  - [7.6 Installation issues](#76-installation-issues)
  - [7.7 Common error codes](#77-common-error-codes)

---

## 1. Overview

### 1.1 What is the SDK?

`bajie_sdk` is the Bajie Robot Python development kit, delivered with the robot as a `.whl` package. It provides:

- **Robot control**: movement, navigation, arm operation, picking, and placing.
- **Perception**: open-vocabulary detection (OVD), image feature matching, and VLM-based desk organization.
- **State queries**: battery, position, alarms, maps, and furniture.
- **CLI debugging**: invoke interfaces and inspect field templates from the command line.

### 1.2 Key concepts

| Item | Description |
|:---|:---|
| Current version | **v3.0.0** (Python 3.10, `cp310`) |
| Names | Distribution: `bajie-sdk`; import: `bajie_sdk`; class: `BajieRobot` |
| Default robot IP | **`10.10.10.11`** (use the IP shown in `http://10.10.10.11:17890` at the bottom of the robot screen) |
| Default connection URL | `ws://10.10.10.11:9900/` |
| Environment variable | `bajie_sdk_WS_URL` sets the default WebSocket URL |
| Constructor argument | `BajieRobot(ws_url="ws://<IP>:9900/")` explicitly sets the URL |
| Installation source | No public PyPI package is available; install the delivered `.whl` file |

### 1.3 Mapping prerequisites

- **Navigation APIs**, such as `eco_navigateToPoint`, should be used after mapping.
- **Semantic operations**, such as `eco_navigateToSemanticArea`, require automatic mapping to finish. Automatic mapping creates the semantic map, which can also be edited on the robot's web page.
- **VLM APIs**, such as `eco_vlm_perception`, require a VLM API key to be configured on the robot's settings page.

---

## 2. Preparation

### 2.1 Obtain the wheel

`bajie_sdk` is delivered with the robot as a wheel. **This release requires Python 3.10** (`cp310`). Separate wheels are provided for **x86_64** and **arm64 (aarch64)**; select the file matching the CPU architecture where the SDK will run.

### 2.2 Install the SDK

**x86_64** example:

```bash
python3 -m pip install ./bajie_sdk-3.0.0-cp310-cp310-linux_x86_64.whl
```

**arm64 (aarch64)** example (use the delivered filename, typically tagged `linux_aarch64`):

```bash
python3 -m pip install ./bajie_sdk-3.0.0-cp310-cp310-linux_aarch64.whl
```

`pip install` automatically installs the dependencies declared in the package's `pyproject.toml`, such as `websocket-client`, `numpy`, and `opencv-python`. To skip dependency installation, add `--no-deps`:

```bash
python3 -m pip install --no-deps ./bajie_sdk-3.0.0-cp310-cp310-linux_x86_64.whl
```

> **A virtual environment is recommended** to avoid dependency conflicts:
> ```bash
> python3 -m venv .venv
> source .venv/bin/activate
> pip install ./bajie_sdk-3.0.0-cp310-cp310-linux_x86_64.whl
> ```

### 2.3 Verify the installation

```bash
python3 -c "import bajie_sdk; from importlib.metadata import version; print('ok', bajie_sdk.__name__, version('bajie-sdk'))"
```

The output `ok bajie_sdk 3.0.0` confirms that v3.0.0 is installed.

### 2.4 Configure command completion (optional)

After installation, run the following command to configure the `bajie_sdk` alias and Tab completion:

```bash
python3 -m bajie_sdk completion
```

The command automatically adds these two lines to `~/.bashrc` or `~/.zshrc`:

```bash
alias bajie_sdk='python3 -m bajie_sdk'
source /path/to/installed/bajie_sdk/cli/completion.sh
```

You can then use `bajie_sdk run eco_<TAB>` to complete method names, `--json` templates, and related arguments.

> Without completion configured, use the full command `python -m bajie_sdk xxx`; the behavior is identical.

---

## 3. Quick start

### 3.1 First program: connect and read robot state

The default endpoint is **`10.10.10.11:9900`**; replace it with the IP shown on the screen. Set a different endpoint with **`BajieRobot(ws_url="ws://…")`** or the **`bajie_sdk_WS_URL`** environment variable, then call **`Connect()`**.

```python
from bajie_sdk import BajieRobot
import math

robot = BajieRobot()  # Or ws_url="ws://<IP>:9900/"
if not robot.Connect(timeout_sec=8.0):
    raise RuntimeError("连接失败")

info = robot.eco_robotInfo()
print("电量:", info.battery)
print("工作状态:", info.workState)
print("异常告警:", info.alarm)
print("地图坐标:", info.pos)

# Rotate in place once (360 degrees = 2*pi radians); no map required
st = robot.eco_moveChassis(move_distance=0.0, move_angle=2 * math.pi, timeout_sec=30.0)
print("旋转完成:", st.task_id, st.error_info.code)

robot.Disconnect()
```

### 3.2 Common task sequences

Choose the sequence that fits your task:

| Scenario | Interface sequence |
|:---|:---|
| Observe and detect | `eco_captureImages` + `eco_detect_objects` |
| Aim and pick | `eco_lookto` + `eco_pick` |
| Match across views and pick | `eco_match_obj_views` + `eco_pick_with_arm_review` |
| Place | `eco_place_with_view` / `eco_place_3D` / `eco_place_in` |
| VLM desk organization | `eco_vlm_perception` → `eco_vlm_desk_sort_plan` → `eco_vlm_match` |
| Evaluate organization results | `eco_vlm_judge` |
| Plan shoe storage | `eco_detect_objects`(SHOE) → `eco_pairwise` → `eco_shoe_placement_plan` |
| PutWhere-guided placement | `eco_put_where_summary` → `eco_place_in` |
| Match image features | `eco_build_embeddings` + `eco_calc_similarity` |
| Query semantic maps | `eco_robotFurniture` → `eco_manageSemanticMap(QUERY, fid)` → add/delete/update |
| Adjust the end-effector pose | `eco_getArmCurrentPose` → offset the target pose → `eco_armMoveToPose` (or `eco_setRobotPose`) |

### 3.3 Pick-and-place workflow

Pick-and-place orchestration is exposed through the `eco_*` methods of `BajieRobot`.

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest, OvdEndpoint

robot = BajieRobot()
if not robot.Connect(timeout_sec=8.0):
    raise RuntimeError("连接失败")

head_view = robot.eco_captureImages(CameraType.HEAD)
items = robot.eco_detect_objects(
    DetectObjectsRequest(
        rgb_image=head_view.rgb_image.img,
        labels=["纸巾", "玩具汽车"],   # See section 5.1.1 for supported object labels
        entry=OvdEndpoint.OVD,
    )
).items
target = items[0].to_named_bbox_for_grab()

robot.eco_lookto(target.bbox, view=head_view, camera_type=CameraType.ARM, timeout_sec=30.0)
arm_view = robot.eco_captureImages(CameraType.ARM)
arm_items = robot.eco_detect_objects(
    DetectObjectsRequest(
        rgb_image=arm_view.rgb_image.img,
        labels=[target.name],
        entry=OvdEndpoint.OVD,
    )
).items
matched = robot.eco_match_obj_views(head_view.rgb_image.img, target.bbox, arm_view.rgb_image.img, arm_items)
robot.eco_pick(arm_view, matched, timeout_sec=120.0)
robot.eco_place_in(head_view, [153.0, 230.0, 403.0, 384.0], timeout_sec=120.0)

robot.Disconnect()
```

See the API reference in §5 for parameters, return values, and exception handling.

### 3.4 Asynchronous callbacks

All blocking `eco_*` methods (those returning `MissionStatus` or a subclass) support an optional **`on_task_done`** callback parameter.

**When to use it**: pass a callback when the current thread should not wait for the task to finish. The SDK invokes the callback on its receive thread, while the method immediately returns a `task_id` of type `str`.

**Usage**:

```python
from bajie_sdk import BajieRobot, CameraType, MissionStatus, RGBDViewWithPose, SemanticNavigationRequest

robot = BajieRobot()
if not robot.Connect(timeout_sec=8.0):
    raise RuntimeError("连接失败")

def on_images_ready(result: "RGBDViewWithPose") -> None:
    print(f"收到图像: task_id={result.rgb_image.img.shape}")

def on_nav_done(status: "MissionStatus") -> None:
    print(f"导航完成: task_id={status.task_id}, error={status.error_info}")

# Without on_task_done: block until finish
img = robot.eco_captureImages(CameraType.HEAD, timeout_sec=30.0)
print("阻塞模式返回 RGBDViewWithPose")

# With on_task_done: return task_id immediately without blocking
task_id = robot.eco_captureImages(CameraType.HEAD, timeout_sec=30.0, on_task_done=on_images_ready)
print(f"回调模式立即返回 task_id: {task_id}")

# Navigation tasks also support callbacks
robot.eco_navigateToSemanticArea(
    SemanticNavigationRequest(area_id="", area_name="客厅"),
    timeout_sec=120.0,
    on_task_done=on_nav_done,
)

import time; time.sleep(120)
robot.Disconnect()
```

**Behavior**:

| Condition | Behavior |
|:---|:---|
| No `on_task_done` (default) | Block until finish and return the result object (`MissionStatus` / `RGBDViewWithPose` / …) |
| `on_task_done` provided | Return a `str` task ID immediately; receive the result asynchronously in the callback |
| `timeout_sec` still applies in callback mode | Wait for the mission **start acknowledgment** (response), rather than finish |
| `on_task_done` runs on the SDK receive thread | Avoid slow operations inside the callback, which would delay message reception |
| Signatures use `@typing.overload` | IDEs can infer the return type correctly when `on_task_done` is omitted |

**Supported methods**: mission methods in §5.2–§5.5, except composite methods (`eco_lookto`, `eco_pick_with_arm_review`, `eco_place_with_view`) and `eco_cancelAllMissions`. Perception methods (§5.1) and state queries (§5.7) do not support callbacks.

### 3.5 Connection events and error handling

`BajieRobot` provides connection event callbacks and error-formatting utilities:

```python
from bajie_sdk import BajieRobot, format_error_info

robot = BajieRobot(ws_url="ws://10.10.10.11:9900/")
robot.SetOnConnected(lambda: print("已连接"))
robot.SetOnError(lambda e: print(format_error_info(e)))

if not robot.Connect(timeout_sec=8.0):
    raise RuntimeError("连接失败")

# ... Execute tasks ...

robot.Disconnect()
```

- **`SetOnConnected(callback)`** registers a connection-success callback with no arguments.
- **`SetOnError(callback)`** registers an error callback receiving an error object.
- **`format_error_info(error)`** formats an SDK error object into readable text for logging and troubleshooting.

---

## 4. CLI guide

The installed SDK includes the `bajie_sdk` CLI (equivalent to `python -m bajie_sdk`; see §2.4). Use it to inspect APIs, generate JSON templates, and call robot interfaces.

### 4.1 Queries and help

| Command | Purpose |
|:---|:---|
| `bajie_sdk -h` | Main help |
| `bajie_sdk run -h` | Help for `run`, including the `--background` mode |
| `bajie_sdk -l` | List all categories, one per line |
| `bajie_sdk -l KEYWORD` | Filter category titles and list matching `eco_*` methods with the first line of each signature |
| `bajie_sdk -m eco_xxx` | Print the method signature and full docstring |
| `bajie_sdk -t TypeName` | Print type fields, enum members, or the constructor signature |

> When unsure about parameters, combine `-m` and `-t` queries first.

### 4.2 Invoke an interface with run

> Set the environment variable first to avoid specifying `--ws-url` repeatedly:
>
> ```bash
> export bajie_sdk_WS_URL=ws://10.10.10.11:9900/
> ```
>
> Add this to `~/.bashrc` or `~/.zshrc` to persist it. The `run` subcommand's `--ws-url` argument takes precedence over the environment variable.

```bash
bajie_sdk run eco_prepareRobotPose --json '{}' -o prepare_pose.json
```

**Basic arguments**:

| Argument | Description |
|:---|:---|
| `method` | Method name, such as `eco_startRecharge`; the `eco_` prefix may be omitted |
| `-j` / `--json` | Inline JSON object whose keys match `eco_*` parameters, including keyword arguments such as `timeout_sec`. If the first parameter is a dataclass, nest its fields under `"req": { ... }` or **flatten** them at the top level |
| `-t` / `--json-template` | Generate a JSON template from the signature to stdout without connecting to the robot.<br>**Enum fields** use member names, with all available `Name(value)` options listed in trailing `#` comments |
| `-o PATH` | Encode the return value as JSON and write it to the specified file |

**`--json-template` example**:

```bash
# The short flag -t is equivalent
bajie_sdk run eco_captureImages -t
# Example output: trailing comments list the available enum values
# {
#   "camera_type": "ARM",  # ARM(1) | HEAD(2)
#   "timeout_sec": 30.0
# }
```

### 4.3 Inline references and image placeholders

The `--json` string supports `@(path)` references:

| Syntax | Effect |
|:---|:---|
| `@(config.json)` | Embed the entire root JSON object |
| `@(filter.json).object` | Read the file and follow the `.`-separated key path |
| `@(embs.json)[0]` | Read array element 0; combine with key paths, such as `@(resp.json).items[0].bbox` |
| `"img": "@(images/rgb.png)"` | Load an image placeholder as an ndarray at runtime (png/jpg/jpeg/webp/bmp) |

> Do not append key paths to image placeholders, such as `@(image.png).a.b`. Raster image placeholders do not support them. Relative paths resolve from the current working directory; change the base with `--base-dir`.

**`--json` input supports `#` line comments**; `#` inside a string is preserved and does not affect parsing:

```bash
bajie_sdk run eco_captureImages --json '
{
    "camera_type": 2,      # 2=HEAD camera
    "timeout_sec": 30.0
}
'
```

### 4.4 Return-value encoding and image files

If a returned ndarray image has more than 4096 pixels, the CLI saves it as a PNG beside the `-o` file and refers to it as `@(filename)` in JSON:

```json
{"rgb_image": "@(rgb_image_1745712345678_1.png)", "depth_image": "@(depth_image_1745712345678_2.png)"}
```

PNG filenames use the format `{field_name}_{timestamp}_{index}.png`.

---

## 5. Complete BajieRobot.eco_* API reference

This section groups all public SDK interfaces by capability. Each entry includes the full signature, parameters, return values, a Python example, and a CLI example.

> **Usage notes**:
> - Perception interfaces (§5.1) usually do not need `Connect()` and call HTTP services directly.
> - Navigation, control, and state interfaces (§5.2–§5.7) require `robot.Connect()` first.
> - `timeout_sec` is measured in seconds; `on_task_done` selects blocking or asynchronous behavior (see §3.4).
> - **Two call paths**: robot missions follow `BajieRobot` → `missions` → WebSocket; perception follows `BajieRobot.eco_*` → HTTP without WebSocket.

### 5.1 Perception

#### 5.1.1 `eco_detect_objects`

**Signature** (`bajie_robot.py`):

```python
def eco_detect_objects(req: 'DetectObjectsRequest', *, timeout: 'float' = 10.0) -> 'DetectObjectsResponse'
```

**Overview**:

Open-vocabulary detection (OVD) performs general object detection and attribute queries on an RGB image.

Supported `labels` are listed below. Keep the Chinese strings when sending these labels to the service:

- **Furniture**: 床 (bed), 其他床 (other bed), 婴儿床 (crib), 床头柜 (bedside table), 书柜 (bookcase), 梳妆台 (dressing table), 飘窗 (bay window), 衣柜 (wardrobe), 桌子 (table), 落地镜 (floor mirror), 沙发 (sofa), 贵妃椅沙发 (chaise sofa), 其他沙发 (other sofa), 单人沙发 (armchair), 茶几 (coffee table), 电视柜 (TV cabinet), 置物架 (shelving unit), 边几 (side table), 长凳 (bench), 椅子 (chair), 柜子 (cabinet), 其他柜子 (other cabinet), 文件柜 (filing cabinet), 岛台 (kitchen island), 换鞋凳 (shoe-changing bench), 落地灯 (floor lamp), 鞋柜 (shoe cabinet), 鞋架 (shoe rack), 收纳箱 (storage box), 收纳筐 (storage basket), 普通门 (standard door), 塑料凳 (plastic stool).
- **Appliances**: 洗衣机 (washing machine), 冰箱 (refrigerator), 扫地机器人 (robot vacuum), 基站 (base station), 电视 (TV), 音响 (speaker system).
- **Kitchenware**: 碗 (bowl), 筷子 (chopsticks), 勺子 (spoon), 玻璃杯 (glass), 盘子 (plate), 菜刀 (kitchen knife), 水果刀 (fruit knife), 餐刀 (table knife), 餐叉 (fork), 杯子 (cup), 马克杯 (mug).
- **Electronics**: 键盘 (keyboard), 鼠标 (mouse), 耳机 (headphones), 显示器 (monitor), 笔记本电脑 (laptop), 电脑主机 (desktop computer), 摄像头 (webcam), 计算器 (calculator), 手机 (phone), 平板电脑 (tablet), 游戏手柄 (game controller), 电源线 (power cable), 数据线 (data cable), 插排 (power strip), 插头 (plug), 充电宝 (power bank), 相机 (camera), 收音机 (radio).
- **Everyday items**: 纸巾 (tissues), 湿巾 (wet wipes), 脏衣篓 (laundry basket), 垃圾桶 (trash bin), 笔筒 (pen holder), 桌面收纳盒 (desk organizer), 绿植 (houseplant), 花艺摆件 (floral decoration), 花瓶 (vase), 台灯 (desk lamp), 书本 (book), 笔 (pen), 日历 (calendar), 眼镜 (glasses), 纸团 (paper ball), 烟灰缸 (ashtray), 钥匙串 (keychain), 手办 (figurine), 鼠标垫 (mouse pad), 地毯 (rug), 钱包 (wallet), 闹钟 (alarm clock), 雨伞 (umbrella), 手机支架 (phone stand), 摆件 (ornament), 笔袋 (pencil pouch), 胶带 (tape), 橡皮擦 (eraser), 文具盒 (pencil case), 固体胶 (glue stick), 扇子 (fan), 卫生巾 (sanitary pad), 袜子 (socks), 手绢 (handkerchief), 抹布 (cleaning cloth), 鞋子 (shoes).
- **Clothing**: 团成团的衣物 (balled-up clothing), 衣服 (clothes), 裤子 (trousers).
- **Toys**: 玩具汽车 (toy car), 玩具球 (toy ball), 玩具恐龙 (toy dinosaur), 玩具兔子 (toy rabbit), 玩具小熊 (toy bear), 玩具枪 (toy gun), 玩具飞机 (toy airplane), 玩具滑板 (toy skateboard), 玩具挖土车 (toy excavator), 玩具吊车 (toy crane), 其他玩具 (other toys), 玩具积木 (building blocks), 玩偶 (doll), 气球 (balloon), 拨浪鼓 (rattle), 风车 (pinwheel), 玩具胡萝卜 (toy carrot), 玩具火车 (toy train), 魔方 (Rubik's cube), 棋盘 (game board), 城堡模型 (castle model), 陀螺 (spinning top), 抓娃娃机 (claw machine), 玩具卡片 (toy cards).
- **Pet supplies**: 猫砂盆 (litter box), 猫爬架 (cat tree).
- **Food**: 零食 (snacks), 瓶子 (bottle).
- **Fruit**: 香蕉 (banana), 苹果 (apple), 西瓜 (watermelon), 菠萝 (pineapple), 橙子 (orange), 梨 (pear), 葡萄 (grapes), 草莓 (strawberry), 樱桃 (cherry), 芒果 (mango), 桃子 (peach), 橘子 (mandarin), 柚子 (pomelo), 枇杷 (loquat), 火龙果 (dragon fruit), 哈密瓜 (cantaloupe).
- **Other**: 蔬菜 (vegetables), 易拉罐 (can), 洗手池 (washbasin), 订书机 (stapler), 眼镜盒 (glasses case).

The `SHOE` model recognizes a limited set of shoes; extending it requires training and uploading custom weights. Select `OvdEndpoint.OVD` (default) or `OvdEndpoint.SHOE` with `entry`.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | Request object `DetectObjectsRequest`, with fields described below |
| `timeout` | HTTP request timeout in seconds |

**Fields within `req`**:

| Field | Description |
|:---|:---|
| `rgb_image` | RGB image, usually a `numpy.ndarray` with shape H×W×C |
| `labels` | List of open-vocabulary label strings; parent labels such as `"玩具"` (toys) are automatically expanded into their child labels |
| `position_region` | Optional semantic region name, such as `"客厅"` (living room); restrict detection to this region |
| `payload` | Optional supporting object name, such as `"桌子"` (table); combine with `position_region` to narrow detection further |
| `ovd_property` | `OvdQueryProperty`, specifying queried attributes such as color, shape, or person |
| `ovd_obj_thresh` | OVD score threshold |
| `box_obj_thresh` | Bounding-box score threshold |
| `entry` | `OvdEndpoint` (`OVD` or `SHOE`), selecting the server subpath |

**Returns**:

`DetectObjectsResponse`: `rgb_image`, plus `items` and `items_unknow` containing parsed `ObjectDetection` lists.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest, OvdEndpoint

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
req = DetectObjectsRequest(rgb_image=img, labels=["鞋子"], entry=OvdEndpoint.SHOE)
resp = robot.eco_detect_objects(req, timeout=15.0)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o img.json
## Step 2: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(img.json).rgb_image.img, "labels": ["鞋子"], "entry": "SHOE"}, "timeout": 15.0}' -o resp.json
```

#### 5.1.2 `eco_build_embeddings`

**Signature** (`bajie_robot.py`):

```python
def eco_build_embeddings(images_rgb: 'Sequence[Union[np.ndarray, str]]', *, timeout: 'float' = 10.0) -> 'List[List[float]]'
```

**Overview**:

Generate embeddings for a batch of images, returning one feature vector per image. Pass the vectors to `eco_calc_similarity` to compare similarity.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `images_rgb` | RGB images, each a `numpy.ndarray` or PNG base64 string |
| `timeout` | Timeout in seconds |

**Returns**:

A list of feature vectors (`List[float]`), in the same order as `images_rgb`.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
vecs = robot.eco_build_embeddings([img])
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o img.json
## Step 2: eco_build_embeddings
bajie_sdk run eco_build_embeddings --json '{"images_rgb": [@(img.json).rgb_image.img]}' -o vecs.json
```

#### 5.1.3 `eco_calc_similarity`

**Signature** (`bajie_robot.py`):

```python
def eco_calc_similarity(req: 'CalcSimilarityRequest') -> 'float'
```

**Overview**:

Compare two images or two embeddings and return a similarity score between 0 and 1.

> Set the timeout inside `CalcSimilarityRequest`, not as a keyword argument. Each call must supply at least one input for side A and one for side B; neither side may be entirely empty.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `CalcSimilarityRequest` |

**Fields within `req`**:

| Field | Description |
|:---|:---|
| `image_a_base64` | Optional PNG base64 string for image A |
| `image_b_base64` | Optional PNG base64 string for image B |
| `embedding_a` | Optional feature vector for image A, obtained with `eco_build_embeddings` |
| `embedding_b` | Optional feature vector for image B |
| `timeout` | Timeout in seconds |

**Returns**:

A `float` similarity score; values closer to 1 indicate greater similarity.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, CalcSimilarityRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_view = robot.eco_captureImages(CameraType.HEAD)
arm_view = robot.eco_captureImages(CameraType.ARM)
embs = robot.eco_build_embeddings([head_view.rgb_image.img, arm_view.rgb_image.img])
s = robot.eco_calc_similarity(CalcSimilarityRequest(embedding_a=embs[0], embedding_b=embs[1]))
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_view.json
## Step 2: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o arm_view.json
## Step 3: eco_build_embeddings
bajie_sdk run eco_build_embeddings --json '{"images_rgb": [@(head_view.json).rgb_image.img, @(arm_view.json).rgb_image.img]}' -o embs.json
## Step 4: eco_calc_similarity
bajie_sdk run eco_calc_similarity --json '{"req": {"embedding_a": @(embs.json)[0], "embedding_b": @(embs.json)[1]}}' -o s.json
```

#### 5.1.4 `eco_pairwise`

**Signature** (`bajie_robot.py`):

```python
def eco_pairwise(frames: 'Sequence[tuple[Union[np.ndarray, str], Sequence[ObjectDetection]]]', *, timeout: 'float' = 15.0) -> 'List[tuple[str, str]]'
```

**Overview**:

Match objects across frames by visual similarity. Detections of the same physical object in different frames receive the same ``pair_id``.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `frames` | Sequence of frames, each an ``(image, objs)`` tuple |
| `timeout` | Timeout in seconds |

**Fields within `frames`**:

| Field | Description |
|:---|:---|
| `image` | RGB ``ndarray`` or PNG base64; **provides visual features for matching but is not itself paired** |
| `objs` | List of ``ObjectDetection`` instances to pair in this frame, obtained from OVD |
| Note | **Objects are the pairing units**: visually similar objects in different frames form a pair; objects from multiple images may be matched together |

**Returns**:

A list of ``(pair_id, item_id)`` tuples, each associating an input detection with a cross-frame pair.
    ``pair_id`` is the server-generated identifier shared by detections of the same object across frames.
    ``item_id`` is the corresponding ``ObjectDetection.uuid``, which can be used to find the original detection in the input ``objs``.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest, OvdEndpoint

robot = BajieRobot("10.88.41.120", auto_connect=True)
view = robot.eco_captureImages(CameraType.HEAD)
objs = list(robot.eco_detect_objects(
    DetectObjectsRequest(rgb_image=view.rgb_image.img, labels=["鞋子"], entry=OvdEndpoint.SHOE),
).items)
links = robot.eco_pairwise([(view.rgb_image.img, objs)])
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o view.json
## Step 2: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(view.json).rgb_image.img, "labels": ["鞋子"], "entry": "SHOE"}}' -o objs.json
## Step 3: eco_pairwise
bajie_sdk run eco_pairwise --json '{"frames": [[@(view.json).rgb_image.img, @(objs.json).items]]}' -o links.json
```

#### 5.1.5 `eco_shoe_placement_plan`

**Signature** (`bajie_robot.py`):

```python
def eco_shoe_placement_plan(view: 'RGBDViewWithPose', place_region: 'Sequence[Sequence[float]]', front_edge: 'Sequence[Sequence[float]]', paired_bbox: 'Sequence[PairedBBox]', *, move_all: 'bool' = True, timeout: 'float' = 20.0) -> 'List[MovePlanStep]'
```

**Overview**:

Generate a shoe-placement plan from shoe detection boxes and a placement region.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `view` | Sequence of `RGBDViewWithPose` objects |
| `place_region` | Polygon vertices of the placement region: a list of 3D points in the map frame |
| `front_edge` | Front-edge polyline belonging to `place_region`; navigation points are generated in front of this edge |
| `paired_bbox` | List of `PairedBBox` objects (`bbox`, `pair_id`, optional `is_tilted`) |
| `move_all` | `True`: plan to organize all shoes; `False`: leave shoes that already meet the criteria in place |
| `timeout` | Timeout in seconds, applied to both projection and placement planning |

**Returns**:

A list of `MovePlanStep` objects (`step_id`, `from_bbox`, `to_bbox`).

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest, OvdEndpoint, PairedBBox

robot = BajieRobot("10.88.41.120", auto_connect=True)
view = robot.eco_captureImages(CameraType.HEAD)
obs = robot.eco_detect_objects(
    DetectObjectsRequest(rgb_image=view.rgb_image.img, labels=["鞋子"], entry=OvdEndpoint.SHOE),
)
items = [PairedBBox(bbox=(0,0,0,0), pair_id=0)]

if obs.items:
    steps = robot.eco_shoe_placement_plan(
        view,
        [[1.2, 0.6, 0.0], [1.2, -0.6, 0.0], [0.4, -0.6, 0.0], [0.4, 0.6, 0.0]],
        [[0.4, -0.6, 0.0], [0.4, 0.6, 0.0]],
        items, timeout=15.0,
    )
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o view.json
## Step 2: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(view.json).rgb_image.img, "labels": ["鞋子"], "entry": "SHOE"}}' -o obs.json
## Step 3: eco_shoe_placement_plan
bajie_sdk run eco_shoe_placement_plan --json '{"view": @(view.json), "place_region": [[1.2, 0.6, 0.0], [1.2, -0.6, 0.0], [0.4, -0.6, 0.0], [0.4, 0.6, 0.0]], "front_edge": [[0.4, -0.6, 0.0], [0.4, 0.6, 0.0]], "paired_bbox": "items", "timeout": 15.0}' -o steps.json
```

#### 5.1.6 `eco_vlm_desk_sort_plan`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_desk_sort_plan(req: 'VlmPlanRequest', *, timeout: 'float' = 10.0) -> 'VlmPlanResponse'
```

**Overview**:

VLM desk-organization planning generates a sequence of pick-and-place steps from an image, user intent, and perception results. Optional `judge_input` supplies evaluation feedback, while `memory_input` supplies memory such as past user preferences.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `VlmPlanRequest` request object |
| `timeout` | Timeout in seconds |

**Fields within `req`**:

| Field | Description |
|:---|:---|
| `image` | RGB image (`numpy.ndarray`) |
| `user_input` | Description of the user's intent |
| `perception` | Perception results (`Sequence[NamedBBox]`) |
| `judge_input` | Optional organization-evaluation input |
| `memory_input` | Optional memory input |

**Returns**:

`VlmPlanResponse`: echoed `user_input`, reasoning in `reason`, and a sequence of pick-and-place `steps`.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, VlmPlanRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
items = robot.eco_vlm_perception(img)
result = robot.eco_vlm_desk_sort_plan(
    VlmPlanRequest(image=img, user_input="整理桌面", perception=items)
)
print(result.reason)
for step in result.steps:
    print(step.step_id, step.from_bbox, step.to_bbox)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o img.json
## Step 2: eco_vlm_perception
bajie_sdk run eco_vlm_perception --json '{"image": @(img.json).rgb_image.img}' -o items.json
## Step 3: eco_vlm_desk_sort_plan
bajie_sdk run eco_vlm_desk_sort_plan --json '{"req": {"image": @(img.json).rgb_image.img, "user_input": "整理桌面", "perception": @(items.json)}}' -o result.json
```

#### 5.1.7 `eco_vlm_perception`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_perception(image: 'np.ndarray', *, timeout: 'float' = 10.0) -> 'List[NamedBBox]'
```

**Overview**:

VLM desk-object perception: take an image of a desk and return a list of object names and bounding boxes.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `image` | RGB `ndarray`。 |
| `timeout` | Timeout in seconds |

**Returns**:

A list of `NamedBBox` objects, usable as the `perception` argument of `eco_vlm_desk_sort_plan`.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
items = robot.eco_vlm_perception(img)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o img.json
## Step 2: eco_vlm_perception
bajie_sdk run eco_vlm_perception --json '{"image": @(img.json).rgb_image.img}' -o items.json
```

#### 5.1.8 `eco_vlm_detect_objects`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_detect_objects(image: 'np.ndarray', object_name: 'str', *, timeout: 'float' = 10.0) -> 'List[ObjectDetection]'
```

**Overview**:

General VLM detection: provide an image and object name to receive detected objects.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `image` | RGB `ndarray`。 |
| `object_name` | Object name |
| `timeout` | Timeout in seconds |

**Returns**:

A list of `ObjectDetection` objects.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
items = robot.eco_vlm_detect_objects(img, object_name="杯子")
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o img.json
## Step 2: eco_vlm_detect_objects
bajie_sdk run eco_vlm_detect_objects --json '{"image": @(img.json).rgb_image.img, "object_name": "杯子"}' -o items.json
```

#### 5.1.9 `eco_vlm_match`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_match(req: 'DeskIntentMatchRequest', *, timeout: 'float' = 10.0) -> 'tuple[int, int, int, int]'
```

**Overview**:

VLM desk matching maps an object's bounding box in the head-camera image to its box in the arm-camera image.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | Structure containing `arm_image` (arm RGB), `base_image` (head RGB), and `bbox` (`[x1,y1,x2,y2]` in the head image) |
| `timeout` | Timeout in seconds |

**Returns**:

The pixel bounding box `(x1, y1, x2, y2)` in the arm-camera image.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DeskIntentMatchRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_view = robot.eco_captureImages(CameraType.HEAD)
arm_view = robot.eco_captureImages(CameraType.ARM)
bbox = robot.eco_vlm_match(
    DeskIntentMatchRequest(arm_image=arm_view.rgb_image.img, base_image=head_view.rgb_image.img, bbox=(100, 50, 300, 250)),
    timeout=15.0,
)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_view.json
## Step 2: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o arm_view.json
## Step 3: eco_vlm_match
bajie_sdk run eco_vlm_match --json '{"req": {"arm_image": @(arm_view.json).rgb_image.img, "base_image": @(head_view.json).rgb_image.img, "bbox": [100, 50, 300, 250]}, "timeout": 15.0}' -o bbox.json
```

#### 5.1.10 `eco_vlm_suggest_angle`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_suggest_angle(image_angles: 'Sequence[tuple[np.ndarray, float]]', *, timeout: 'float' = 10.0) -> 'float'
```

**Overview**:

Recommend a head viewing angle from desk images taken at multiple camera angles; return the angle providing the best view.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `image_angles` | `[(image, angle), ...]`, where each entry is an `(RGB ndarray, head angle in radians)` tuple |
| `timeout` | Timeout in seconds |

**Returns**:

Recommended head angle in radians.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
view1 = robot.eco_captureImages(CameraType.HEAD)
robot.eco_setRobotHead(0.8)
view2 = robot.eco_captureImages(CameraType.HEAD)
angle = robot.eco_vlm_suggest_angle([
    (view1.rgb_image.img, 0.3),
    (view2.rgb_image.img, 0.8),
])
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o view1.json
## Step 2: eco_setRobotHead
bajie_sdk run eco_setRobotHead --json '{"value": 0.8}'
## Step 3: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o view2.json
## Step 4: eco_vlm_suggest_angle
bajie_sdk run eco_vlm_suggest_angle --json '{"image_angles": [[@(view1.json).rgb_image.img, 0.3], [@(view2.json).rgb_image.img, 0.8]]}' -o angle.json
```

#### 5.1.11 `eco_vlm_judge`

**Signature** (`bajie_robot.py`):

```python
def eco_vlm_judge(tidy_image: 'np.ndarray', user_input: 'str', *, timeout: 'float' = 10.0) -> 'VlmJudgeResponse'
```

**Overview**:

Evaluate desk organization using a newly captured image and the user's requirements, and determine whether the result meets those requirements.

> Configure the VLM model API on the Bajie Robot Web settings page before using VLM interfaces.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `tidy_image` | RGB `ndarray`: a new desk image captured after organization |
| `user_input` | User requirement, matching the text supplied to `eco_vlm_desk_sort_plan` |
| `timeout` | Timeout in seconds |

**Returns**:

`VlmJudgeResponse`：
- `is_tidy`: whether the organization requirement is met (`bool`).
- `reason`: explanation of the evaluation or why the result fails (`str`).
- `score`: score of the resulting state, from 0 to 1 (`float`).

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
tidy_img = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
result = robot.eco_vlm_judge(tidy_img, "整理桌面")
if not result.is_tidy:
    print(f"需进一步整理: {result.reason}")
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o tidy_img.json
## Step 2: eco_vlm_judge
bajie_sdk run eco_vlm_judge --json '{"tidy_image": @(tidy_img.json).rgb_image.img, "user_input": "整理桌面"}' -o result.json
```

#### 5.1.12 `eco_put_where_summary`

**Signature** (`bajie_robot.py`):

```python
def eco_put_where_summary(req: 'PutWhereSummaryRequest', *, timeout: 'float' = 30.0) -> 'List[float]'
```

**Overview**:

Generate a PutWhere summary for guided placement.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `PutWhereSummaryRequest` |
| `timeout` | Timeout in seconds |

**Fields within `req`**:

| Field | Description |
|:---|:---|
| `carrier` | Supporting object or container name |
| `carrier_direct` | Description of the carrier's orientation |
| `image` | Scene image as a `numpy.ndarray` |
| `obj_image` | Target-object image as a `numpy.ndarray` |
| `placeholder` | Placeholder description string |
| `summary` | Task description |

**Returns**:

Recommended placement coordinates in pixels: **4** values for a carrier box or **2** for a single point.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, PutWhereSummaryRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
scene = robot.eco_captureImages(CameraType.HEAD).rgb_image.img
obj = robot.eco_captureImages(CameraType.ARM).rgb_image.img
r = robot.eco_put_where_summary(PutWhereSummaryRequest(
    carrier="桌子", carrier_direct="前", image=scene, obj_image=obj,
    placeholder="桌子", summary="桌面整理",
))
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o scene.json
## Step 2: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o obj.json
## Step 3: eco_put_where_summary
bajie_sdk run eco_put_where_summary --json '{"req": {"carrier": "桌子", "carrier_direct": "前", "image": @(scene.json).rgb_image.img, "obj_image": @(obj.json).rgb_image.img, "placeholder": "桌子", "summary": "桌面整理"}}' -o r.json
```

### 5.2 Mapping and navigation

Call `robot.Connect()` before using these interfaces.

#### 5.2.1 `eco_autoMapBuild`

**Signature** (`bajie_robot.py`):

```python
def eco_autoMapBuild(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Automatic mapping: fully automatic SLAM and semantic mapping.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `timeout_sec` | Maximum time in seconds to wait for task completion (`finish`) |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, Command
import time

robot = BajieRobot("10.88.41.120", auto_connect=True)
task_id = robot.eco_autoMapBuild(timeout_sec=120.0, on_task_done=lambda _: None)
time.sleep(10)
robot.eco_missionControl(Command.CANCEL, task_id)
```

**CLI example**:

```bash
## Step 1: eco_autoMapBuild
bajie_sdk run eco_autoMapBuild --json '{"timeout_sec": 120.0}' --background -o task_id.json
sleep 10
## Step 2: eco_missionControl
bajie_sdk run eco_missionControl --json '{"cmd": "CANCEL", "task_id": @(task_id.json)}'
```

#### 5.2.2 `eco_semanticMapBuild`

**Signature** (`bajie_robot.py`):

```python
def eco_semanticMapBuild(area_info: 'Sequence[AreaInfo]', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Semantic mapping.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `area_info` | Sequence of `AreaInfo` objects, each containing `area_id` and `area_name` |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, AreaInfo

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_semanticMapBuild([AreaInfo(area_id="r1", area_name="客厅")])
```

**CLI example**:

```bash
bajie_sdk run eco_semanticMapBuild --json '{"area_info": [{"area_id": "r1", "area_name": "客厅"}]}' -o st.json
```

#### 5.2.3 `eco_manageSemanticMap`

**Signature** (`bajie_robot.py`):

```python
def eco_manageSemanticMap(cmd: 'Union[SemanticMapManagerCmd, int]', object_info: 'SemanticMapManagerObjectInfo', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[SemanticMapManagerResponse], None]]' = None) -> 'Union[SemanticMapManagerResponse, str]'
```

**Overview**:

Add, query, update, or delete semantic-map objects.

> Notes:
> 1. For ADD, use a new UUID as the ID. After a successful addition, it appears in the `eco_robotFurniture` list.
> 2. For QUERY / MODIFY / DELETE, set `SemanticMapManagerObjectInfo.id` to a `FurnitureItem.fid` returned by `eco_robotFurniture()`. For QUERY, leave it empty to retrieve all entries or supply a fid to retrieve one.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `cmd` | `SemanticMapManagerCmd` (such as `ADD`, `QUERY`, `MODIFY`, or `DELETE`) or an enum-compatible integer |
| `object_info` | `SemanticMapManagerObjectInfo`（`id`, `model_level`, `mssid`, `model_name`, `name`, `content`, `direction`, `app_is_custom`）。 |
| `timeout_sec` | Maximum wait for a response/completion in seconds |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `SemanticMapManagerResponse` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import (
    BajieRobot, SemanticMapManagerCmd,
    SemanticMapManagerObjectInfo, SemanticMapModelLevel,
)

robot = BajieRobot("10.88.41.120", auto_connect=True)

# Query all entries (leave id empty)
resp = robot.eco_manageSemanticMap(SemanticMapManagerCmd.QUERY, SemanticMapManagerObjectInfo())
print(resp.objects_info)

# Query by fid
fid = robot.eco_robotFurniture().info[0].fid
resp = robot.eco_manageSemanticMap(SemanticMapManagerCmd.QUERY, SemanticMapManagerObjectInfo(id=fid))

# Add new furniture
import uuid
robot.eco_manageSemanticMap(
    SemanticMapManagerCmd.ADD,
    SemanticMapManagerObjectInfo(
        id=str(uuid.uuid4()), model_level=SemanticMapModelLevel.CARRIER,
        model_name="桌子", direction=[[1.0, 0.0], [1.0, 1.0]],
        content=[[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]],
        name="书桌",
    ),
)
```

**CLI example**:

```bash
## Query all entries
bajie_sdk run eco_manageSemanticMap --json '{"cmd": "QUERY", "object_info": {}}' -o resp.json
## Query by fid
bajie_sdk run eco_manageSemanticMap --json '{"cmd": "QUERY", "object_info": {"id": "fid"}}' -o resp.json
## Add new furniture
bajie_sdk run eco_manageSemanticMap --json '{"cmd": "ADD", "object_info": {"id": {}, "model_level": "CARRIER", "model_name": "桌子", "direction": [[1.0, 0.0], [1.0, 1.0]], "content": [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]], "name": "书桌"}}'
```

#### 5.2.4 `eco_moveChassis`

**Signature** (`bajie_robot.py`):

```python
def eco_moveChassis(move_distance: 'float', move_angle: 'float', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Move the chassis relative to its current pose.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `move_distance` | Translation distance in meters |
| `move_angle` | Rotation angle in radians |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_moveChassis(0.1, 0.0)  # Move forward approximately 10 cm
```

**CLI example**:

```bash
bajie_sdk run eco_moveChassis --json '{"move_distance": 0.1, "move_angle": 0.0}' -o st.json
```

#### 5.2.5 `eco_navigateToPoint`

**Signature** (`bajie_robot.py`):

```python
def eco_navigateToPoint(req: 'PointNavigationRequest', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Navigate to a point in the map coordinate frame.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `PointNavigationRequest`（`x`, `y`, `yaw`） |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, PointNavigationRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_navigateToPoint(PointNavigationRequest(x=1.0, y=2.0, yaw=0.0))
```

**CLI example**:

```bash
bajie_sdk run eco_navigateToPoint --json '{"req": {"x": 1.0, "y": 2.0, "yaw": 0.0}}' -o st.json
```

#### 5.2.6 `eco_navigateToSemanticArea`

**Signature** (`bajie_robot.py`):

```python
def eco_navigateToSemanticArea(req: 'SemanticNavigationRequest', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Navigate to a semantic region.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `SemanticNavigationRequest`（`area_id`, `area_name`） |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, SemanticNavigationRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_navigateToSemanticArea(
    SemanticNavigationRequest(area_id="", area_name="客厅")
)
```

**CLI example**:

```bash
bajie_sdk run eco_navigateToSemanticArea --json '{"req": {"area_id": "", "area_name": "客厅"}}' -o st.json
```

#### 5.2.7 `eco_leaveDock`

**Signature** (`bajie_robot.py`):

```python
def eco_leaveDock(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Leave the charging dock.

**Python example**:

```python
from bajie_sdk import BajieRobot
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_leaveDock()
```

**CLI example**:

```bash
bajie_sdk run eco_leaveDock --json '{"timeout_sec": 30.0}' -o st.json
```

#### 5.2.8 `eco_relocate`

**Signature** (`bajie_robot.py`):

```python
def eco_relocate(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Relocalize the robot.

**Python example**:

```python
from bajie_sdk import BajieRobot
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_relocate()
```

**CLI example**:

```bash
bajie_sdk run eco_relocate --json '{"timeout_sec": 30.0}' -o st.json
```

#### 5.2.9 `eco_startRecharge`

**Signature** (`bajie_robot.py`):

```python
def eco_startRecharge(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Return to the charging dock.

**Python example**:

```python
from bajie_sdk import BajieRobot, Command
import time

robot = BajieRobot("10.88.41.120", auto_connect=True)
task_id = robot.eco_startRecharge(timeout_sec=300.0, on_task_done=lambda _: None)
time.sleep(10)
robot.eco_missionControl(Command.CANCEL, task_id)
```

**CLI example**:

```bash
## Step 1: eco_startRecharge
bajie_sdk run eco_startRecharge --json '{"timeout_sec": 300.0}' --background -o task_id.json
sleep 10
## Step 2: eco_missionControl
bajie_sdk run eco_missionControl --json '{"cmd": "CANCEL", "task_id": @(task_id.json)}'
```

### 5.3 Images and poses

Call `robot.Connect()` before using these interfaces.

#### 5.3.1 `eco_captureImages`

**Signature** (`bajie_robot.py`):

```python
def eco_captureImages(camera_type: 'Union[CameraType, int]', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[RGBDViewWithPose], None]]' = None) -> 'Union[RGBDViewWithPose, str]'
```

**Overview**:

Capture one camera frame. `CameraType.ARM` (1) selects the arm camera; `CameraType.HEAD` (2) selects the head camera.
> The coordinate frame of ``RGBDViewWithPose.tf_goal`` depends on the camera:
> For the **head camera (HEAD)**, ``tf_goal`` uses the ``map`` frame.
> For the **arm camera (ARM)**, ``tf_goal`` uses the ``base_footprint`` frame.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `camera_type` | `CameraType` or an enum-compatible integer |
| `timeout_sec` | Maximum time in seconds to wait for the image `finish` message |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `RGBDViewWithPose` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
img = robot.eco_captureImages(CameraType.ARM)
```

**CLI example**:

```bash
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o img.json
```

#### 5.3.2 `eco_computeObjectPose`

**Signature** (`bajie_robot.py`):

```python
def eco_computeObjectPose(named_bbox: 'Union[Sequence[NamedBBox], Sequence[tuple[int, int, int, int]]]', view: 'RGBDViewWithPose', *, timeout_sec: 'float' = 6.0, on_task_done: 'Optional[Callable[[List[ObjectPose3D]], None]]' = None) -> 'Union[List[ObjectPose3D], str]'
```

**Overview**:

Compute the 6D pose of an object inside a detection box using RGBD data and the map-frame pose.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `named_bbox` | List of `NamedBBox` objects or `list[tuple[int,int,int,int]]` |
| `view` | `RGBDViewWithPose`（`rgb_image` / `depth_image` / `tf_goal`）。 |
| `timeout_sec` | Maximum time in seconds to wait for `finish` containing `pose_results` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `list[ObjectPose3D]` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, NamedBBox

robot = BajieRobot("10.88.41.120", auto_connect=True)
view = robot.eco_captureImages(CameraType.ARM)
poses = robot.eco_computeObjectPose(
    named_bbox=[NamedBBox(id=0, name="obj", bbox=(10, 20, 100, 200))],
    view=view, timeout_sec=5.0,
)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o view.json
## Step 2: eco_computeObjectPose
bajie_sdk run eco_computeObjectPose --json '{"named_bbox": [{"id": 0, "name": "obj", "bbox": [10, 20, 100, 200]}], "view": @(view.json), "timeout_sec": 5.0}' -o poses.json
```

### 5.4 High-level tasks

Call `robot.Connect()` before using these interfaces.

#### 5.4.1 `eco_locatePerson`

**Signature** (`bajie_robot.py`):

```python
def eco_locatePerson(req: 'FindPersonRequest', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Find a person in the specified region.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `FindPersonRequest`（`user_name`, `user_id`）。 |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, FindPersonRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_locatePerson(FindPersonRequest(user_name="张三"))
```

**CLI example**:

```bash
bajie_sdk run eco_locatePerson --json '{"req": {"user_name": "张三"}}' -o st.json
```

#### 5.4.2 `eco_robotSpeech`

**Signature** (`bajie_robot.py`):

```python
def eco_robotSpeech(text: 'str') -> 'str'
```

**Overview**:

App text-to-speech (TTS) in fire-and-forget mode.

Return immediately after sending the speech request, without waiting for a server response.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `text` | Text to speak |

**Returns**:

The task ID, formatted as ``speech_<uuid_hex>``, for tracking this speech request.
:raises RuntimeError: if sending fails.

**Python example**:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
tid = robot.eco_robotSpeech("请让一让")
```

**CLI example**:

```bash
bajie_sdk run eco_robotSpeech --json '{"text": "请让一让"}' -o tid.json
```

#### 5.4.3 `eco_findObject`

**Signature** (`bajie_robot.py`):

```python
def eco_findObject(req: 'SearchRequest', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[SearchResponse], None]]' = None) -> 'Union[SearchResponse, str]'
```

**Overview**:

Search for an object in a region. Supply a storage basket's 6D box in `filter_boxes` to exclude objects already stored inside it.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `SearchRequest`: `object` (`ObjectInfo`), `area` (`AreaInfo`), and optional `filter_boxes` (a list of `ObjectPose3D`) |
| `timeout_sec` | Maximum time in seconds to wait for search results in `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `SearchResponse` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, SearchRequest, ObjectInfo, AreaInfo

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_findObject(
    SearchRequest(object=ObjectInfo(obj_name="玩具"), area=AreaInfo(area_name="玩具收纳区"))
)
```

**CLI example**:

```bash
bajie_sdk run eco_findObject --json '{"req": {"object": {"obj_name": "玩具"}, "area": {"area_name": "玩具收纳区"}}}' -o st.json
```

#### 5.4.4 `eco_prepareRobotPose`

**Signature** (`bajie_robot.py`):

```python
def eco_prepareRobotPose(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Move the robot into its preparation pose at the start of a task.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_prepareRobotPose(timeout_sec=60.0)
```

**CLI example**:

```bash
bajie_sdk run eco_prepareRobotPose --json '{"timeout_sec": 60.0}' -o st.json
```

#### 5.4.5 `eco_finishRobotPose`

**Signature** (`bajie_robot.py`):

```python
def eco_finishRobotPose(*, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Return the robot to its ending pose when a task finishes.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_finishRobotPose()
```

**CLI example**:

```bash
bajie_sdk run eco_finishRobotPose --json '{"timeout_sec": 30.0}' -o st.json
```

#### 5.4.6 `eco_lookto`

**Signature** (`bajie_robot.py`):

```python
def eco_lookto(req: 'Union[ObjectPose3D, tuple[int, int, int, int]]', *, view: 'Optional[RGBDViewWithPose]' = None, camera_type: 'Union[CameraType, int]' = <CameraType.ARM: 1>, timeout_sec: 'float' = 30.0) -> 'MissionStatus'
```

**Overview**:

Aim for observation using either the arm or head camera. A bounding-box argument requires `view`; the SDK first calls `eco_computeObjectPose` using a fixed internal timeout of 6 seconds.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `ObjectPose3D` or a single bounding box `(x1, y1, x2, y2)` |
| `view` | Required when `req` is a bounding box; the RGBD view used to estimate the pose |
| `camera_type` | `CameraType.ARM` for arm-camera observation or `CameraType.HEAD` for head-camera observation |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |

**Returns**:

A `MissionStatus` task status.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_view = robot.eco_captureImages(CameraType.HEAD)
st = robot.eco_lookto((120, 80, 260, 300), view=head_view, camera_type=CameraType.ARM, timeout_sec=30.0)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_view.json
## Step 2: eco_lookto
bajie_sdk run eco_lookto --json '{"req": [120, 80, 260, 300], "view": @(head_view.json), "camera_type": "ARM", "timeout_sec": 30.0}' -o st.json
```

#### 5.4.7 `eco_pick`

**Signature** (`bajie_robot.py`):

```python
def eco_pick(view: 'RGBDViewWithPose', bbox: 'NamedBBox', *, timeout_sec: 'float' = 300.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Perform a precise grasp.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `view` | Arm-camera `RGBDViewWithPose` (`rgb`, `depth`, `tf_goal`) |
| `bbox` | `NamedBBox`, including the name and bounding-box pixel coordinates |
| `timeout_sec` | Maximum wait for `finish` in seconds; grasping can take longer |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
arm_view = robot.eco_captureImages(CameraType.ARM)
items = list(robot.eco_detect_objects(
    DetectObjectsRequest(rgb_image=arm_view.rgb_image.img, labels=["玩具"]),
).items)
if items:
    st = robot.eco_pick(arm_view, items[0].to_named_bbox_for_grab(), timeout_sec=300.0)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o arm_view.json
## Step 2: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(arm_view.json).rgb_image.img, "labels": ["玩具"]}}' -o items.json
## Step 3: eco_pick
bajie_sdk run eco_pick --json '{"view": @(arm_view.json), "bbox": @(items.json).items[0], "timeout_sec": 300.0}' -o st.json
```

#### 5.4.8 `eco_match_obj_views`

**Signature** (`bajie_robot.py`):

```python
def eco_match_obj_views(source_img: 'np.ndarray', ref_bbox: 'tuple[int, int, int, int]', target_img: 'np.ndarray', target_detections: 'Sequence[ObjectDetection]') -> 'NamedBBox'
```

**Overview**:

Match an object box across views: find the target detection most similar to the reference box.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `source_img` | Reference RGB image, usually from the head camera |
| `ref_bbox` | Reference box `(x1, y1, x2, y2)` |
| `target_img` | Target RGB image, usually from the arm camera |
| `target_detections` | Target-view detections (`ObjectDetection`); at least one is required |

**Returns**:

The `NamedBBox` most semantically similar to the reference, for subsequent precise grasping.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_view = robot.eco_captureImages(CameraType.HEAD)
arm_view = robot.eco_captureImages(CameraType.ARM)
arm_items = list(robot.eco_detect_objects(
    DetectObjectsRequest(rgb_image=arm_view.rgb_image.img, labels=["玩具"]),
).items)
best = robot.eco_match_obj_views(
    head_view.rgb_image.img, (120, 80, 260, 300),
    arm_view.rgb_image.img, arm_items,
)
```

**CLI example**:

```bash
## Step 1: eco_captureImages (HEAD)
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_view.json
## Step 2: eco_captureImages (ARM)
bajie_sdk run eco_captureImages --json '{"camera_type": "ARM"}' -o arm_view.json
## Step 3: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(arm_view.json).rgb_image.img, "labels": ["玩具"]}}' -o arm_items.json
## Step 4: eco_match_obj_views
bajie_sdk run eco_match_obj_views --json '{"source_img": @(head_view.json).rgb_image.img, "ref_bbox": [120, 80, 260, 300], "target_img": @(arm_view.json).rgb_image.img, "target_detections": @(arm_items.json).items}' -o best.json
```

#### 5.4.9 `eco_pick_with_arm_review`

**Signature** (`bajie_robot.py`):

```python
def eco_pick_with_arm_review(view: 'RGBDViewWithPose', object_bbox: 'NamedBBox', *, timeout_sec: 'float' = 100.0) -> 'MissionStatus'
```

**Overview**:

Pick with an arm-view review: observe with the arm camera, detect and match again in that image, and then perform a precise grasp.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `view` | Reference `RGBDViewWithPose`, usually a head-camera capture |
| `object_bbox` | `NamedBBox`: `id`, `name` (arm-image detection label; falls back to `object` when empty), and `bbox` |
| `timeout_sec` | Timeout for each mission in seconds |

**Returns**:

A `MissionStatus` task status.

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType, DetectObjectsRequest

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_view = robot.eco_captureImages(CameraType.HEAD)
items = list(robot.eco_detect_objects(
    DetectObjectsRequest(rgb_image=head_view.rgb_image.img, labels=["玩具"]),
).items)
if items:
    st = robot.eco_pick_with_arm_review(head_view, items[0].to_named_bbox_for_grab(), timeout_sec=120.0)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_view.json
## Step 2: eco_detect_objects
bajie_sdk run eco_detect_objects --json '{"req": {"rgb_image": @(head_view.json).rgb_image.img, "labels": ["玩具"]}}' -o items.json
## Step 3: eco_pick_with_arm_review
bajie_sdk run eco_pick_with_arm_review --json '{"view": @(head_view.json), "object_bbox": @(items.json).items[0], "timeout_sec": 120.0}' -o st.json
```

#### 5.4.10 `eco_place_3D`

**Signature** (`bajie_robot.py`):

```python
def eco_place_3D(req: 'ObjectPose3D', *, timeout_sec: 'float' = 300.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Place precisely: navigate automatically and complete placement using a 6D pose.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `req` | `ObjectPose3D`：`position`(`Vec3f`)、`orientation`(`Quatf`)、`box_length`(`Vec3f`)、`frame_id`。 |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

```python
from bajie_sdk import BajieRobot, ObjectPose3D, Vec3f, Quatf

robot = BajieRobot("10.88.41.120", auto_connect=True)
req = ObjectPose3D(position=Vec3f(x=1.0, y=2.0, z=0.0), orientation=Quatf(),
                   box_length=Vec3f(0.12, 0.1, 0.05), frame_id="map")
st = robot.eco_place_3D(req)
```

**CLI example**:

```bash
bajie_sdk run eco_place_3D --json '{"req": {"position": {"x": 1.0, "y": 2.0, "z": 0.0}, "orientation": {}, "box_length": {}, "frame_id": "map"}}' -o st.json
```

#### 5.4.11 `eco_place_with_view`

**Signature** (`bajie_robot.py`):

```python
def eco_place_with_view(view: 'RGBDViewWithPose', place_ref: 'Sequence[float]', recapture_place: 'bool' = False, *, timeout_sec: 'float' = 300.0) -> 'MissionStatus'
```

**Overview**:

Place an object: `recapture_place=False` selects semantic placement; `True` selects precise placement using reprojection.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `view` | Head-camera `RGBDViewWithPose` |
| `place_ref` | Pixel coordinates: **2** values for a point or **4** for a box whose center is used |
| `recapture_place` | `False` for semantic placement; `True` for precise placement |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |

**Python example**:

```python
from bajie_sdk import BajieRobot, CameraType

robot = BajieRobot("10.88.41.120", auto_connect=True)
head_rgbd = robot.eco_captureImages(CameraType.HEAD)
st = robot.eco_place_with_view(head_rgbd, [153.0, 230.0, 403.0, 384.0], recapture_place=False)
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_rgbd.json
## Step 2: eco_place_with_view
bajie_sdk run eco_place_with_view --json '{"view": @(head_rgbd.json), "place_ref": [153.0, 230.0, 403.0, 384.0], "recapture_place": false}' -o st.json
```

#### 5.4.12 `eco_place_in`

**Signature** (`bajie_robot.py`):

```python
def eco_place_in(view: 'RGBDViewWithPose', carrier_bbox: 'Sequence[float]', *, timeout_sec: 'float' = 300.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Place inside a container: use the first four values of `carrier_bbox` as the container box `[x1, y1, x2, y2]`.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
head_rgbd = robot.eco_captureImages(CameraType.HEAD)
st = robot.eco_place_in(head_rgbd, [153.0, 230.0, 403.0, 384.0])
```

**CLI example**:

```bash
## Step 1: eco_captureImages
bajie_sdk run eco_captureImages --json '{"camera_type": "HEAD"}' -o head_rgbd.json
## Step 2: eco_place_in
bajie_sdk run eco_place_in --json '{"view": @(head_rgbd.json), "carrier_bbox": [153.0, 230.0, 403.0, 384.0]}' -o st.json
```

### 5.5 Body control

Call `robot.Connect()` before using these interfaces.

#### 5.5.1 `eco_setRobotHeight`

**Signature** (`bajie_robot.py`):

```python
def eco_setRobotHeight(value: 'float', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Control body lift height. `value` is in [0, 0.44] meters: 0 is lowest and 0.44 is highest. Out-of-range values are clamped with a warning.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_setRobotHeight(0.22)
```

**CLI example**:

```bash
bajie_sdk run eco_setRobotHeight --json '{"value": 0.22}' -o st.json
```

#### 5.5.2 `eco_setRobotHead`

**Signature** (`bajie_robot.py`):

```python
def eco_setRobotHead(value: 'float', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Control head pitch. `value` is in [0, 1.3] radians: 0 is lowest, 0.83 is horizontal, and 1.3 is highest. Out-of-range values are clamped with a warning.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_setRobotHead(0.83)
```

**CLI example**:

```bash
bajie_sdk run eco_setRobotHead --json '{"value": 0.83}' -o st.json
```

#### 5.5.3 `eco_setRobotArmMode`

**Signature** (`bajie_robot.py`):

```python
def eco_setRobotArmMode(mode: 'Union[RobotArmCtrlMode, int]', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Control the arm or gripper mode.

`mode` values: `ARM_HOME(2)` home, `GRIPPER_OPEN(6)` open, `GRIPPER_CLOSE(7)` close, `UNBOX_POSE(9)` unboxing pose, and `GRIPPER_MAINTENANCE(40)` maintenance pose.

**Python example**:

```python
from bajie_sdk import BajieRobot, RobotArmCtrlMode

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_setRobotArmMode(RobotArmCtrlMode.ARM_HOME)
```

**CLI example**:

```bash
bajie_sdk run eco_setRobotArmMode --json '{"mode": "ARM_HOME"}' -o st.json
```

#### 5.5.4 `eco_setRobotPose`

**Signature** (`bajie_robot.py`):

```python
def eco_setRobotPose(object_pose: 'Sequence[PoseFrame]', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Control the arm pose (mission `robot_pose_ctrl`). Each entry uses `header.frame_id`, `position`, and `orientation`. The frame ID identifies the pose frame (such as `base_link` or a device-defined camera frame) and must match the frame used for `position` and `orientation`.

**Python example**:

Read the current end-effector pose, apply a small offset, and send the new pose:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
current = robot.eco_getArmCurrentPose("base_link")
target = current.current_pose
target.position.z += 0.05
st = robot.eco_setRobotPose([target])
```

**CLI example**:

```bash
## Step 1: query the current end-effector pose
bajie_sdk run eco_getArmCurrentPose --json '{"frame_id": "base_link"}' -o current.json
## Step 2: edit position / orientation in current.json as needed, then send it
bajie_sdk run eco_setRobotPose --json '{"object_pose": [@(current.json).current_pose]}' -o st.json
```

#### 5.5.5 `eco_getArmCurrentPose`

**Signature** (`bajie_robot.py`):

```python
def eco_getArmCurrentPose(frame_id: 'str', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[GetArmCurrentPoseResult], None]]' = None) -> 'Union[GetArmCurrentPoseResult, str]'
```

**Overview**:

Query the current end-effector pose (mission `arm_get_current_pose`). `frame_id` is required and must be nonempty, for example `"base_link"`.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `frame_id` | Requested pose frame, such as `"base_link"`; must not be empty |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `GetArmCurrentPoseResult` without `on_task_done`: `result`, `message`, `current_pose`, and mission-level `task_id` / `error_info`. With a callback, return `task_id`.

**Python example**:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
current = robot.eco_getArmCurrentPose("base_link")
print(current.result, current.current_pose.position)
```

**CLI example**:

```bash
bajie_sdk run eco_getArmCurrentPose --json '{"frame_id": "base_link"}' -o current.json
```

#### 5.5.6 `eco_armMoveToPose`

**Signature** (`bajie_robot.py`):

```python
def eco_armMoveToPose(object_pose: 'PoseFrame', *, timeout_sec: 'float' = 30.0, on_task_done: 'Optional[Callable[[MissionStatus], None]]' = None) -> 'Union[MissionStatus, str]'
```

**Overview**:

Move the end effector to a specified 6D pose (mission `arm_move_to_pose`). `object_pose.header.frame_id` is required and must be nonempty.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `object_pose` | Target `PoseFrame`; `header.frame_id` is required and must be nonempty |
| `timeout_sec` | Maximum time in seconds to wait for `finish` |
| `on_task_done` | If provided, invoke the callback at completion without blocking until finish; the method immediately returns `task_id` |

**Returns**:

Return `MissionStatus` without `on_task_done`, or `task_id` when a callback is supplied.

**Python example**:

Read the current end-effector pose, offset it slightly, and send the updated pose:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
current = robot.eco_getArmCurrentPose("base_link")
target = current.current_pose
target.position.z += 0.05
st = robot.eco_armMoveToPose(target)
```

**CLI example**:

```bash
## Step 1: query the current end-effector pose
bajie_sdk run eco_getArmCurrentPose --json '{"frame_id": "base_link"}' -o current.json
## Step 2: edit position / orientation in current.json as needed, then send it
bajie_sdk run eco_armMoveToPose --json '{"object_pose": @(current.json).current_pose}' -o st.json
```

### 5.6 Pause, resume, and cancel tasks

Call `robot.Connect()` before using these interfaces.

#### 5.6.1 `eco_cancelAllMissions`

**Signature** (`bajie_robot.py`):

```python
def eco_cancelAllMissions(*, timeout_sec: 'float' = 30.0) -> 'MissionStatus'
```

**Overview**:

Cancel all tasks.

**Python example**:

```python
robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_cancelAllMissions()
```

**CLI example**:

```bash
bajie_sdk run eco_cancelAllMissions --json '{"timeout_sec": 30.0}' -o st.json
```

#### 5.6.2 `eco_missionControl`

**Signature** (`bajie_robot.py`):

```python
def eco_missionControl(cmd: 'Command', task_id: 'str', *, timeout_sec: 'float' = 30.0) -> 'MissionStatus'
```

**Overview**:

Unified mission control: pause, resume, or cancel.

> SDK v3.0.0 returns `MissionStatus`, including error codes and version information.

**Fields** (request / arguments):

| Name | Description |
|:---|:---|
| `cmd` | Accepts only `Command.PAUSE`, `Command.RESUME`, or `Command.CANCEL` |
| `task_id` | Task-instance ID, which must match the intended task |
| `timeout_sec` | Maximum time in seconds to wait for `response` |

**Python example**:

```python
from bajie_sdk import BajieRobot, Command

robot = BajieRobot("10.88.41.120", auto_connect=True)
st = robot.eco_missionControl(Command.PAUSE, "semantic_navigation_0")
st = robot.eco_missionControl(Command.RESUME, "semantic_navigation_0")
st = robot.eco_missionControl(Command.CANCEL, "semantic_navigation_0")
```

**CLI example**:

```bash
bajie_sdk run eco_missionControl --json '{"cmd": "PAUSE", "task_id": "semantic_navigation_0"}' -o st.json
bajie_sdk run eco_missionControl --json '{"cmd": "RESUME", "task_id": "semantic_navigation_0"}' -o st.json
bajie_sdk run eco_missionControl --json '{"cmd": "CANCEL", "task_id": "semantic_navigation_0"}' -o st.json
```

### 5.7 Robot state

Call `robot.Connect()` first. After connecting, the SDK automatically retrieves the RobotInfo cache and updates it from server push messages.

#### 5.7.1 `eco_robotInfo`

**Signature** (`bajie_robot.py`):

```python
def eco_robotInfo() -> 'RobotInfo'
```

**Overview**:

Return a snapshot of the currently merged `robot_info` cache.

**Returns**:

`RobotInfo`, with these fields:
- `workState` — `WorkState`（`task_id`、`name`、`cmd`）；
- `battery` — `BatteryInfo`（`value`、`isCharge`、`mode`）；
- `alarm`: `List[int]` of alarm codes.
- `pos` — `Position`（`room`、`x`、`y`、`yaw`）；
- `mapinfo`: `MapInfo`, containing `mid`, `mname`, pixel dimensions, resolution, map data, and related fields.
- `furniture`: `Furniture` (`info: List[SemanticMapManagerObjectInfo]`), containing all semantic-map furniture and regions.

**Python example**:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot("10.88.41.120", auto_connect=True)
info = robot.eco_robotInfo()
if info.workState:
    print(info.workState.cmd)
```

**CLI example**:

```bash
bajie_sdk run eco_robotInfo --json '{}' -o info.json
```

#### 5.7.2 `eco_refreshRobotInfo`

**Signature** (`bajie_robot.py`):

```python
def eco_refreshRobotInfo(topics: 'Optional[List[str]]' = None, *, timeout_sec: 'float' = 5.0) -> 'None'
```

**Overview**:

Refresh manually, optionally selecting a subset of `topics`. See `RobotInfoTopic` for valid values. An empty `topics` list refreshes everything.

**Python example**:

```python
from bajie_sdk import BajieRobot, RobotInfoTopic

robot = BajieRobot("10.88.41.120", auto_connect=True)
robot.eco_refreshRobotInfo(timeout_sec=5.0)
robot.eco_refreshRobotInfo(
    topics=[RobotInfoTopic.WORK_STATE.value, RobotInfoTopic.BATTERY.value],
    timeout_sec=3.0,
)
```

**CLI example**:

```bash
bajie_sdk run eco_refreshRobotInfo --json '{"timeout_sec": 5.0}'
bajie_sdk run eco_refreshRobotInfo --json '{"topics": ["workState", "battery"], "timeout_sec": 3.0}'
```

#### 5.7.3 `eco_robotWorkState` ~ `eco_robotFurniture`

These interfaces read the corresponding state from the cache:

| Interface | Return type | Key fields |
|:---|:---|:---|
| `eco_robotWorkState()` | `Optional[WorkState]` | `task_id`, `name`, `cmd` |
| `eco_robotBattery()` | `Optional[BatteryInfo]` | `value`, `isCharge`, `mode` |
| `eco_robotAlarm()` | `Optional[List[int]]` | Alarm-code list |
| `eco_robotPosition()` | `Optional[Position]` | `room`, `x`, `y`, `yaw` |
| `eco_robotMapInfo()` | `Optional[MapInfo]` | `mid`, `mname`, `totalWidth`, `totalHeight`, grid data |
| `eco_robotFurniture()` | `Optional[Furniture]` | `info: List[SemanticMapManagerObjectInfo]` |

Return `None` if the state has not been received yet.

#### 5.7.4 `eco_bindRobotInfo` / `eco_unbindRobotInfo`

**Signature** (`bajie_robot.py`):

```python
def eco_bindRobotInfo(callback: 'Callable[[str, Any], None]', fields: 'Optional[List[str]]' = None) -> 'None'
def eco_unbindRobotInfo(callback: 'Callable[[str, Any], None]') -> 'None'
```

**Overview**:

Subscribe or unsubscribe to changes in `robot_info` fields. If `fields` is `None`, monitor all fields; callbacks receive `field_name="robot_info"` and a full snapshot as `new_value`.

**Python example**:

```python
from typing import Any
from bajie_sdk import BajieRobot

def on_change(field: str, val: Any) -> None:
    print(f"{field} -> {val}")

robot = BajieRobot("10.88.41.120", auto_connect=True)
robot.eco_bindRobotInfo(on_change)                        # Watch all fields
robot.eco_bindRobotInfo(on_change, fields=["workState"])  # Watch only workState
robot.eco_unbindRobotInfo(on_change)
```

**CLI example**:

```bash
bajie_sdk run eco_bindRobotInfo --json '{"callback": "on_change"}'
bajie_sdk run eco_bindRobotInfo --json '{"callback": "on_change", "fields": ["workState"]}'
bajie_sdk run eco_unbindRobotInfo --json '{"callback": "on_change"}'
```

---

## 6. Suggested learning path

For your first experience with the Python SDK, work through these stages:

| Stage | Goal | What to study |
|:---|:---|:---|
| **1. Installation** | Install the SDK | Follow [§2 Preparation](#2-preparation) and verify the installation |
| **2. First connection** | Connect to the robot | Run [§3.1 First program](#31-first-program-connect-and-read-robot-state) |
| **3. Basic control** | Move and capture images | Read [§5.2.4 `eco_moveChassis`](#524-eco_movechassis) and [§5.3.1 `eco_captureImages`](#531-eco_captureimages) |
| **4. CLI fluency** | Call APIs without writing code | Read [§4 CLI guide](#4-cli-guide) |
| **5. Perception** | Detect objects | Read [§5.1.1 `eco_detect_objects`](#511-eco_detect_objects) |
| **6. Pick and place** | Complete a pick-and-place cycle | Read [§3.3 Pick-and-place workflow](#33-pick-and-place-workflow) and [§5.4](#54-high-level-tasks) |
| **7. Mapping and navigation** | Move autonomously | Read [§5.2.1](#521-eco_automapbuild), [§5.2.5](#525-eco_navigatetopoint), and [§5.2.6](#526-eco_navigatetosemanticarea) |
| **8. VLM desk organization** | Organize with AI | Read [§5.1.6 `eco_vlm_desk_sort_plan`](#516-eco_vlm_desk_sort_plan) and its upstream/downstream interfaces |
| **9. Advanced usage** | Use callbacks and state subscriptions | Read [§3.4 Asynchronous callbacks](#34-asynchronous-callbacks), [§3.5 Connection events](#35-connection-events-and-error-handling), and [§5.7 Robot state](#57-robot-state) |

> **Troubleshooting**: if you encounter a problem, start with [§7 Troubleshooting](#7-troubleshooting).

---

## 7. Troubleshooting

### 7.1 Connect fails

- Check that the robot IP is correct.
- Confirm that the computer and robot are on the same network.
- Confirm that the WebSocket URL uses `ws://ROBOT_IP:9900/`.
- Check that the robot's body-control service (WebSocket/9900) is running.

### 7.2 CLI command not found

First check that the SDK is installed:

```bash
python3 -m bajie_sdk -h
```

If this works but the short `bajie_sdk` command does not, the alias/completion is not configured. You can continue with:

```bash
python3 -m bajie_sdk run eco_robotInfo --json '{}'
```

### 7.3 Unsure how to write JSON arguments

Start with:

```bash
bajie_sdk run eco_xxx --json-template
bajie_sdk -m eco_xxx
bajie_sdk -t TypeName
```

### 7.4 Task failure

First print:

```python
print(status.task_id)
print(status.error_info)
```

If `error_info` contains an error code, check its severity before deciding how to respond:

| Severity | Meaning | Suggested action |
|:---|:---|:---|
| `0` | Success | No action needed |
| `1` | Warning or recoverable error | Retry 1–3 times, or inspect parameters, the network, and service responses |
| `2` | Error | Investigate the scenario and stop the current workflow if necessary |
| `3` | Critical error | Inspect the environment, clear obstacles or adjust the target, then retry |

### 7.5 Task timeout

**A timeout does not necessarily cancel the task running on the robot.** To cancel explicitly:

```python
# Cancel all tasks
robot.eco_cancelAllMissions()

# Cancel a specific task
from bajie_sdk import Command
robot.eco_missionControl(Command.CANCEL, task_id)
```

### 7.6 Installation issues

| Problem | Action |
|:---|:---|
| `pip install bajie-sdk` cannot find a package | No public PyPI package exists; install the delivered `.whl` file (see §2.2) |
| `import bajie_sdk` fails after installation | Use the same `python3` interpreter as during installation; match the wheel to the platform and Python version |
| pip cannot download dependencies | Add `--no-deps` to the appropriate v3.0.0 wheel installation command in §2.2 |
| `PYTHONPATH` issue with an editable installation | In the `python_ws_sdk` source directory, run `export PYTHONPATH=.` or `pip install -e .` |

### 7.7 Common error codes

#### Success and general state

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x00000000` | `0` | `0` | Success | No action needed |
| `0x00000208` | `520` | `-` | General timeout | Check the network, robot services, and current task state |
| `0x00000242` | `578` | `-` | Robot-state query timed out | Retry the query and check the connection |
| `0x00000243` | `579` | `-` | Robot is charging with low battery | Wait for charging or avoid high-power tasks |
| `0x00000244` | `580` | `-` | Low battery while not charging | Recharge first |
| `0x00000245` | `581` | `-` | Robot is not idle | Query `eco_robotWorkState()` and cancel the current task if necessary |
| `0x00000253` | `595` | `-` | Robot is busy or battery is low | Wait until idle, cancel the task, or recharge first |

#### Task scheduling

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x00002000` | `8192` | `1` | Task resume failed | Check whether the task still exists |
| `0x00002001` | `8193` | `1` | Task pause failed | Check whether the task is running |
| `0x00002003` | `8195` | `1` | Task is not running | Stop sending pause/resume/cancel for this task |
| `0x00002004` | `8196` | `1` | Invalid task parameters | Check request structure and field types |
| `0x00002005` | `8197` | `1` | Task is already running | Wait for completion or cancel it first |
| `0x0000201c` | `8220` | `1` | Robot is charging | Leave the dock before movement or grasping |

#### Movement, mapping, and navigation

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x00002710` | `10000` | `1` | Invalid chassis-movement parameters | Check `move_distance` and `move_angle` |
| `0x00002711` | `10001` | `1` | Chassis movement timed out | Check the floor and obstacles |
| `0x00002720` | `10016` | `1` | Invalid navigation parameters | Check the target point or region |
| `0x00002721` | `10017` | `1` | Navigation timed out | Check target distance and blocked paths |
| `0x00002730` | `10032` | `1` | SLAM exploration service did not respond | Check the mapping service and retry |
| `0x00002740` | `10048` | `1` | Invalid semantic-exploration parameters | Check region information |
| `0x00002770` | `10096` | `1` | Invalid semantic-map management parameters | Check `id`, `model_level`, contours, and orientation |
| `0x00007002` | `28674` | `3` | No global route found | Check the starting point, critical route sections, sensor noise, and obstacles |
| `0x00007004` | `28676` | `3` | Route blocked by an object | Remove movable obstacles and retry |
| `0x00007006` | `28678` | `3` | Robot is in the lethal obstacle layer | Inspect nearby obstacles and intervene manually if needed |

#### Images, vision, and VLM

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x00002790` | `10128` | `1` | Invalid vision-model parameters | Check images, bounding boxes, and request structure |
| `0x00002791` | `10129` | `1` | Vision-model task timed out | Check VLM/vision services and the network; increase the timeout if appropriate |
| `0x00002792` | `10131` | `1` | Vision-model service did not respond | Check the service and retry |
| `0x00002793` | `10132` | `1` | No valid object detected | Change the viewpoint, adjust labels, or improve lighting |
| `0x000027A0` | `10144` | `1` | Invalid image-request parameters | Check `camera_type` |
| `0x000027A1` | `10145` | `1` | Image request timed out | Check the camera service and retry |

#### Arm, picking, and placing

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x000027E0` | `10208` | `1` | Adaptive arm-observation service did not respond | Retry and check the arm service |
| `0x000027E1` | `10209` | `1` | Invalid adaptive arm-observation parameters | Check bbox, view, and camera_type |
| `0x000027E2` | `10210` | `1` | Adaptive arm observation timed out | Change the viewing angle or retry |
| `0x00002840` | `10304` | `1` | Height-control task timed out | Check whether the lift mechanism is blocked |
| `0x00002842` | `10306` | `1` | Invalid height-control parameter | Keep `value` in `[0, 0.44]` |
| `0x00009000` | `36864` | `1` | Arm execution failed | Retry; use the general exception workflow after repeated failures |
| `0x00009001` | `36865` | `1` | Arm task timed out | Check for obstructions |
| `0x00009002` | `36866` | `1` | Arm trajectory planning failed | Remove obstacles |
| `0x00009004` | `36868` | `3` | Target is outside the arm workspace | Move the target or realign the robot |
| `0x00009006` | `36870` | `1` | Arm inverse kinematics failed | Observe again to generate a new grasp pose |
| `0x00009015` | `36885` | `1` | Tray is full; cannot place | Clear the tray or choose another placement location |
| `0x00009021` | `36897` | `1` | Arm did not grasp the object | Observe and pick again, or use object-search/nearby-search logic |

#### Charging, undocking, and battery

| Error code | Decimal | Severity | Meaning | Action |
|:---|:---|:---|:---|:---|
| `0x00002880` | `10368` | `1` | Recharge task timed out | Check the area around the charging dock and retry |
| `0x00002881` | `10369` | `1` | Recharge service did not respond | Check the recharge service |
| `0x000028b0` | `10416` | `1` | Battery too low | Recharge first |
| `0x000028b1` | `10417` | `1` | Battery query timed out | Retry reading the battery |
| `0x000028c0` | `10432` | `1` | Undocking timed out | Check for obstacles around the dock |
| `0x000028c3` | `10435` | `1` | Abnormal current during undocking | Stop the task and inspect charging contacts and chassis state |
| `0x00033001` | `208897` | `1` | Reflector and infrared signal not found | Check the dock, reflector, infrared signal, and occlusions |
