# AGENTS.md — collaboration rules, findings, and important records

> **Read this before changing code or moving the real robot.**
> This file is the shared hand-off for agents working on the Bajie MoveIt work.
> Keep it append-only for validation records; update it when new behaviour is proven.

Canonical location: `moveit/` in `ecovacs_bajie_sdk`.
Last updated: 2026-11-29 (real-robot validation day).

---

## 1. Golden rules

1. **No real-robot motion without explicit user confirmation.** Plan with
   `--plan-only` first, show the joint deltas/duration, and ask before executing.
2. **Clear workspace + emergency stop ready** before any execution. The MoveIt
   planning scene does not model the floor or external obstacles by default.
3. **Use Cyclone DDS for the real arm controller**:
   ```bash
   export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
   ```
   Fast DDS discovers `/move_action` / `/arm_controller/follow_joint_trajectory`
   but fails to receive/deserialize the action responses
   (`RTPS_READER_HISTORY`, goal response timeout).
4. **Do not commit secrets or private robot access details.** Use
   `<ROBOT_USER>@<ROBOT_IP>` in committed docs. Put the actual IP, user, SSH key
   path, and current robot state in `moveit/AGENTS.local.md` (gitignored).
5. **Do not change controller safety limits** (collision checks, goal tolerances,
   constraints, speed limits) without explicit user approval. Prefer reachable
   local targets / the robot's own `move_group` instead.
6. **Plan-only first, execute small.** For a new target:
   - capture the current state;
   - plan only;
   - inspect `joint_names`, point count, duration, per-joint deltas;
   - check start state against `/joint_states` (executor enforces 0.02 rad);
   - only then execute.
7. **Append validation records; do not delete them.** Add date, target, command,
   result, error, and important observations to §8.
8. **Keep docs in sync** after a behaviour change: `README.md`,
   `docs/REAL_ROBOT.md`, `docs/VALIDATION.md`, `CHANGELOG.md`, and this file.

---

## 2. Repository layout

```text
moveit/
├── ros2_ws/src/bajie_robot/     # URDF/meshes/launch (copy of official URDF package)
├── ros2_ws/src/bajie_moveit/    # MoveIt config + planner + executor + state helper
├── docker/Dockerfile.ros        # ROS 2 Humble + MoveIt 2.5.x image
├── docs/frames.svg              # base_footprint / base_link / target diagram
├── docs/REAL_ROBOT.md           # real-robot procedure
├── docs/VALIDATION.md           # detailed validation log
├── AGENTS.md                    # this file
├── CHANGELOG.md                 # current changes
└── AGENTS.local.md              # local-only robot details (gitignored)
```

The ROS 2 workspace is self-contained: `bajie_robot` is a real directory, not a
symlink. Build from `moveit/ros2_ws`.

### Key files

| File | Purpose |
|:---|:---|
| `bajie_moveit/move_xyz.py` | xyz planner CLI; `--plan-only`, `--output`, `--tip-offset`, `--lift-joint` |
| `bajie_moveit/execute_plan.py` | real-robot `FollowJointTrajectory` executor (`--hold`, `--dry-run`) |
| `bajie_moveit/robot_state.py` | state JSON: 6 arm joints + TF-derived `lift_joint` |
| `bajie_moveit/config/bajie_robot.srdf` | conservative self-collision matrix |
| `bajie_moveit/config/joint_limits.yaml` | conservative velocity/acceleration limits |
| `bajie_moveit/config/moveit_controllers.yaml` | `arm_controller` action configuration |

---

## 3. Build and quick checks

```bash
cd moveit/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
ros2 pkg executables bajie_moveit
```

Python syntax check:

```bash
python3 -m py_compile \
  moveit/ros2_ws/src/bajie_moveit/bajie_moveit/move_xyz.py \
  moveit/ros2_ws/src/bajie_moveit/bajie_moveit/execute_plan.py \
  moveit/ros2_ws/src/bajie_moveit/bajie_moveit/robot_state.py
```

Docker image:

```bash
cd moveit/docker
docker build -t bajie/ros-humble:latest -f Dockerfile.ros .
```

The host Docker image only contains Fast DDS. It was **not** able to discover the
real robot's action/topics across the network in this setup. The validated flow is
therefore: **plan on the host, execute on the robot via SSH**.

---

## 4. Real-robot protocol

Local details (not committed): `AGENTS.local.md`.

