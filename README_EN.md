<div align="center">

[简体中文](README.md) | **English**

<img src="img/20260720-153905.png" alt="BAJIE Embodied AI Robot" width="520">

# BAJIE Embodied AI Robot SDK

**ECOVACS' First Full-Stack Open-Source Embodied AI Robot**

An end-to-end development platform spanning the robotic hardware foundation, atomic embodied capabilities, and real-world applications, built for developers, universities, and research institutions.

[Python SDK](python/README_EN.md) · [C++ SDK](cpp/README_EN.md) · [Getting Started](python/beginner_journey/README_EN.md) · [Application Demos](#application-demos) · [Release & License](#release--license)

</div>

---

## About BAJIE

BAJIE is ECOVACS' full-stack open-source robotics platform for embodied AI development. It integrates a 6-DoF robotic arm, a two-finger adaptive gripper, a multimodal perception system, and a dual-RK3588 compute architecture, providing an end-to-end development stack from low-level system debugging and robot control to environmental perception and task orchestration.

The software stack exposes comprehensive ROS 2 interfaces and dual-language SDKs for C++ and Python, with **45 atomic capabilities** spanning mapping and navigation, visual perception, object search, manipulator control, pick-and-place, speech interaction, and robot state management. The platform includes more than 2,800 lines of structured developer documentation, complete source code for application demos, a Gazebo simulation environment, RKNN model quantization tools, and Linux low-level debugging interfaces. Together, these resources accelerate algorithm validation, application development, and deployment on physical robots.

BAJIE is designed to lower the barrier to embodied AI development, foster an open technology ecosystem, and strengthen collaboration among industry, academia, and education. Our goal is to enable more developers to advance embodied intelligence and explore meaningful real-world applications.

## Platform Capabilities

| Layer | Open Capabilities | Typical Use Cases |
|:---|:---|:---|
| Robotic hardware | 6-DoF arm, two-finger adaptive gripper, mobile base, dual RK3588 compute architecture | Mobile manipulation, on-device inference, hardware extension |
| Multimodal perception | Head-mounted and wrist-mounted cameras, open-vocabulary detection, visual embedding matching, VLM-based scene understanding | Object detection, cross-view association, spatial reasoning |
| Mobility and manipulation | Autonomous and semantic mapping, waypoint and semantic navigation, object search, precision grasping, multiple placement strategies | Closed-loop perceive-navigate-manipulate tasks |
| Software interfaces | ROS 2, C++17 SDK, Python 3.10 SDK, Linux low-level debugging interfaces | Algorithm integration, task orchestration, system debugging |
| Development toolchain | Gazebo simulation, RKNN model quantization tools, CLI-based API inspection | Simulation-based validation, model deployment, rapid integration testing |
| Learning resources | 2,800+ lines of structured documentation, 10 Jupyter Notebook tutorials, complete demo source code | Robotics research, hands-on teaching, application prototyping |

## SDK Capability Matrix

The Python and C++ SDKs expose the same core robot capabilities while retaining idiomatic APIs for each language.

| Domain | Representative Capabilities | Python | C++ |
|:---|:---|:---:|:---:|
| Perception and reasoning | Open-vocabulary detection (OVD), visual embeddings and similarity, VLM-based perception/planning/evaluation | ✓ | ✓ |
| Mapping and navigation | Autonomous mapping, semantic maps, base motion, waypoint/semantic navigation, autonomous docking and charging | ✓ | ✓ |
| Imaging and pose estimation | Multi-camera image acquisition, 3D object pose estimation | ✓ | ✓ |
| High-level skills | Person/object search, speech, active viewpoint control, precision grasping, view-conditioned/3D/container placement | ✓ | ✓ |
| Whole-body control | Lift, head, arm mode, and whole-body posture control | ✓ | ✓ |
| Mission management | Synchronous/asynchronous execution, pause, resume, and cancellation | ✓ | ✓ |
| Robot telemetry | Battery level, localization, alarms, maps, semantic regions, and furniture metadata | ✓ | ✓ |

For the complete API reference, request and response schemas, and error codes, see the [Python SDK Documentation](python/README_EN.md) and [C++ SDK Documentation](cpp/README_EN.md).

## Quick Start

### Requirements

- Linux; Ubuntu x86_64 is recommended, while the onboard target is aarch64
- Python 3.10 for the Python SDK
- CMake 3.14+ and a C++17-compatible compiler for the C++ SDK
- The development host and robot connected to the same network
- A completed map for navigation tasks; a configured VLM API key in the robot management UI for VLM-powered capabilities

The robot display shows a management URL such as `http://10.10.10.11:17890`; `10.10.10.11` is the robot's IP address. Use this address when running on a development PC. Use `127.0.0.1` when the application runs onboard the robot.

### Python

Install the wheel matching the target architecture:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install ./bajie_sdk-2.1.0-cp310-cp310-linux_x86_64.whl
```

Connect to the robot and query its state:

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

Continue with the [Python Quick Start and API Reference](python/README_EN.md), or follow the [10-part interactive Jupyter Notebook course](python/beginner_journey/README_EN.md).

### C++

The repository includes public headers and prebuilt libraries for x86_64 and aarch64:

```bash
cd cpp
make build              # x86_64
make build ARCH=arm     # aarch64 cross-compilation
```

Build artifacts are written to `cpp/out/x86/` or `cpp/out/arm/`. Set the robot address before running a demo:

```bash
export ECO_ROBOT_HOST=10.10.10.11
./out/x86/toy_storage_demo ws://10.10.10.11:9900/
```

See the [C++ SDK Documentation](cpp/README_EN.md) for build dependencies, CMake integration, cross-compilation, and API examples.

## Application Demos

This repository includes complete, runnable end-to-end application source code. Each demo implements a full task loop with perception, planning, execution, retry handling, and safe task finalization rather than demonstrating isolated API calls.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-7558-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Desktop Organization" width="100%"><br>
      <strong>Desktop Organization</strong><br>
      VLM-based scene perception, language-conditioned task planning, pick-and-place execution, and outcome evaluation<br>
      <a href="python/desk_demo/README_EN.md">Python</a> · <a href="cpp/desk_demo/README_EN.md">C++</a>
    </td>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-1004-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Toy Storage" width="100%"><br>
      <strong>Toy Storage</strong><br>
      Object and container search, precision grasping, semantic placement, and multi-stage retry handling<br>
      <a href="python/toy_storage/README_EN.md">Python</a> · <a href="cpp/toy_storage_demo/README_EN.md">C++</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-5343-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Shoe Organization" width="100%"><br>
      <strong>Shoe Organization</strong><br>
      Shoe detection and pairing, cross-view association, pick-and-place planning, and orientation-aware placement<br>
      <a href="python/shoe_sorting/README_EN.md">Python</a> · <a href="cpp/shoe_sorting_demo/README_EN.md">C++</a>
    </td>
    <td width="50%" align="center">
      <img src="img/jimeng-2026-04-01-8084-给这张图图片1增加蓝色特效，内容保持不变_副本.png" alt="Toy Delivery and In-Home Assistance" width="100%"><br>
      <strong>Toy Delivery</strong><br>
      Object search, grasping, semantic navigation, and tabletop placement<br>
      <a href="python/delivery_demo/README_EN.md">Python</a> · <a href="cpp/delivery_demo/README_EN.md">C++</a>
    </td>
  </tr>
</table>

<p align="center">
  <img src="img/洗衣服_副本.jpg" alt="BAJIE in an in-home service scenario" width="48%">
</p>

## Repository Layout

```text
ecovacs_bajie_sdk/
├── python/
│   ├── beginner_journey/   # Notebook course from connection to pick-and-place
│   ├── desk_demo/          # Desktop organization
│   ├── delivery_demo/      # Toy delivery
│   ├── shoe_sorting/       # Shoe organization
│   ├── toy_storage/        # Toy storage
│   └── bajie_sdk-*.whl     # Python SDK for x86_64 and aarch64
├── cpp/
│   ├── depend/             # Public headers and prebuilt shared libraries
│   ├── desk_demo/          # Desktop organization
│   ├── delivery_demo/      # Toy delivery
│   ├── shoe_sorting_demo/  # Shoe organization
│   └── toy_storage_demo/   # Toy storage
├── img/                    # Product and application imagery
├── LICENSE
└── NOTICE
```

## Recommended Learning Path

1. Follow the [beginner course](python/beginner_journey/README_EN.md) to prepare the environment and establish the first robot connection.
2. Learn robot state and safety checks, image acquisition, open-vocabulary detection, and mobile-base navigation.
3. Complete the minimal perceive-detect-localize-grasp-place closed loop.
4. Study the demo closest to your target application and reuse its task orchestration, error handling, and retry strategies.
5. Consult the complete SDK references and compose atomic capabilities into a custom embodied AI application.

> [!IMPORTANT]
> Before commanding the manipulator, mobile base, or any pick-and-place task, ensure that the robot has sufficient battery power, is undocked, and has a clear operating area around both the arm and base. Keep the emergency stop accessible. Validate demos using lightweight, non-fragile, low-value objects.

## Release & License

- Current repository release: `2.1.0`
- Python release notes: [python/RELEASE_NOTE.md](python/RELEASE_NOTE.md)
- C++ release notes: [cpp/RELEASE_NOTE.md](cpp/RELEASE_NOTE.md)
- Licensed under the [Apache License 2.0](LICENSE); see [NOTICE](NOTICE) for third-party notices

Issues, application requests, and improvement proposals are welcome. Contributions of new embodied AI demos, learning materials, and toolchain integrations are also encouraged.
