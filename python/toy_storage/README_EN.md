# Toy Storage (Python Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

This Python counterpart of `cpp/toy_storage_demo/toy_storage_demo.cpp` uses `BajieRobot.eco_*` to search for a basket and toys, pick up toys, and place them in the basket. See the [Python SDK reference](../README_EN.md) for SDK **v3.0.0**.

## Workflow

1. Find the storage basket: `eco_findObject`.
2. Find toys while excluding the basket interior: `eco_findObject(filter_boxes=...)`.
3. Observe with the arm camera: `eco_lookto(CameraType.ARM)`.
4. Capture an arm-camera image: `eco_captureImages(CameraType.ARM)`.
5. Detect toy bounding boxes: `eco_detect_objects`.
6. Perform a precise grasp: `eco_pick`.
7. Observe the basket with the head camera: `eco_lookto(CameraType.HEAD)`.
8. Capture a head-camera image: `eco_captureImages(CameraType.HEAD)`.
9. Request a PutWhere summary: `eco_put_where_summary`.
10. Place the toy inside: `eco_place_in`.

## Retry policy

- Search for the basket before searching for toys in each round. Supply the basket pose as `filter_boxes` to avoid picking toys already inside it.
- Allow up to three grasp attempts. Each repeats arm observation, image capture, OVD detection, and precise grasping.
- Allow up to three placement attempts. Each repeats head observation, image capture, PutWhere summary, and placement.
- Error 36897 or an object drop counts as a failed grasp attempt; proceed to the next attempt.
- Three consecutive grasp or placement failures raise `RobotMissionError` and end the workflow.
- If no toy is found, call `eco_finishRobotPose` and finish normally.

## Files

- `toy_storage_demo.py`: CLI entry point and argument parsing.
- `workflow.py`: connection, rounds, and cleanup.
- `planning.py`: search and pose selection.
- `execution.py`: observation, grasping, and placement.
- `models.py`: configuration data structures.
- `errors.py`: exception definitions.

## Run

From the repository root:

```bash
python3 python/toy_storage/toy_storage_demo.py \
  --ws-url ws://10.10.10.12:9900/ \
  --max-rounds 1
```

Replace the example IP with the robot's address; use `127.0.0.1` when running on the robot itself.

## Common arguments

- `--ws-url`: robot WebSocket URL; defaults to the SDK configuration when omitted.
- `--area-name`: optional semantic region; omit it to search globally.
- `--user-id`: PutWhere user identifier; default `toy_demo_user`.
- `--direction`: semantic placement direction; default `里` (inside).
- `--carrier`: PutWhere `carrier`; empty by default to match the C++ demo.
- `--carrier-direct`: PutWhere `carrier_direct`; empty by default.
- `--pick-index`: OVD target index; default `0` (first item).
- `--search-pose-index`: search pose index; default `-1` (last pose), matching the final pose selected in C++.
- `--max-rounds`: maximum number of rounds; `0` repeats until Ctrl+C.
- `--connect-timeout-sec`: connection timeout; default `15` seconds.

## Notes

- Compare with the [C++ SDK guide](../../cpp/README_EN.md) and [C++ toy-storage demo](../../cpp/toy_storage_demo/README_EN.md).
- This demo focuses on completing the workflow. If your OVD or PutWhere deployment uses different policies, adjust labels, `summary`, `carrier`, and `carrier_direct` accordingly.
- Mission-related `RuntimeError` exceptions are wrapped consistently to avoid an unhandled traceback.