### 4.1 Access

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP>
```

- The real robot has no `scp`/SFTP in this setup; transfer files with:
  ```bash
  ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> 'cat > /tmp/file' < localfile
  ```
- ROS 2 Humble; `bajie_sdk` installed system-wide; `/opt/ros/humble` has no MoveIt
  core packages. A vendor `/move_group` may or may not be running.
- The reliable execution interface is:
  ```text
  /arm_controller/follow_joint_trajectory   [control_msgs/action/FollowJointTrajectory]
  ```

### 4.2 State capture

On the robot:

```bash
source /opt/ros/humble/setup.bash
python3 /tmp/robot_state.py --pretty > /tmp/robot_state.json
```

`robot_state.py` reads `joint1`..`joint6` from `/joint_states` and derives
`lift_joint` from TF (`base_link -> arm_base_link`, zero-lift z = 0.095 + 0.1 +
0.28767 = 0.48267 m). The validated pose had `lift_joint ≈ 0.4397 m`.

The real `/joint_states` message does **not** contain `lift_joint`. If you bypass
`robot_state.py`, pass `--lift-joint <value>` or put it in the state JSON. Without
it, the planner assumes lift=0 and the TCP height is wrong by the lift travel.

### 4.3 Plan on the host

```bash
ros2 run bajie_moveit move_xyz <x> <y> <z> \
  --plan-only \
  --start-joint-state robot_state.json \
  --frame base_footprint --tip-link objects_link \
  --position-tolerance 0.002 \
  --output robot_plan.json
```

- `--position-tolerance 0.002` is recommended for 5–10 mm moves; the default 1 cm
  box can let IK choose a goal up to 1 cm away.
- For the **physical fingertip centre**, add `--tip-offset <offset>`.
- `--free-orientation` cannot be combined with `--tip-offset`; first plan free,
  read the final orientation, then replan with `--quat` + `--tip-offset`.

### 4.4 Execute on the robot

```bash
source /opt/ros/humble/setup.bash
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

python3 /tmp/execute_plan.py --hold --dry-run
python3 /tmp/execute_plan.py --hold
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --dry-run
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --timeout 60
```

The executor checks the plan's first point against `/joint_states` (0.02 rad) and
refuses to run if they differ. A result timeout may mean the controller is waiting
for a collision check or a different goal tolerance; do not send more goals blindly.

### 4.5 Verify

Read `/joint_states` and TF:

```bash
ros2 run tf2_ros tf2_echo base_footprint objects_link
```

For a fingertip target, compute:

```text
tip = objects_link + tip_offset * (objects_link x-axis)
```

---

## 5. Frame and link semantics

- Default frame: `base_footprint`.
  - Origin x/y = **drive-wheel axle centre**, not the strict chassis geometric centre.
  - `z = 0` = floor; `z` is height above the floor.
  - `base_link` is at the same x/y, `z = +0.07 m` (wheel-axle height).
  - Chassis geometric centre is approximately `x ≈ -1.85 cm` (slightly behind), `y = 0`.
  - ROS axes: x forward, y left, z up.
- `objects_link` is the vendor **grasp point**, at `gripper_link` + z 0.12236 m with
  `rpy = (0, -1.57, 0)`. It is **not** the physical fingertip.
- Fingertip centre offset along `objects_link` x-axis (tool axis):
  ```text
  offset(q) = 0.037 + 0.0956365 * cos(q) - 0.12236
  ```
  where `q = arm_finger_joint1`.
  - closed `q=0`: ≈ 0.01028 m
  - validated `q=0.191`: ≈ 0.008537 m
- `--tip-offset` subtracts `offset * tool_axis` from the requested position, so the
  **fingertip centre** reaches the requested point while `objects_link` stays behind.
- `gripper_left_link` / `gripper_right_link` origins are at the finger roots, not
  the fingertips.

See `docs/frames.svg` for the diagram.

---

## 6. Known issues and findings

1. **Fast DDS vs Cyclone DDS (critical).**
   - Default Fast DDS: `RTPS_READER_HISTORY ... payload size ... cannot be resized`,
     goal response timeout, even though the action server is visible.
   - `export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` fixes action execution.
2. **Controller goal tolerance ≈ 0.0087 rad.**
   - The real `arm_controller` runs a closed-loop check.
   - A 5 mm +z precise plan was accepted but stalled with
     `outside goal tolerance` (0.0087 rad). A 1 cm −y plan with larger joint deltas
     executed successfully. The exact trigger is not fully understood.
   - Do not raise the controller tolerance casually; prefer a reachable local
     target or the robot's own `move_group`.
3. **`/move_group` may be absent.**
   - The robot's vendor `move_group` was visible during early probing but was not
     running later. Do not assume it is available; use `/arm_controller`.
4. **SDK `eco_setRobotPose` mission.**
   - A current-pose `robot_pose_ctrl` mission handshook but did not finish within
     20 s. It was cancelled with `eco_cancelAllMissions`; work state returned `idle`.
   - Do not leave a mission running. Query `eco_robotWorkState()` after cancelling.
5. **Large IK branches / wrist flips.**
   - Small Cartesian moves can choose a distant IK branch; always inspect joint
     deltas before execution.
   - A validated 149-point plan to `(0.6,0.6,0.6)` had a 2.14 rad joint4 change;
     a 214-point plan to `(0.5,0.4,0.3)` had a 3.11 rad joint4 change. Both executed.
   - `--max-joint-delta` adds joint constraints around the start; it can make the
     planner fail due to goal sampling. Default is 0 (disabled).
6. **Floor/environment not in the planning scene.**
   - The SRDF checks self-collision only. Add a floor/obstacle collision object if
     needed; otherwise inspect path height before executing a low target.
7. **`scp` unavailable on the real robot.** Use `ssh 'cat >'` for file transfer.
8. **`robot_state.py` TF timing.** It retries TF for ~2 s; if unavailable, pass
   `--lift-joint` or write the state JSON manually.

---

## 7. Current robot state snapshot

Last validated state after the `(0.5, 0.4, 0.3)` fingertip move:

```text
joint1  0.568
joint2 -0.543
joint3  0.899
joint4 -1.041
joint5 -0.214
joint6  0.184
lift_joint 0.4397
arm_finger_joint1 0.191

