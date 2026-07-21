[简体中文](README.md) | [English](README_EN.md)

# Desktop Organization Demo (C++)

This demo combines vision-language scene understanding with closed-loop mobile manipulation. Given a natural-language instruction, BAJIE perceives a desktop, plans a sequence of object rearrangements, executes pick-and-place actions, and evaluates the resulting scene.

## Prerequisites

- Deploy the code and SDK in the same environment, either on a development PC or onboard the robot.
- Complete semantic mapping, keep battery level above 30%, undock the robot, and ensure stable networking.
- Use lightweight, non-fragile objects such as small plush toys, an alarm clock, a thick marker, or a puzzle cube.
- Ensure the semantic area name exactly matches the map. Avoid model-generated whitespace differences in names containing digits.

## Build and Run

```bash
cd cpp
make build

export ECO_ROBOT_HOST=192.168.1.107
./out/x86/desk_demo \
  --ws-url ws://192.168.1.107:9900/ \
  --area-name "书桌" \
  --user-input "把玩偶放到日历前面"
```

For onboard execution, build with `make build ARCH=arm`, set the host to `127.0.0.1`, and use `ws://127.0.0.1:9900/`.

## Closed-Loop Workflow

1. Relocalize and enter the ready posture.
2. Semantically navigate to the desktop, adjust body height and viewpoint, then perform scene perception.
3. Generate manipulation steps from the perceived objects and user instruction.
4. For each object, estimate its 6D pose, align the wrist camera, associate detections across views, grasp it, and place it at the planned target.
5. Re-perceive and evaluate task completion. If needed, feed the evaluation back into the next planning cycle.
6. Return to the ending posture after success or the configured maximum number of iterations.
