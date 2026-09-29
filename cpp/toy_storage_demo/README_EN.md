# Toy Storage (C++ Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

This C++ demo links the `robot_sdk` shared library to find a storage basket, search for toys, grasp them, and place them inside the basket. For SDK **v3.0.0**; see the [C++ SDK reference](../README_EN.md).

## Directory structure

```text
toy_storage_demo/
├── CMakeLists.txt       # Standalone CMake configuration
├── toy_storage_demo.cpp    # CLI entry point and complete workflow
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
4. Search for the storage basket: `eco_Search`.
5. Repeat the storage cycle:
   - Search for a toy with `eco_Search`, using the basket pose as `filter_boxes`.
   - Observe the toy with `eco_LookTo(HAND)`.
   - Capture an arm image with `eco_ImageQuery(CameraType::ARM)`.
   - Detect the toy with `eco_DetectObjectsSimple`.
   - Grasp it with `eco_AccurateGrab`.
   - Observe the basket with `eco_LookTo(HEAD)`.
   - Capture a head image with `eco_ImageQuery(CameraType::HEAD)`.
   - Request a placement region with `PutWhereWithError`.
   - Place the toy inside with `eco_PlaceIn`.

## Retry policy

- After finding a toy in each round, allow up to three grasp attempts.
- Each attempt repeats arm observation, capture, OVD detection, and precise grasping.
- After grasping succeeds, allow up to three placement attempts.
- Each placement attempt repeats head observation, capture, PutWhere, and `eco_PlaceIn`.
- Three consecutive grasp or placement failures end the task with failure.
- If a toy was found earlier but a later search finds none, treat the storage task as complete and finish successfully.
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
out/x86/toy_storage_demo
out/arm/toy_storage_demo
```

### Build this module independently

From the repository root:

```bash
cd cpp/toy_storage_demo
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
./out/x86/toy_storage_demo
./out/x86/toy_storage_demo ws://10.10.10.12:9900/
```

After a standalone build, run from this module directory:

```bash
./build/bin/toy_storage_demo
./build/bin/toy_storage_demo ws://10.10.10.12:9900/
```

Show help from `cpp/`:

```bash
./out/x86/toy_storage_demo --help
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

## Notes

- This directory contains application example source and links the prebuilt `librobot_sdk.so` through `robot_sdk::robot_sdk_prebuilt`.
- The placement box is currently parsed from PutWhere's `carrier_bbox` field.
- If the first toy search fails, the program attempts the ending pose and exits with failure. If toys were found earlier, a later empty search ends successfully.
- See the [Python counterpart](../../python/toy_storage/README_EN.md).