base_footprint -> objects_link:
  translation (0.500, 0.396, 0.308)
  quaternion  (-0.163, 0.573, 0.403, 0.695)

physical fingertip centre:
  ≈ (0.50016, 0.39919, 0.30008)
```

The state may be stale. **Always read `/joint_states` before planning/executing.**

---

## 8. Validation records (append-only)

| Date | Target / action | Result | Notes |
|:---|:---|:---|:---|
| 2026-11-29 | Zero-motion hold | `SUCCEEDED`, `error_code=0` | First action with Cyclone DDS |
| 2026-11-29 | MoveIt 22-point plan | `SUCCEEDED` | Initial joints `(0.003, 1.322, 2.015, -0.001, -2.312, 0.005)` → `(0.228, 1.275, 1.991, -0.048, -2.341, 0.163)` |
| 2026-11-29 | −y 1 cm Cartesian | `SUCCEEDED` | `objects_link` y −0.062 → −0.072 m; max joint delta 0.043 rad |
| 2026-11-29 | +z 5 mm precise | **stalled** | Accepted, no result; controller log `outside goal tolerance`, tolerance 0.0087 rad |
| 2026-11-29 | 8.5 mm tip-offset verification | `SUCCEEDED` | Tip target = old `objects_link`; new `objects_link` +8.4 mm x; tip error ≈0.3 mm |
| 2026-11-29 | Tip `(0.6, 0.6, 0.6)` | `SUCCEEDED` | 149 points, 14.8 s; tip error ≈1.1 mm; reachable orientation found by free-orientation plan |
| 2026-11-29 | Tip `(0.7, 0.5, 0.2)` | **unreachable** | Plan failed with fixed and free orientation; ≈1.23 m from arm base, beyond ≈1.0 m reach |
| 2026-11-29 | Tip `(0.5, 0.4, 0.3)` | `SUCCEEDED` | 214 points, 21.2 s; tip error ≈0.83 mm; joint4 −3.11 rad wrist flip |

### 8.1 Commands used for the validated tip moves

```bash
# capture state on the robot, then on the host:
ros2 run bajie_moveit move_xyz 0.5 0.4 0.3 \
  --quat <reachable_quat> --tip-offset 0.008537 \
  --plan-only --start-joint-state robot_state.json \
  --frame base_footprint --position-tolerance 0.002 \
  --output robot_plan.json
```

The reachable orientation for `(0.6,0.6,0.6)` was
`(-0.068986, 0.595911, 0.272723, 0.752166)`. For `(0.5,0.4,0.3)` the free-orientation
plan produced `(-0.168733, 0.583422, 0.384759, 0.695060)`; the tip-offset plan
succeeded with that orientation. These are records, not universal solutions.

---

## 9. Hand-off checklist

Before starting a new session:

1. Read this file and `docs/REAL_ROBOT.md`.
2. `git status` / `git log --oneline`; do not overwrite unrelated changes.
3. Check `AGENTS.local.md` for the robot host/user.
4. Read the current robot state (`robot_state.py`) and confirm the arm is idle.
5. Plan-only first; show joint deltas/duration; ask before real motion.
6. After a test, append a row to §8 and update `docs/VALIDATION.md`.
7. Commit with a clear message; do not commit build/install/log, `AGENTS.local.md`,
   `__pycache__`, or secrets.

Branch/commit conventions used here:

- Branch: `feature/moveit-xyz`
- Commit style: `feat(moveit): ...`, `fix(moveit): ...`, `docs(moveit): ...`
