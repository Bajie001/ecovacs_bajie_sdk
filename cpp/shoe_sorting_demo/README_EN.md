# Shoe Organization (C++ Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

For SDK **v3.0.0**. See the [C++ SDK reference](../README_EN.md).

Source: `cpp/shoe_sorting_demo/`. See also the [Python demo](../../python/shoe_sorting/README_EN.md).

## Prerequisites

1. Complete semantic mapping and keep the robot battery above 30%.
2. In the visual platform's semantic-map module, select shoe organization and draw the organization region. `area_name` must name one semantic region, not a furniture object; for example, `玄关` (entryway).

## Connection address

Deploy the demo and SDK together on the PC or robot board. The original example endpoint is `10.10.10.12:9900`; replace it with the actual robot IP shown at the bottom of its screen. An address such as `http://10.10.10.12:17890` identifies IP `10.10.10.12`. Use `127.0.0.1` when running inside the robot, not the PC's own IP.

Keep Chinese semantic-region names unchanged unless the corresponding names in the robot's map are changed too.

## Build

This demo requires OpenCV and has its own CMake project. The top-level `cpp/CMakeLists.txt` builds the delivery, desk, and toy-storage demos; configure this directory separately for shoe organization.

From the repository root, build x86:

```bash
cmake -S cpp/shoe_sorting_demo -B cpp/shoe_sorting_demo/build/x86 -DARCH=x86
cmake --build cpp/shoe_sorting_demo/build/x86
```

For ARM, install the aarch64 cross-compiler and target-architecture OpenCV as described in the [C++ SDK guide](../README_EN.md#43-arm-cross-compilation), then run:

```bash
cmake -S cpp/shoe_sorting_demo -B cpp/shoe_sorting_demo/build/arm -DARCH=arm
cmake --build cpp/shoe_sorting_demo/build/arm
```

Executables and bundled SDK libraries are written to the corresponding build directory's `bin/` subdirectory.

## Run

On a PC, from the repository root:

```bash
./cpp/shoe_sorting_demo/build/x86/bin/shoe_sorting_demo \
  ws://192.168.1.107:9900/ \
  --area-name "玄关" \
  --vis-out /tmp/shoe_vis
```

Deploy the complete ARM `bin/` directory to the robot (for example with the visual platform's File Browser). From that directory:

```bash
./shoe_sorting_demo \
  ws://127.0.0.1:9900/ \
  --area-name "玄关" \
  --vis-out /tmp/shoe_vis
```

## Workflow

1. Cancel tasks and enter the preparation pose.
2. Navigate semantically. If `carrier_box` and `front_edge` are available, create a temporary semantic region; otherwise use `area_name`.
3. Capture a head-camera image (`eco_captureImages(CameraType.HEAD)` in Python).
4. Detect shoes using OVD with `entry=OvdEndpoint.SHOE`.
5. Pair shoes: first group by name and pair within each group; send unmatched shoes to the pairwise matching service.
6. Generate pick-and-place steps with `eco_generate_shoe_plan_steps` in the Python workflow.
7. Execute each step:
   - Aim the arm using the shoe's bounding box or 3D coordinates.
   - Capture an arm-camera image.
   - Detect shoes in the arm image with VLM.
   - Match head and arm views to identify the precise grasp location.
   - Pick with `eco_pick` / `eco_AccurateGrab`.
   - Place with `eco_place_3D` / `eco_AccuratePlace`, using `front_edge` to calculate the placement heading.
8. Enter the ending pose and remove temporary semantic regions.
