[简体中文](README.md) | [English](README_EN.md)

# Shoe Organization Demo (C++)

This demo detects, pairs, grasps, and aligns shoes within a designated semantic region.

## Prerequisites

- Complete semantic mapping and define a shoe-organization region, for example `玄关`.
- Keep battery level above 30%, undock the robot, and clear the manipulation area.
- Use the robot IP shown on its display. Use `127.0.0.1` only for onboard execution.

## Build and Run

```bash
cd cpp
make build

./out/x86/shoe_sorting_demo \
  ws://192.168.1.107:9900/ \
  --area-name "玄关" \
  --vis-out /tmp/shoe_vis
```

Use `make build ARCH=arm` and `ws://127.0.0.1:9900/` for onboard execution.

## Task Pipeline

1. Cancel active missions, enter the ready posture, and semantically navigate to the target area.
2. Acquire a head-camera image and run open-vocabulary shoe detection.
3. Pair shoes by class label first, then use pairwise visual matching for remaining instances.
4. Generate orientation-aware pick-and-place steps.
5. For each shoe, align the arm, acquire a wrist-camera image, associate the head and wrist views, execute the grasp, and place the shoe along the region's front edge.
6. Return to the ending posture and remove any temporary semantic region.
