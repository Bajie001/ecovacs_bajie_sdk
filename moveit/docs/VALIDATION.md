# Validation log — Bajie MoveIt 2 xyz control

Date: 2026-11-29
Robot: Bajie, Ubuntu 22.04 aarch64, ROS 2 Humble
MoveIt: 2.5.x (`bajie/ros-humble` image), Python 3.10
Real controller: `/arm_controller/follow_joint_trajectory`
DDS: `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`

## 1. Environment checks

- SSH to the robot works with the local key (details in `AGENTS.local.md`).
- `/joint_states` contains only `joint1`..`joint6`; the gripper publishes a
  separate `arm_finger_joint1` message on the same topic.
- `TF base_link -> arm_base_link` z ≈ 0.922 m; the lift joint was at ≈0.44 m.
- The vendor `/move_group` was visible during early probing but was not running
  later. `/move_action` had action server count 0 at that point.
- `/arm_controller/follow_joint_trajectory` action server was available.
- The robot's `moveit_msgs` (2.2.3) definitions matched the host's 2.5.10
  definitions; no message-definition mismatch was found.
- Fast DDS failed action communication; Cyclone DDS worked.

## 2. Results summary

| # | Test | Result | Key numbers |
|:--|:---|:---|:---|
| 1 | Zero-motion hold | `SUCCEEDED` | `status=4`, `error_code=0` |
| 2 | MoveIt 22-point plan | `SUCCEEDED` | joints `(0.003, 1.322, 2.015, -0.001, -2.312, 0.005)` → `(0.228, 1.275, 1.991, -0.048, -2.341, 0.163)` |
| 3 | −y 1 cm Cartesian | `SUCCEEDED` | `objects_link` y −0.062 → −0.072 m; max joint delta 0.043 rad |
| 4 | +z 5 mm precise | **stalled** | controller log `outside goal tolerance`, tolerance 0.0087 rad |
| 5 | 8.5 mm tip-offset | `SUCCEEDED` | `objects_link` +8.4 mm x; tip stayed at old `objects_link`; error ≈0.3 mm |
| 6 | Tip `(0.6, 0.6, 0.6)` | `SUCCEEDED` | 149 points, 14.8 s; tip error ≈1.1 mm |
| 7 | Tip `(0.7, 0.5, 0.2)` | **unreachable** | plan failed with fixed and free orientation; ≈1.23 m from arm base |
| 8 | Tip `(0.5, 0.4, 0.3)` | `SUCCEEDED` | 214 points, 21.2 s; tip error ≈0.83 mm; joint4 −3.11 rad |

## 3. Detailed notes

### 3.1 DDS

With Fast DDS:

```text
[RTPS_READER_HISTORY Error] Change payload size of '32' bytes is larger than
the history payload size of '19' bytes and cannot be resized.
...
RuntimeError: goal response timed out
```

The action server was visible, but the goal response was not delivered. Setting
`RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` fixed both the hold and motion goals.

### 3.2 Controller goal tolerance

The controller log for the stalled +z 5 mm plan:

```text
arm_controller: joint: 1(-0.0162857,0.0087); ... outside goal tolerance.
arm_controller: cur_state:0.228000,1.275000,1.991000,-0.048000,-2.341000,0.163000
arm_controller: desired_state:0.211714,1.249326,1.978727,-0.039557,-2.373937,0.114021
arm_controller: outside cartesian tolerance:0.005155(0.010000)
```

The final Cartesian distance was within 10 mm, but individual joint errors exceeded
the 0.0087 rad tolerance. The arm did not move. The exact controller state machine
was not determined; do not assume that a goal within Cartesian tolerance will run.

### 3.3 `objects_link` vs physical fingertip

The vendor URDF defines:

```xml
<joint name="object_joint" type="fixed">
  <origin xyz="0 0 0.12236" rpy="0 -1.57 0"/>
  <parent link="gripper_link"/>
  <child link="objects_link"/>
</joint>
```

The finger links extend along the tool axis. The fingertip centre offset from
`objects_link` is:

```text
offset(q) = 0.037 + 0.0956365 * cos(q) - 0.12236
```

At `q = arm_finger_joint1 = 0.191 rad`, `offset ≈ 0.008537 m`.
At `q = 0`, `offset ≈ 0.01028 m`.

The 8.5 mm live test moved `objects_link` from `(0.2796, -0.0724, 0.9416)` to
`(0.288, -0.072, 0.942)`, while the computed fingertip centre remained at
`(0.2795, -0.0724, 0.9419)` — the requested tip target — within ≈0.3 mm.

### 3.4 Frame origin

`base_footprint -> base_link` is `(0, 0, 0.07)`, rpy 0.
The wheel joints are at `x=0, y=±0.1575, z=0` relative to `base_link`; the chassis
geometric centre is at `x≈−0.0185 m` (front caster x=+0.125, rear caster x=−0.162).
Thus:

- `base_footprint` = drive-wheel axle centre projected to the floor (`z=0`).
- `base_link` = wheel-axle height (`z=+0.07 m`).
- The strict chassis centre is ~1.85 cm behind the origin, y=0.
- `z` in `base_footprint` is height above the floor.

### 3.5 Reachability

The arm base (`base_footprint -> arm_base_link`) is approximately
`(-0.058, -0.063, 0.992)` with the lift at 0.44 m.
The target `(0.7, 0.5, 0.2)` is ≈1.23 m from the arm base; both fixed and free
orientation planning failed. Reachable alternatives with free orientation:

- `(0.7, 0.5, 0.5)`: 196 points, 19.45 s
- `(0.7, 0.5, 0.6)`: 187 points, 18.57 s
- `(0.5, 0.4, 0.3)`: 172 points, 17.02 s
- `(0.5, 0.3, 0.3)`: 306 points, 30.41 s

The exact reachable workspace was not mapped; these are empirical examples.

### 3.6 Large wrist rotation

The successful `(0.5, 0.4, 0.3)` tip plan required joint4 to change by ≈−3.11 rad
(nearly 180°). The arm executed it successfully. Inspect wrist cables/gripper after
such motions. Prefer a nearby IK branch when possible; the planner may choose a
distant branch for a small Cartesian target.

## 4. Current state after validation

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

fingertip centre:
  ≈ (0.50016, 0.39919, 0.30008)
```

Always re-read `/joint_states` before a new plan. This snapshot is for hand-off
context only.
