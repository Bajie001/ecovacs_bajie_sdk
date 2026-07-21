[简体中文](README.md) | [English](README_EN.md)

# Toy Delivery Demo (C++)

This demo implements an end-to-end mobile-manipulation task with the `robot_sdk` shared library: locate a toy on the floor, grasp it, navigate to a table, and place it on the tabletop.

## Task Pipeline

1. Connect with `robot_sdk::Client::Connect` and enter the ready posture.
2. Update localization with `eco_MapRelocation` and search for the toy with `eco_Search`.
3. Move the wrist camera toward the target, acquire an image, run open-vocabulary detection, and execute a precision grasp.
4. Semantically navigate to the table and raise the body lift.
5. Acquire a head-camera image, infer a placement region with PutWhere, and execute view-conditioned placement.
6. Return to the ending posture.

Grasping and placement each allow up to three retries. `SIGINT` and `SIGTERM` trigger cooperative mission cancellation.

## Requirements

- Linux, CMake 3.14+, and a C++17 compiler
- SDK headers and prebuilt shared libraries under `../depend/`
- A completed semantic map, sufficient battery power, and a clear robot workspace

## Build and Run

```bash
cd cpp
make build              # x86_64
make build ARCH=arm     # aarch64

export ECO_ROBOT_HOST=10.10.10.11
./out/x86/delivery_demo ws://10.10.10.11:9900/
```

For an onboard deployment, use `ECO_ROBOT_HOST=127.0.0.1` and `ws://127.0.0.1:9900/`. Run `./out/x86/delivery_demo --help` for CLI help. The current demo searches for `玩具` and uses `桌子` as the semantic destination, so the map labels must match.
