[简体中文](README.md) | [English](README_EN.md)

# Desktop Organization Demo (Python)

This demo performs language-conditioned desktop organization through a closed perception-planning-action-evaluation loop.

## Prerequisites

- Deploy the code and SDK in the same environment.
- Complete semantic mapping, keep battery level above 30%, undock the robot, and ensure stable networking.
- Use lightweight, non-fragile objects and ensure the semantic area name exactly matches the map.

## Run

```bash
cd python
python3 -m desk_demo.desk_demo \
  --ws-url ws://192.168.1.107:9900/ \
  --area-name "书桌" \
  --user-input "把玩偶放到日历前面"
```

Use `ws://127.0.0.1:9900/` for onboard execution.

## Closed-Loop Workflow

1. Relocalize, enter the ready posture, semantically navigate, and acquire an overview image.
2. Use a vision-language model to parse the scene and generate manipulation steps from the user instruction.
3. Estimate 6D object poses, align the wrist camera, perform cross-view association, grasp each target, and place it at the intended spatial relation.
4. Re-perceive the desktop and evaluate task completion.
5. Feed evaluation feedback into the next planning cycle when necessary, then finish safely.
