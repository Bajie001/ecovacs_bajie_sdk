[简体中文](README.md) | [English](README_EN.md)

# Toy Storage Demo (C++)

This demo implements a closed-loop household tidying task: find a storage container, search for toys outside it, grasp each toy, and place it into the container.

## Task Pipeline

1. Connect, enter the ready posture, relocalize, and search for the container.
2. Search for a toy while filtering detections inside the container.
3. Observe the target with the wrist camera, run open-vocabulary detection, and execute a precision grasp.
4. Observe the container with the head camera, infer a valid placement region with PutWhere, and execute container-aware placement.
5. Repeat until no uncollected toy remains, then return to the ending posture.

Grasping and placement each allow up to three retries. Signals trigger cooperative mission cancellation.

## Build and Run

```bash
cd cpp
make build              # x86_64
make build ARCH=arm     # aarch64

export ECO_ROBOT_HOST=10.10.10.11
./out/x86/toy_storage_demo ws://10.10.10.11:9900/
```

Requirements are Linux, CMake 3.14+, a C++17 compiler, and the SDK files under `cpp/depend/`. For onboard execution, use `127.0.0.1` as both the host and WebSocket address.
