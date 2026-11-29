<div align="center">

<img src="img/20260720-153905.png" alt="Bajie embodied intelligence robot" width="520">

# Bajie Embodied Intelligence Robot SDK

[中文](README.md) | **English**

**ECOVACS' first full-stack open-source embodied intelligence robot**

A complete platform for developers, universities, and research institutions, spanning robot hardware, fundamental embodied capabilities, and application scenarios.

[Python SDK](python/README_EN.md) · [C++ SDK](cpp/README_EN.md) · [Beginner course](python/beginner_journey/README_EN.md) · [Demo scenarios](#demo-scenarios) · [English documentation](#english-documentation) · [Contributing](CONTRIBUTING.md) · [Release notes](#version-and-license)

</div>

---

## About Bajie

Bajie is ECOVACS' full-stack open-source robot platform for embodied intelligence developers. It combines a six-degree-of-freedom arm, a two-finger dexterous gripper, multimodal perception, and dual RK3588 SoCs. Its development interfaces cover low-level debugging, robot control, perception, and task orchestration.

The software provides ROS 2 interfaces and C++ / Python SDKs with **45 atomic capabilities**, covering mapping and navigation, vision, object search, arm control, picking and placing, speech, and robot-state management. This repository provides structured developer documentation and complete scenario source code. The platform also includes a Gazebo simulation environment, RKNN model-quantization tools, and Linux low-level debugging interfaces for algorithm validation, application development, and deployment on real robots.

Bajie aims to make embodied intelligence development more accessible, support an open technical ecosystem, and connect education, research, and practical applications.

## Platform capabilities

| Layer | Available capabilities | Typical uses |
|:---|:---|:---|
| Hardware | Six-DoF arm, two-finger dexterous gripper, mobile chassis, dual RK3588 SoCs | Mobile manipulation, on-device inference, custom development |
| Multimodal perception | Head/arm cameras, open-vocabulary detection, image-feature matching, VLM scene understanding | Detection, cross-view matching, spatial understanding |
| Mobility and manipulation | Automatic/semantic mapping, point/semantic navigation, object search, precise grasping, multiple placement strategies | Closed-loop observe–move–manipulate tasks |
| Software interfaces | ROS 2, C++17 SDK, Python 3.10 SDK, Linux low-level debugging interfaces | Algorithm integration, application orchestration, system debugging |
| Developer tools | Gazebo simulation, RKNN model quantization, CLI API inspection | Simulation, model deployment, integration testing |
| Learning and examples | 2800+ lines of structured documentation, 10 introductory Notebook lessons, complete scenario source | Research experiments, teaching, application prototypes |

## SDK capability matrix

The Python and C++ SDKs expose the same core robot capabilities through idiomatic interfaces for each language.

| Area | Representative capabilities | Python | C++ |
|:---|:---|:---:|:---:|
| Perception and understanding | OVD, image embeddings and similarity, VLM perception/planning/evaluation | ✓ | ✓ |
| Mapping and navigation | Automatic mapping, semantic maps, chassis movement, point/semantic navigation, recharging | ✓ | ✓ |
| Images and poses | Multi-camera capture, object 3D pose estimation | ✓ | ✓ |
| High-level tasks | Person/object search, speech, observation, precise grasping, view/3D/container placement | ✓ | ✓ |
| Body control | Lift, head, arm modes, whole-body pose | ✓ | ✓ |
| Task management | Synchronous/asynchronous tasks, pause, resume, cancel | ✓ | ✓ |
| State queries | Battery, position, alarms, maps, semantic regions, furniture | ✓ | ✓ |

See the [Python SDK guide](python/README_EN.md) and [C++ SDK guide](cpp/README_EN.md) for interfaces, request fields, return values, and error handling.

## MoveIt 2 arm xyz control (real-robot validated)

The new [`moveit/`](moveit/README.md) directory contains the MoveIt work as a standalone, buildable ROS 2 workspace:

- `moveit/ros2_ws/src/bajie_moveit`: MoveIt 2 configuration, `move_xyz` planner CLI, `execute_plan` real-robot executor, `robot_state` capture, fake controller, launch/RViz.
- `moveit/ros2_ws/src/bajie_robot`: copy of the official URDF/mesh package, so the workspace is self-contained.
- `moveit/docs/`: `base_footprint` / `base_link` diagram, real-robot procedure, validation log.
- `moveit/AGENTS.md`: agent collaboration rules, findings, and append-only validation records.

Validated on the real robot: `/arm_controller/follow_joint_trajectory` executes
MoveIt plans; fingertip targets `(0.6,0.6,0.6)` and `(0.5,0.4,0.3)` were reached
with ≈1 mm error. Start here: [`moveit/README.md`](moveit/README.md).

> Read [`moveit/AGENTS.md`](moveit/AGENTS.md) before real-robot motion. The arm controller requires `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`.

## English documentation

- [Project overview](README_EN.md)
- [Python SDK: installation, CLI, and complete API reference](python/README_EN.md)
- [C++ SDK: build, integration, and complete API reference](cpp/README_EN.md)
- [Beginner Notebook course guide](python/beginner_journey/README_EN.md)
- Desk organization: [Python](python/desk_demo/README_EN.md) · [C++](cpp/desk_demo/README_EN.md)
- Toy storage: [Python](python/toy_storage/README_EN.md) · [C++](cpp/toy_storage_demo/README_EN.md)
- Shoe organization: [Python](python/shoe_sorting/README_EN.md) · [C++](cpp/shoe_sorting_demo/README_EN.md)
- Toy delivery: [Python](python/delivery_demo/README_EN.md) · [C++](cpp/delivery_demo/README_EN.md)

## Quick start

### Requirements

- Linux; Ubuntu x86_64 is recommended for development, while the robot uses aarch64.
- Python 3.10 for the Python SDK.
- CMake 3.14+ and a C++17 compiler for the C++ SDK.
- The development host and robot must be on the same network.
- Complete mapping before navigation tasks. Configure a VLM API key on the robot's settings page before using VLM capabilities.

The bottom of the robot screen shows an administration URL such as `http://10.10.10.11:17890`; `10.10.10.11` is the robot IP. Connect to that address from a PC, or use `127.0.0.1` for programs running on the robot itself.

### Python

Install the repository wheel matching your execution platform:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install ./bajie_sdk-3.0.0-cp310-cp310-linux_x86_64.whl
```

Connect to the robot and inspect its state:

```python
from bajie_sdk import BajieRobot

robot = BajieRobot(ws_url="ws://10.10.10.11:9900/")
if not robot.Connect(timeout_sec=8.0):
    raise RuntimeError("Unable to connect to the robot")

info = robot.eco_robotInfo()
print("Battery:", info.battery)
print("Work state:", info.workState)
print("Alarms:", info.alarm)

robot.Disconnect()
```

Continue with the [Python quick start and full API reference](python/README_EN.md), or follow the [interactive Notebook course guide](python/beginner_journey/README_EN.md).

### C++

The repository includes public headers and prebuilt x86_64 and aarch64 libraries:

```bash
cd cpp
make build              # x86_64
make build ARCH=arm     # Cross-compile for aarch64
```

Build outputs appear in `cpp/out/x86/` or `cpp/out/arm/`. Before running a demo, configure the robot address through the environment variable:

```bash
export ECO_ROBOT_HOST=10.10.10.11
./out/x86/toy_storage_demo ws://10.10.10.11:9900/
```

See the [C++ SDK guide](cpp/README_EN.md) for dependencies, CMake integration, cross-compilation, and API examples.

## Demo scenarios

The repository includes complete scenario implementations to read, modify, and run. Each workflow combines perception, planning, execution, retries, and safe cleanup.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-7558-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Desk organization" width="100%"><br>
      <strong>Desk organization</strong><br>
      VLM perception, natural-language planning, pick and place, and result evaluation<br>
      <a href="python/desk_demo/README_EN.md">Python</a> · <a href="cpp/desk_demo/README_EN.md">C++</a>
    </td>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-1004-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Toy storage" width="100%"><br>
      <strong>Toy storage</strong><br>
      Search for toys and baskets, grasp precisely, place semantically, and retry<br>
      <a href="python/toy_storage/README_EN.md">Python</a> · <a href="cpp/toy_storage_demo/README_EN.md">C++</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-5343-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Shoe organization" width="100%"><br>
      <strong>Shoe organization</strong><br>
      Detect and pair shoes, match across views, plan pick and place, and align orientation<br>
      <a href="python/shoe_sorting/README_EN.md">Python</a> · <a href="cpp/shoe_sorting_demo/README_EN.md">C++</a>
    </td>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-8084-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Toy delivery and daily assistance" width="100%"><br>
      <strong>Toy delivery</strong><br>
      Search, grasp, navigate semantically, and place on a tabletop<br>
      <a href="python/delivery_demo/README_EN.md">Python</a> · <a href="cpp/delivery_demo/README_EN.md">C++</a>
    </td>
  </tr>
</table>

<p align="center">
  <img src="img/洗衣服_副本.jpg" alt="Bajie robot in a daily assistance scenario" width="48%">
</p>

## Repository structure

```text
bajie_sdk/
├── python/
│   ├── beginner_journey/   # Notebook course: connection through pick and place
│   ├── desk_demo/          # Desk organization
│   ├── delivery_demo/      # Toy delivery
│   ├── shoe_sorting/       # Shoe organization
│   ├── toy_storage/        # Toy storage
│   └── bajie_sdk-3.0.0-*.whl  # x86_64 / aarch64 Python SDK
├── cpp/
│   ├── depend/             # Public headers and prebuilt libraries
│   ├── desk_demo/          # Desk organization
│   ├── delivery_demo/      # Toy delivery
│   ├── shoe_sorting_demo/  # Shoe organization
│   └── toy_storage_demo/   # Toy storage
├── moveit/                 # MoveIt 2 xyz control, real-robot execution, docs
├── img/                    # Project and scenario images
├── LICENSE
└── NOTICE
```

## Suggested learning path

1. Follow the [beginner course guide](python/beginner_journey/README_EN.md) to install the environment and make your first connection.
2. Learn state and safety checks, image capture, open-vocabulary detection, and navigation control.
3. Complete the minimal observe–detect–localize–pick–place cycle.
4. Study the complete demo closest to your application, reusing its orchestration, error handling, and retry strategies.
5. Use the full SDK references to compose atomic capabilities into your own embodied application.

> [!IMPORTANT]
> Before moving the arm/chassis or executing pick-and-place tasks, ensure sufficient battery, leave the charging dock, clear people and obstacles from the operating area, and keep emergency-stop access available. Test demos with lightweight, non-fragile, inexpensive objects.

## Quality checks

The repository uses Black for Python formatting, Ruff (or Pyflakes as a fallback) for static checks, and GCC with strict warnings for C++ examples:

```bash
python3 -m pip install -r requirements-dev.txt
./scripts/check_quality.sh
```

The quality script also checks SPDX license identifiers, Python syntax, and all x86_64 C++ examples. Resolve warnings before contributing; see the [contribution guide](CONTRIBUTING.md) (Chinese).

## Version and license

- Current repository release: `v3.0.0`.
- [Python release notes](python/RELEASE_NOTE.md) (Chinese).
- [C++ release notes](cpp/RELEASE_NOTE.md) (Chinese).
- Released under the [Apache License 2.0](LICENSE); see [NOTICE](NOTICE) for third-party notices.

Use [Issues](https://atomgit.com/ecovacs-bajie/bajie_sdk/issues) to report problems or suggest scenarios and improvements. Contributions of embodied-task examples, teaching materials, and toolchain support are welcome. Read the [contribution guide](CONTRIBUTING.md) (Chinese) for issue reporting, validation, and pull-request requirements.
