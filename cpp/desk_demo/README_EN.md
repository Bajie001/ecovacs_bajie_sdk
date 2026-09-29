# Desk Organization (C++ Demo)

[中文](README.md) | **English** | [English documentation index](../../README_EN.md#english-documentation)

For SDK **v3.0.0**. See the [C++ SDK reference](../README_EN.md).

C++ source: `cpp/desk_demo/`. The [Python counterpart](../../python/desk_demo/README_EN.md) is in `python/desk_demo/`.

## Prerequisites

- Deploy the demo and SDK together, either on the PC or on the robot's board.
- Complete semantic mapping. Keep the battery above 30%, and ensure the robot is not charging.
- When running from a PC, connect it to the same Wi-Fi network as the robot and use a stable connection.
- Prepare small, graspable, inexpensive, non-fragile objects: dolls, an alarm clock, a thick marker, or a Rubik's cube. Background objects can be selected separately.
- With Qwen models, a region such as `房间0的桌子1` may be rewritten with spaces as `房间 0的桌子 1`, which prevents region matching. Rename the furniture through the visual platform to a name without digits, such as `书桌` (desk), if this occurs.
- To add other suitable objects, edit `grab_items.md` using the existing format, for example `["玩偶", "闹钟", "笔", "魔方"]` (doll, alarm clock, pen, Rubik's cube). Restart the robot after updating the list when the demo runs on the robot.

## Parameters

- `--ws-url`: use the robot IP shown at the bottom of its screen. For example, `http://192.168.1.107:17890` identifies robot IP `192.168.1.107`. Use `ws://192.168.1.107:9900/` from a PC and `ws://127.0.0.1:9900/` on the robot. Do not substitute the PC's own IP.
- `--area-name`: the target name in the semantic map; it must match exactly.
- `--user-input`: the organization instruction. The examples use `把玩偶放到日历前面` (put the doll in front of the calendar).

Chinese map names and instructions are retained in the commands so they match the original demo environment.

## Build

From the repository root:

```bash
cd cpp
make build              # x86, the default
make build ARCH=arm     # cross-compile for ARM
```

Executables are written to `cpp/out/x86/desk_demo` for the PC and `cpp/out/arm/desk_demo` for the robot.

## Run

From the repository root on a PC:

```bash
cd cpp/out/x86
export ECO_ROBOT_HOST=192.168.1.107
./desk_demo \
  --ws-url ws://192.168.1.107:9900/ \
  --area-name "房间0的桌子1" \
  --user-input "把玩偶放到日历前面"
```

On the robot, from the deployed repository root:

```bash
cd cpp/out/arm
export ECO_ROBOT_HOST=127.0.0.1
./desk_demo \
  --ws-url ws://127.0.0.1:9900/ \
  --area-name "房间0的桌子1" \
  --user-input "把玩偶放到日历前面"
```

## Workflow

1. Relocalize.
2. Enter the preparation pose.
3. Initial perception: navigate to the semantic target → raise the body → select a head angle → capture a head image → perceive desk objects.
4. Repeat the organization loop:
   - Plan `intent_steps` from the detected objects and user instruction; subsequent rounds also include the previous evaluation's `reason`.
   - Execute: estimate 6D poses, then for each object aim the arm, capture an arm image, match its bounding box, pick, and place.
   - Repeat the perception workflow.
   - Evaluate the result. Stop on success; otherwise use the new perception result in the next planning/execution/evaluation round, up to the configured maximum.
5. Enter the ending pose.
