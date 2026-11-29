# Real-robot execution guide

This is the validated procedure for the Bajie arm. Local robot addresses and SSH
details are **not** stored in git; put them in `moveit/AGENTS.local.md`
(gitignored) and replace the placeholders below.

## 1. Environment assumptions

- Real robot: Ubuntu 22.04 aarch64, ROS 2 Humble.
- `bajie_sdk` installed on the robot; `/opt/ros/humble` has no MoveIt core packages.
- `/arm_controller/follow_joint_trajectory` is available:
  ```text
  [control_msgs/action/FollowJointTrajectory]
  ```
- The robot's `/joint_states` contains only `joint1`..`joint6`; no lift, head, or
  finger joints in the same message.
- A vendor `/move_group` may or may not be running. Do not depend on it.
- The robot's arm controller uses **Cyclone DDS** for action communication.

## 2. Access and file transfer

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP>
```

`scp`/SFTP was unavailable in this setup. Transfer files with:

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> 'cat > /tmp/file' < localfile
```

## 3. Capture the current state

Copy `bajie_moveit/robot_state.py` to the robot and run:

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> \
  'cat > /tmp/robot_state.py' \
  < moveit/ros2_ws/src/bajie_moveit/bajie_moveit/robot_state.py

ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> \
  'source /opt/ros/humble/setup.bash; python3 /tmp/robot_state.py --pretty' \
  > robot_state.json
```

The output looks like:

```json
{
  "joint1": 0.568,
  "joint2": -0.543,
  "joint3": 0.899,
  "joint4": -1.041,
  "joint5": -0.214,
  "joint6": 0.184,
  "lift_joint": 0.4397,
  "arm_finger_joint1": 0.191
}
```

If TF is unavailable, pass `--lift-joint <value>` or add `lift_joint` manually.
**Without the lift value, the planned TCP height is wrong by the lift travel.**

## 4. Plan on the host (no motion)

```bash
cd moveit/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash

ros2 run bajie_moveit move_xyz 0.5 0.4 0.3 \
  --plan-only \
  --start-joint-state robot_state.json \
  --frame base_footprint \
  --tip-link objects_link \
  --tip-offset 0.008537 \
  --position-tolerance 0.002 \
  --output robot_plan.json
```

Notes:

- `(x, y, z)` is in `base_footprint`: x forward, y left, z above the floor.
- `objects_link` is the vendor grasp point. `--tip-offset 0.008537` makes the
  **physical fingertip centre** the target at finger angle 0.191 rad.
- `--position-tolerance 0.002` is recommended for 5–10 mm moves.
- If the plan fails with the current orientation, try `--free-orientation` to see
  whether the position is reachable. `--tip-offset` cannot be combined with
  `--free-orientation`; first get a reachable orientation, then replan with
  `--quat <x> <y> <z> <w> --tip-offset ...`.
- Inspect the output:
  ```bash
  python3 - <<'PY'
  import json
  d = json.load(open("robot_plan.json"))["planned_trajectory"]
  a = d["points"][0]["positions"]
  b = d["points"][-1]["positions"]
  print("points", len(d["points"]),
        "duration", d["points"][-1]["time_from_start"])
  print("deltas", [round(y - x, 3) for x, y in zip(a, b)])
  PY
  ```
- If the joint deltas are large (e.g. > 2 rad), treat the motion as a large
  reconfiguration and confirm with the user.

## 5. Execute on the robot

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> \
  'cat > /tmp/execute_plan.py' \
  < moveit/ros2_ws/src/bajie_moveit/bajie_moveit/execute_plan.py

ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> \
  'cat > /tmp/robot_plan.json' < robot_plan.json

ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP>
```

On the robot:

```bash
source /opt/ros/humble/setup.bash
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

# 1) zero-motion hold
python3 /tmp/execute_plan.py --hold --dry-run
python3 /tmp/execute_plan.py --hold

# 2) planned motion
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --dry-run
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --timeout 60
```

The executor:

- checks that `joint1`..`joint6` are present;
- checks the plan's first point against `/joint_states` (default 0.02 rad);
- prints `status` and `error_code`; success is `status=4`, `error_code=0`.

## 6. Verify

```bash
source /opt/ros/humble/setup.bash
ros2 topic echo /joint_states --once     # may be the gripper publisher; use robot_state.py
ros2 run tf2_ros tf2_echo base_footprint objects_link
```

For a fingertip target:

```text
tip = objects_link + tip_offset * (objects_link x-axis)
```

For `(0.5, 0.4, 0.3)` the validated result was:

```text
objects_link: (0.500, 0.396, 0.308)
tip:          (0.50016, 0.39919, 0.30008)
error:        ≈ 0.83 mm
```

## 7. DDS and controller caveats

### Cyclone DDS is required

With the default Fast DDS, the action server is visible but the goal response is
not received:

```text
[RTPS_READER_HISTORY Error] Change payload size ... cannot be resized
```

Use:

```bash
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
```

### Controller goal tolerance

The real controller runs a closed-loop goal-tolerance check (≈0.0087 rad per
joint). Observed behaviour:

- A 5 mm +z precise trajectory was accepted but stalled with
  `outside goal tolerance`.
- A 1 cm −y trajectory with larger joint deltas executed successfully.
- Large trajectories (149/214 points, 14.8/21.2 s) executed successfully.

Do not change the controller's tolerance parameters without explicit approval.
Prefer a reachable local target, or use the robot's own `move_group` if available.

### SDK pose mission

A no-op `eco_setRobotPose` (`robot_pose_ctrl`) mission handshook but did not finish
within 20 s. It was cancelled:

```python
robot.eco_cancelAllMissions(timeout_sec=8)
robot.eco_robotWorkState()   # must be idle
```

Do not leave a mission running. The validated path uses the ROS 2 arm controller,
not the SDK mission.

## 8. Safety checklist

Before executing:

- [ ] User explicitly confirmed the motion and target.
- [ ] Workspace clear; no people, cables, or objects in the sweep volume.
- [ ] Emergency stop ready.
- [ ] Plan-only succeeded; joint deltas/duration reviewed.
- [ ] Start state matches `/joint_states` (executor checks).
- [ ] For low targets, check the path's minimum TCP height (floor clearance).
- [ ] For large wrist rotations, visually inspect the cable/gripper.

After executing:

- [ ] Read `/joint_states` and TF; verify the final pose.
- [ ] Confirm no mission/trajectory is still running.
- [ ] Append a record to `AGENTS.md` §8 and `docs/VALIDATION.md`.
