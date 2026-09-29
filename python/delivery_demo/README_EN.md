# Toy Delivery (Python Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

This Python demo uses `BajieRobot.eco_*` from the Bajie SDK to pick up a toy from the floor, navigate to a table, and place it on the tabletop. See the [Python SDK reference](../README_EN.md) for SDK **v3.0.0**.

## Workflow

1. Search for a toy in place: `eco_findObject`.
2. Observe with the arm camera: `eco_lookto(CameraType.ARM)`.
3. Capture an arm-camera image: `eco_captureImages(CameraType.ARM)`.
4. Detect the object with OVD: `eco_detect_objects`.
5. Perform a precise grasp: `eco_pick`.
6. Navigate to the table: `eco_navigateToSemanticArea`.
7. Capture a head-camera image: `eco_captureImages(CameraType.HEAD)`.
8. Request a placement recommendation: `eco_put_where_summary`.
9. Place the object: `eco_place_with_view`.

## Retry policy

- If no toy is found, call `eco_finishRobotPose` and end the workflow normally.
- Allow up to three grasp attempts. Each attempt repeats arm observation, image capture, OVD detection, and precise grasping.
- Error 36897 or an object drop counts as a failed grasp attempt; continue with the next attempt.
- Navigate to the table only after grasping succeeds.
- Allow up to three placement attempts, repeating head-camera capture, PutWhere recommendation, and placement each time.
- If three consecutive grasp or placement attempts fail, raise `RobotMissionError` and end the workflow.

## Files

- `delivery_demo.py`: CLI entry point and argument parsing.
- `workflow.py`: connection, single-round orchestration, and cleanup.
- `planning.py`: search and pose selection.
- `execution.py`: observation, grasping, navigation, and placement.
- `models.py`: configuration data structures.
- `errors.py`: exception definitions.

## Run

From the repository root:

```bash
python3 python/delivery_demo/delivery_demo.py \
  --ws-url ws://10.10.10.12:9900/
```

Replace the example IP with the robot's address. Use `127.0.0.1` when running on the robot itself.

## Common arguments

- `--ws-url`: robot WebSocket URL; defaults to the SDK configuration when omitted.
- `--user-id`: task user identifier; default `delivery_demo_user`.
- `--table-area-name`: semantic navigation region; default `桌子` (table).
- `--place-direction`: semantic placement direction; default `上` (on top).
- `--pick-index`: target index in the OVD results; default `0` (first item).
- `--search-pose-index`: pose to select when search returns multiple poses; default `-1` (last).
- `--connect-timeout-sec`: connection timeout; default `15` seconds.

Keep Chinese protocol values unchanged, and match region names to the actual semantic map.

## Notes

- This guide follows the [Python toy-storage guide](../toy_storage/README_EN.md) so the demos can be compared easily.
- The module follows the `shoe_sorting` separation into `workflow`, `planning`, `execution`, `models`, and `errors`.
- The SDK derives the PutWhere base URL from the WebSocket host, defaulting to `http://<ws_host>:9527`. Override it with `PUT_WHERE_BASE_URL` if needed.
- Placement currently sends empty `carrier` / `carrier_direct` values and the summary `将玩具放到桌面上` (put the toy on the tabletop).
- Mission-related `RuntimeError` exceptions are wrapped consistently to avoid terminating the workflow with an unhandled traceback.
