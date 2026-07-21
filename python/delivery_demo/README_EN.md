[简体中文](README.md) | [English](README_EN.md)

# Toy Delivery Demo (Python)

This demo uses `BajieRobot.eco_*` APIs to pick up a toy from the floor, navigate to a table, and place the object on the tabletop.

## Capability Flow

1. Prepare the robot and update localization.
2. Search for the toy and select a reachable target pose.
3. Align the wrist camera, acquire an image, run open-vocabulary detection, and execute a precision grasp.
4. Semantically navigate to the table and adjust body height.
5. Acquire a head-camera image, infer a placement region with PutWhere, and execute view-conditioned placement.
6. Return to the ending posture.

The implementation separates data models, planning, execution, workflow orchestration, and error handling. Grasp and placement operations include bounded retries.

## Run

```bash
cd python
python3 -m delivery_demo.delivery_demo \
  --ws-url ws://10.10.10.11:9900/
```

Use the IP shown on the robot display for PC-side execution and `ws://127.0.0.1:9900/` onboard. Complete semantic mapping, undock the robot, maintain sufficient battery power, and verify that semantic labels match the demo configuration.
