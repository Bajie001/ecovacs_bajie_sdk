# ROS 2 workspace

```text
src/
├── bajie_robot/     # URDF/meshes/launch (official URDF package copy)
└── bajie_moveit/    # MoveIt 2 config + planner + executor + state helper
```

## Build

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
```

Check:

```bash
ros2 pkg executables bajie_moveit
# bajie_moveit execute_plan
# bajie_moveit fake_arm_controller
# bajie_moveit move_xyz
# bajie_moveit robot_state
```

## Packages

- `bajie_robot`: the official URDF/mesh package. It is copied into this repository
  so the workspace is self-contained. If the vendor updates the model, refresh this
  directory and the copy at `bajie_moveit/config/bajie_robot.urdf.xacro`.
- `bajie_moveit`: MoveIt 2 configuration, xyz planner, real-robot executor, state
  helper, fake controller, launch files, and docs.

See:

- package usage: [`src/bajie_moveit/README.md`](src/bajie_moveit/README.md)
- repository overview: [`../README.md`](../README.md)
- real robot: [`../docs/REAL_ROBOT.md`](../docs/REAL_ROBOT.md)
- agent rules: [`../AGENTS.md`](../AGENTS.md)
