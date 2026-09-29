# Toy Delivery (C++ Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

This C++ demo links the `robot_sdk` shared library to search for a toy on the floor, pick it up, navigate to a table, and place it on the tabletop. For SDK **v3.0.0**; see the [C++ SDK reference](../README_EN.md).

## Directory structure

```text
delivery_demo/
├── CMakeLists.txt       # Standalone CMake configuration
├── delivery_demo.cpp    # CLI entry point and complete workflow
├── README.md           # Chinese guide
└── README_EN.md        # English guide
```

## Dependencies

- Linux.
- CMake 3.14+.
- A C++17 compiler.
- `robot_sdk` headers and prebuilt shared libraries, found under `../depend/` by default.

## Workflow

1. Connect to the robot skill service: `robot_sdk::Client::Connect`.
2. Enter the preparation pose: `eco_RobotPreparePose`.
3. Relocalize: `eco_MapRelocation`.
4. Search for a toy in place: `eco_Search`.
5. Pick up the toy: observe with `eco_LookTo(HAND)`, capture an arm image with `eco_ImageQuery(CameraType::ARM)`, detect with `eco_DetectObjectsSimple`, and grasp with `eco_AccurateGrab`.
6. Navigate to the table region: `eco_SemanticNavigation`.
7. Raise the body: `eco_RobotHeightCtrl`.
8. Place on the tabletop: capture a head image with `eco_ImageQuery(CameraType::HEAD)`, request a recommendation with `PutWhereWithError`, parse `carrier_bbox` or `point_2ds`, and call `eco_PlaceWithView`.
9. Enter the ending pose: `eco_RobotEndingPose`.

## Retry policy

- After finding a toy, allow up to three grasp attempts.
- Each attempt repeats arm observation, capture, OVD detection, and precise grasping.
- Navigate to the table only after the grasp succeeds.
- Allow up to three placement attempts; each repeats head capture, PutWhere, and `eco_PlaceWithView`.
- Three consecutive grasp or placement failures end the task with failure.
- `SIGINT` and `SIGTERM` are registered; press `Ctrl+C` to interrupt.

## Build

### Build from the cpp directory

From the repository root:

```bash
cd cpp
make build              # x86, the default
make build ARCH=arm     # cross-compile for ARM
```

The executables are written to:

```text
out/x86/delivery_demo
out/arm/delivery_demo
```

### Build this module independently

From the repository root:

```bash
cd cpp/delivery_demo
cmake -S . -B build && cmake --build build
```

For a fresh ARM build directory:

```bash
cmake -S . -B build-arm -DARCH=arm && cmake --build build-arm
```

If the SDK headers and libraries are installed elsewhere, specify their root:

```bash
cmake -S . -B build -DCPP_SDK_ROOT=/path/to/sdk && cmake --build build
```

## Run

After a top-level build, run from `cpp/`:

```bash
./out/x86/delivery_demo
./out/x86/delivery_demo ws://10.10.10.12:9900/
```

After a standalone build, run from this module directory:

```bash
./build/bin/delivery_demo
./build/bin/delivery_demo ws://10.10.10.12:9900/
```

Show help from `cpp/`:

```bash
./out/x86/delivery_demo --help
```

## Connection and environment variables

- With no URL argument, the program calls `robot_sdk::eco_GetDefaultLinkUrl()`.
- `ECO_ROBOT_HOST` controls the default host; the robot skill service normally uses port `9900`.
- The program extracts the host IP from the supplied WebSocket URL and sets `ECO_ROBOT_HOST` for PutWhere and other perception HTTP services.
- If parsing fails, set `ECO_ROBOT_HOST` manually before running:

```bash
export ECO_ROBOT_HOST=10.10.10.12
```

Use the actual robot IP from a PC, or `127.0.0.1` when running on the robot.

## Current fixed parameters

- Search target: `玩具` (toy).
- Table semantic region: `桌子` (table), currently fixed in code and required to match the semantic map.
- Body-height target: `0.44`.
- PutWhere `placeholder`: `玩具`; `summary`: `将玩具放到桌面上` (put the toy on the tabletop).

## Notes

- This directory contains application example source and links the prebuilt `librobot_sdk.so` through `robot_sdk::robot_sdk_prebuilt`.
- PutWhere parsing prefers `carrier_bbox`; if absent, it uses `point_2ds` as the placement target.
- The program's help text mentions a second positional argument for the table region, but the current implementation reads only the first positional argument as the URL. The region remains fixed to `桌子`.
- See the [Python counterpart](../../python/delivery_demo/README_EN.md).
