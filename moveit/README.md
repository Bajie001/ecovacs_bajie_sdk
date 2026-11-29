# MoveIt 2 xyz control for the Bajie arm

This directory contains the complete MoveIt 2 xyz-control work for the Bajie robot:

- MoveIt 2 / MoveItPy planning package
- conservative self-collision SRDF
- real-robot trajectory executor
- robot state capture (including the lift joint from TF)
- frame/link documentation and a diagram
- Docker image definition
- real-robot validation records
- agent collaboration rules and hand-off notes

The code was validated on a real Bajie robot: MoveIt planned trajectories were
sent to `/arm_controller/follow_joint_trajectory` and executed successfully.

## Directory layout

```text
moveit/
├── README.md                       # this file
├── AGENTS.md                       # agent rules, findings, validation records
├── CHANGELOG.md                    # current changes
├── AGENTS.local.md.example         # template for local-only robot details
├── docs/
│   ├── frames.svg                  # base_footprint / base_link / target diagram
│   ├── REAL_ROBOT.md               # real-robot setup and execution procedure
│   └── VALIDATION.md               # detailed validation log
├── docker/
│   ├── Dockerfile.ros              # ROS 2 Humble + MoveIt 2 image
│   └── README.md
└── ros2_ws/
    ├── README.md
    └── src/
        ├── bajie_robot/            # URDF, meshes, launch files
        └── bajie_moveit/           # MoveIt config, CLI, executor, state helper
```

## Quick start

### 1. Build

Native ROS 2 Humble with MoveIt 2 installed, or the Docker image in `docker/`:

```bash
cd moveit/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
```

Check the executables:

```bash
ros2 pkg executables bajie_moveit
# move_xyz, execute_plan, robot_state, fake_arm_controller
```

### 2. Plan only (no robot motion)

`move_xyz` needs a start state. On the real robot, capture it with
`bajie_moveit/robot_state.py` (see `docs/REAL_ROBOT.md`), or pass a JSON file:

```bash
ros2 run bajie_moveit move_xyz 0.6 0.6 0.6 \
  --plan-only \
  --start-joint-state robot_state.json \
  --tip-offset 0.008537 \
  --position-tolerance 0.002
```

- `objects_link` is the vendor grasp point, **not** the physical fingertip.
- `--tip-offset 0.008537` makes the **physical fingertip centre** the target
  (current finger angle 0.191 rad; at closed fingers use ~0.0103 m).
- Default frame is `base_footprint`: `x` forward, `y` left, `z` up, `z=0` is the floor.
- Use `--free-orientation` only without `--tip-offset`; `--tip-offset` needs a fixed orientation.

### 3. Execute on the real robot

The validated workflow is **plan on the host, execute on the robot**:

1. Plan with `move_xyz --plan-only --output robot_plan.json`.
2. Copy the plan and `execute_plan.py` to the robot.
3. On the robot:
   ```bash
   source /opt/ros/humble/setup.bash
   export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
   python3 /tmp/execute_plan.py --hold --dry-run
   python3 /tmp/execute_plan.py --hold
   python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --dry-run
   python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json
   ```

The real controller uses **Cyclone DDS**. Fast DDS discovers the action server but
fails to deserialize its responses (`RTPS_READER_HISTORY` / goal response timeout).

See `docs/REAL_ROBOT.md` for the full procedure, safety checks, and the controller
goal-tolerance caveat.

## Validated results

| Target | Result |
|:---|:---|
| Hold (zero motion) | `SUCCEEDED`, `error_code=0` |
| MoveIt 22-point plan | `SUCCEEDED`; arm reached planned joints |
| −y 1 cm Cartesian move | `SUCCEEDED`; TCP y −0.062 → −0.072 m |
| Fingertip at `(0.6, 0.6, 0.6)` | `SUCCEEDED`; tip error ≈ 1.1 mm (149 points, 14.8 s) |
| Fingertip at `(0.5, 0.4, 0.3)` | `SUCCEEDED`; tip error ≈ 0.83 mm (214 points, 21.2 s) |
| Fingertip at `(0.7, 0.5, 0.2)` | **unreachable** from the current lift/base pose |

The controller has a **per-joint goal tolerance of ≈0.0087 rad**. Some small precise
trajectories are accepted but stall with `outside goal tolerance`; larger trajectories
can execute. Always plan-only first and inspect the joint deltas and duration.

## Important links

- Package-level usage: [`ros2_ws/src/bajie_moveit/README.md`](ros2_ws/src/bajie_moveit/README.md)
- Real-robot procedure: [`docs/REAL_ROBOT.md`](docs/REAL_ROBOT.md)
- Validation log: [`docs/VALIDATION.md`](docs/VALIDATION.md)
- Frame diagram: [`docs/frames.svg`](docs/frames.svg)
- Agent rules and hand-off: [`AGENTS.md`](AGENTS.md)
- Changes: [`CHANGELOG.md`](CHANGELOG.md)

## Safety

Real-robot motion requires explicit user confirmation, a clear workspace, and an
available emergency stop. Never change the controller's collision/goal-tolerance
parameters without explicit approval. The MoveIt planning scene does not model the
floor or external obstacles by default; check floor clearance and the environment
before executing a plan.
