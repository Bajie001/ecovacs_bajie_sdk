# Changelog — MoveIt 2 xyz control

## 2026-11-29 — initial MoveIt 2 implementation and real-robot validation

### Added

- `ros2_ws/src/bajie_moveit/` — MoveIt 2 / MoveItPy package:
  - `move_xyz.py`: xyz target CLI, `--plan-only`, `--output`, `--tip-offset`,
    `--lift-joint`, `--max-joint-delta`, `--free-orientation`, `--play`,
    `--execute`.
  - `execute_plan.py`: real-robot `FollowJointTrajectory` executor with
    `--hold`, `--dry-run`, start-state verification, and status/error reporting.
  - `robot_state.py`: emits a JSON state with the six arm joints and a
    TF-derived `lift_joint`.
  - `fake_arm_controller.py`: fake controller for RViz/simulation validation.
  - Conservative SRDF (only adjacent links and gripper fingers disabled),
    joint limits, KDL kinematics, OMPL configuration, controller configuration,
    demo/move_group launch files, RViz configuration.
- `ros2_ws/src/bajie_robot/` — copy of the official URDF package (meshes, URDF,
  launch, RViz, calibration data) so the workspace is self-contained.
- `docker/Dockerfile.ros` — ROS 2 Humble + MoveIt 2.5.x image with `moveit_py`,
  MoveIt planners, RViz, xacro, robot/joint state publisher, TF tools.
- `docs/frames.svg` — top/side view of `base_footprint`, `base_link`, the chassis
  centre offset, and the arm/target height.
- `docs/REAL_ROBOT.md` — real-robot setup, action names, Cyclone DDS requirement,
  plan/execute procedure, safety checklist.
- `docs/VALIDATION.md` — validation environment, commands, results, and analysis.
- `AGENTS.md` — agent collaboration rules, findings, and append-only validation
  records.
- `AGENTS.local.md.example` — template for local-only robot access details.
- `ros2_ws/README.md` — workspace build notes.
- `docker/README.md` — image build/run notes.

### Behaviour / findings

- MoveIt planning is self-collision-aware; the SRDF is more conservative than the
  vendor SRDF (14 vs 41 disabled collision pairs).
- The real controller requires **Cyclone DDS** for action communication. Fast DDS
  fails with `RTPS_READER_HISTORY` and goal response timeouts.
- The real `/joint_states` only contains `joint1`..`joint6`; the lift joint must be
  supplied separately (`--lift-joint` or `robot_state.py`). Validated lift ≈ 0.4397 m.
- The controller has a per-joint goal tolerance of ≈0.0087 rad. Some small precise
  trajectories stall with `outside goal tolerance`; larger trajectories can execute.
- `objects_link` is the vendor grasp point. `--tip-offset` converts a physical
  fingertip-centre target to the corresponding `objects_link` target.
- `base_footprint` origin is the drive-wheel axle centre projected to the floor,
  not the strict chassis geometric centre; the chassis centre is ≈ −1.85 cm in x.
  `base_link` is 7 cm above `base_footprint`.

### Validated on the real robot

- Zero-motion hold: `SUCCEEDED`.
- MoveIt 22-point plan: `SUCCEEDED`; arm moved to the planned joints.
- −y 1 cm Cartesian move: `SUCCEEDED`; TCP y −0.062 → −0.072 m.
- Fingertip `(0.6, 0.6, 0.6)`: `SUCCEEDED`; tip error ≈ 1.1 mm; 149 points,
  14.8 s.
- Fingertip `(0.5, 0.4, 0.3)`: `SUCCEEDED`; tip error ≈ 0.83 mm; 214 points,
  21.2 s; joint4 wrist flip ≈ 3.11 rad.
- Fingertip `(0.7, 0.5, 0.2)`: unreachable from the current base/lift pose
  (≈1.23 m from the arm base, beyond ≈1.0 m reach).

### Known limitations

- The MoveIt planning scene does not include the floor or external obstacles.
- The controller's goal-tolerance logic is not fully characterised; always plan-only
  first and inspect joint deltas.
- The host Docker image only has Fast DDS; the validated real-robot flow plans on
  the host and executes on the robot via SSH.
- The SDK `eco_setRobotPose` mission path is not validated; a no-op mission timed
  out and was cancelled. The ROS 2 `/arm_controller` path is the validated one.
