#!/usr/bin/env python3
"""Move the Bajie arm TCP (objects_link) to an xyz target with MoveIt 2.

The target is expressed in a robot frame, ``base_footprint`` by default.
MoveIt checks self-collision on the start state, the goal and every state along
the planned path. The SRDF only disables adjacent links and the two gripper
fingers; arm-vs-body pairs are checked.

Usage examples::

    # Plan only (no robot motion)
    ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --plan-only

    # Plan and publish the trajectory to /joint_states for RViz / Isaac Sim
    ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --play

    # Plan and execute through the configured FollowJointTrajectory controller
    ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --execute

    # Keep the current TCP orientation (default), or request one explicitly
    ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --rpy 3.14159 0.0 0.0
    ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --free-orientation

``base_footprint`` is the URDF root (ground projection). ``base_link`` is the
chassis frame, 7 cm above ``base_footprint`` in the official URDF.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import rclpy
from geometry_msgs.msg import Point, Pose, Quaternion, Vector3
from moveit.core.collision_detection import CollisionRequest, CollisionResult
from moveit.core.robot_state import RobotState
from moveit.planning import MoveItPy, PlanRequestParameters
from moveit_configs_utils import MoveItConfigsBuilder
from moveit_msgs.msg import (
    Constraints,
    JointConstraint,
    MoveItErrorCodes,
    OrientationConstraint,
    PositionConstraint,
)
from sensor_msgs.msg import JointState
from shape_msgs.msg import SolidPrimitive

PACKAGE_NAME = "bajie_moveit"

#: Joints in the official URDF.
ARM_JOINTS = ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"]
ALL_JOINTS = [
    "lift_joint",
    "pitch_joint",
    *ARM_JOINTS,
    "arm_finger_joint1",
    "arm_finger_joint2",
]

#: Common MoveIt error codes for friendlier CLI output.
#: Keep MoveIt/rclpy objects alive until os._exit(). Destroying them while the
#: rclpy node still exists can segfault in MoveItPy Humble.
_KEEP_ALIVE: List[Any] = []

ERROR_NAMES = {
    MoveItErrorCodes.SUCCESS: "SUCCESS",
    MoveItErrorCodes.FAILURE: "FAILURE",
    MoveItErrorCodes.PLANNING_FAILED: "PLANNING_FAILED",
    MoveItErrorCodes.INVALID_MOTION_PLAN: "INVALID_MOTION_PLAN",
    MoveItErrorCodes.CONTROL_FAILED: "CONTROL_FAILED",
    MoveItErrorCodes.TIMED_OUT: "TIMED_OUT",
    MoveItErrorCodes.START_STATE_IN_COLLISION: "START_STATE_IN_COLLISION",
    MoveItErrorCodes.GOAL_IN_COLLISION: "GOAL_IN_COLLISION",
    MoveItErrorCodes.GOAL_CONSTRAINTS_VIOLATED: "GOAL_CONSTRAINTS_VIOLATED",
    MoveItErrorCodes.INVALID_ROBOT_STATE: "INVALID_ROBOT_STATE",
    MoveItErrorCodes.INVALID_LINK_NAME: "INVALID_LINK_NAME",
    MoveItErrorCodes.INVALID_GROUP_NAME: "INVALID_GROUP_NAME",
    MoveItErrorCodes.INVALID_GOAL_CONSTRAINTS: "INVALID_GOAL_CONSTRAINTS",
    MoveItErrorCodes.FRAME_TRANSFORM_FAILURE: "FRAME_TRANSFORM_FAILURE",
    MoveItErrorCodes.NO_IK_SOLUTION: "NO_IK_SOLUTION",
}


def rpy_to_matrix(roll: float, pitch: float, yaw: float) -> np.ndarray:
    """URDF fixed-axis RPY -> 3x3 rotation matrix."""
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    rx = np.array([[1.0, 0.0, 0.0], [0.0, cr, -sr], [0.0, sr, cr]])
    ry = np.array([[cp, 0.0, sp], [0.0, 1.0, 0.0], [-sp, 0.0, cp]])
    rz = np.array([[cy, -sy, 0.0], [sy, cy, 0.0], [0.0, 0.0, 1.0]])
    return rz @ ry @ rx


def matrix_to_quat_xyzw(rot: np.ndarray) -> np.ndarray:
    """3x3 rotation matrix -> unit quaternion [x, y, z, w]."""
    trace = float(np.trace(rot))
    if trace > 0.0:
        s = math.sqrt(trace + 1.0) * 2.0
        w = 0.25 * s
        x = (rot[2, 1] - rot[1, 2]) / s
        y = (rot[0, 2] - rot[2, 0]) / s
        z = (rot[1, 0] - rot[0, 1]) / s
    elif rot[0, 0] > rot[1, 1] and rot[0, 0] > rot[2, 2]:
        s = math.sqrt(1.0 + rot[0, 0] - rot[1, 1] - rot[2, 2]) * 2.0
        w = (rot[2, 1] - rot[1, 2]) / s
        x = 0.25 * s
        y = (rot[0, 1] + rot[1, 0]) / s
        z = (rot[0, 2] + rot[2, 0]) / s
    elif rot[1, 1] > rot[2, 2]:
        s = math.sqrt(1.0 + rot[1, 1] - rot[0, 0] - rot[2, 2]) * 2.0
        w = (rot[0, 2] - rot[2, 0]) / s
        x = (rot[0, 1] + rot[1, 0]) / s
        y = 0.25 * s
        z = (rot[1, 2] + rot[2, 1]) / s
    else:
        s = math.sqrt(1.0 + rot[2, 2] - rot[0, 0] - rot[1, 1]) * 2.0
        w = (rot[1, 0] - rot[0, 1]) / s
        x = (rot[0, 2] + rot[2, 0]) / s
        y = (rot[1, 2] + rot[2, 1]) / s
        z = 0.25 * s
    quat = np.array([x, y, z, w], dtype=float)
    quat /= np.linalg.norm(quat)
    if quat[3] < 0.0:
        quat = -quat
    return quat


def normalize_quat(quat: Sequence[float]) -> Quaternion:
    """Normalize [x, y, z, w] and return a ROS quaternion."""
    arr = np.asarray(quat, dtype=float)
    norm = float(np.linalg.norm(arr))
    if norm < 1e-12:
        raise ValueError("quaternion norm is zero")
    x, y, z, w = arr / norm
    return Quaternion(x=float(x), y=float(y), z=float(z), w=float(w))


def quat_to_matrix(quat: Quaternion) -> np.ndarray:
    """Convert a ROS quaternion to a 3x3 rotation matrix."""
    x, y, z, w = float(quat.x), float(quat.y), float(quat.z), float(quat.w)
    norm = math.sqrt(x * x + y * y + z * z + w * w)
    if norm < 1e-12:
        return np.eye(3)
    x, y, z, w = x / norm, y / norm, z / norm, w / norm
    return np.array(
        [
            [1.0 - 2.0 * (y * y + z * z), 2.0 * (x * y - z * w), 2.0 * (x * z + y * w)],
            [2.0 * (x * y + z * w), 1.0 - 2.0 * (x * x + z * z), 2.0 * (y * z - x * w)],
            [2.0 * (x * z - y * w), 2.0 * (y * z + x * w), 1.0 - 2.0 * (x * x + y * y)],
        ],
        dtype=float,
    )


def build_moveit_config(
    srdf_path: Optional[str],
    controller_name: str = "arm_controller",
    action_ns: str = "follow_joint_trajectory",
) -> Dict[str, Any]:
    """Load the MoveIt parameters in a form MoveItPy accepts.

    MoveItPy (Humble 2.5.x) reads ``planning_pipelines.pipeline_names`` from the
    node parameters, while MoveItConfigsBuilder writes ``planning_pipelines`` as
    a flat list. Convert it explicitly.
    """
    builder = (
        MoveItConfigsBuilder("bajie_robot", package_name=PACKAGE_NAME)
        .robot_description(file_path="config/bajie_robot.urdf.xacro")
        .robot_description_semantic(
            file_path=srdf_path or "config/bajie_robot.srdf"
        )
    )
    config = (
        builder.planning_pipelines(pipelines=["ompl"], load_all=False)
        .to_moveit_configs()
    )
    config_dict = config.to_dict()
    config_dict["planning_pipelines"] = {"pipeline_names": ["ompl"]}
    # Allow the action server name to be changed without editing the YAML.
    config_dict["moveit_simple_controller_manager"] = {
        "controller_names": [controller_name],
        controller_name: {
            "action_ns": action_ns,
            "type": "FollowJointTrajectory",
            "default": True,
            "joints": list(ARM_JOINTS),
        },
    }
    return config_dict


def tcp_pose_in_frame(state: RobotState, frame_id: str, tip_link: str) -> Pose:
    """Return the tip_link pose expressed in frame_id."""
    model_to_frame = state.get_frame_transform(frame_id)
    model_to_tip = state.get_global_link_transform(tip_link)
    frame_to_tip = np.linalg.inv(model_to_frame) @ model_to_tip

    pose = Pose()
    pose.position.x = float(frame_to_tip[0, 3])
    pose.position.y = float(frame_to_tip[1, 3])
    pose.position.z = float(frame_to_tip[2, 3])
    pose.orientation = normalize_quat(matrix_to_quat_xyzw(frame_to_tip[:3, :3]))
    return pose


class JointStateListener:
    """Cache the latest /joint_states message."""

    def __init__(self, node: Any, topic: str) -> None:
        self._node = node
        self.latest: Optional[JointState] = None
        self._sub = node.create_subscription(JointState, topic, self._callback, 10)

    def _callback(self, msg: JointState) -> None:
        self.latest = msg

    def wait(self, timeout_sec: float) -> Optional[JointState]:
        deadline = time.monotonic() + timeout_sec
        while time.monotonic() < deadline:
            rclpy.spin_once(self._node, timeout_sec=0.05)
            if self.latest is not None:
                return self.latest
        return None


def load_joint_state_file(path: str) -> Dict[str, float]:
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, dict) and "joint_positions" in data:
        data = data["joint_positions"]
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a JSON object of joint -> position")
    return {str(k): float(v) for k, v in data.items()}


def make_robot_state(
    robot_model: Any,
    positions: Dict[str, float],
) -> Tuple[RobotState, Dict[str, float]]:
    """Build a RobotState with every URDF joint initialized."""
    full = {name: 0.0 for name in ALL_JOINTS}
    for name, value in positions.items():
        if name in full:
            full[name] = float(value)

    state = RobotState(robot_model)
    state.joint_positions = full
    state.update()
    return state, full


def check_start_state(moveit: MoveItPy, positions: Dict[str, float]) -> bool:
    """Check the start state for self-collision. Returns True if it is clear."""
    with moveit.get_planning_scene_monitor().read_write() as scene:
        scene.current_state.joint_positions = positions
        scene.current_state.update()
        request = CollisionRequest()
        result = CollisionResult()
        scene.check_self_collision(request, result)
        if result.contact_count:
            print(f"[move_xyz] start state self-collision detected ({result.contact_count} contacts):")
            for pair, contacts in result.contacts.items():
                print(f"  {pair}: {len(contacts)} contact(s)")
            return False
    return True


def build_goal_constraints(
    frame_id: str,
    tip_link: str,
    target_position: Vector3,
    target_orientation: Optional[Quaternion],
    position_tolerance: float,
    orientation_tolerance: float,
    max_joint_delta: float = 0.0,
    start_positions: Optional[Dict[str, float]] = None,
) -> Constraints:
    """Build MoveIt position (+ optional orientation) goal constraints.

    ``max_joint_delta`` additionally limits every arm joint to stay within this
    distance of its start value.  This can keep a small Cartesian move local,
    but it changes goal sampling and may make planning fail; 0 disables it.
    """
    constraints = Constraints()

    position_constraint = PositionConstraint()
    position_constraint.header.frame_id = frame_id
    position_constraint.link_name = tip_link
    position_constraint.target_point_offset = Vector3(x=0.0, y=0.0, z=0.0)

    box = SolidPrimitive()
    box.type = SolidPrimitive.BOX
    box.dimensions = [float(position_tolerance), float(position_tolerance), float(position_tolerance)]
    position_constraint.constraint_region.primitives.append(box)

    region_pose = Pose()
    region_pose.position = Point(
        x=float(target_position.x),
        y=float(target_position.y),
        z=float(target_position.z),
    )
    region_pose.orientation.w = 1.0
    position_constraint.constraint_region.primitive_poses.append(region_pose)
    position_constraint.weight = 1.0
    constraints.position_constraints.append(position_constraint)

    if target_orientation is not None:
        orientation_constraint = OrientationConstraint()
        orientation_constraint.header.frame_id = frame_id
        orientation_constraint.link_name = tip_link
        orientation_constraint.orientation = target_orientation
        orientation_constraint.absolute_x_axis_tolerance = float(orientation_tolerance)
        orientation_constraint.absolute_y_axis_tolerance = float(orientation_tolerance)
        orientation_constraint.absolute_z_axis_tolerance = float(orientation_tolerance)
        orientation_constraint.weight = 1.0
        constraints.orientation_constraints.append(orientation_constraint)

    if max_joint_delta > 0.0 and start_positions:
        for joint_name in ARM_JOINTS:
            if joint_name not in start_positions:
                continue
            joint_constraint = JointConstraint()
            joint_constraint.joint_name = joint_name
            joint_constraint.position = float(start_positions[joint_name])
            joint_constraint.tolerance_above = float(max_joint_delta)
            joint_constraint.tolerance_below = float(max_joint_delta)
            joint_constraint.weight = 1.0
            constraints.joint_constraints.append(joint_constraint)

    return constraints


def trajectory_to_dict(trajectory_msg: Any) -> Dict[str, Any]:
    joint_trajectory = trajectory_msg.joint_trajectory
    points = []
    for point in joint_trajectory.points:
        points.append(
            {
                "positions": [float(v) for v in point.positions],
                "velocities": [float(v) for v in point.velocities],
                "accelerations": [float(v) for v in point.accelerations],
                "time_from_start": float(point.time_from_start.sec)
                + float(point.time_from_start.nanosec) * 1e-9,
            }
        )
    return {
        "joint_names": list(joint_trajectory.joint_names),
        "points": points,
    }


def play_trajectory(
    node: Any,
    trajectory_msg: Any,
    start_positions: Dict[str, float],
    rate_hz: float = 50.0,
    speed_scale: float = 1.0,
) -> None:
    """Publish the planned trajectory to /joint_states for RViz / simulation."""
    joint_trajectory = trajectory_msg.joint_trajectory
    names = list(joint_trajectory.joint_names)
    points = list(joint_trajectory.points)
    if not points:
        return

    times = [
        float(point.time_from_start.sec) + float(point.time_from_start.nanosec) * 1e-9
        for point in points
    ]
    duration = times[-1]
    publisher = node.create_publisher(JointState, "/joint_states", 10)

    def publish_at(t: float) -> None:
        # Find the segment containing t.
        index = 0
        while index + 1 < len(times) and t > times[index + 1]:
            index += 1
        if index + 1 < len(times):
            t0, t1 = times[index], times[index + 1]
            ratio = 0.0 if t1 <= t0 else max(0.0, min(1.0, (t - t0) / (t1 - t0)))
            p0 = points[index].positions
            p1 = points[index + 1].positions
            arm_positions = [
                float(a) + (float(b) - float(a)) * ratio for a, b in zip(p0, p1)
            ]
        else:
            arm_positions = [float(v) for v in points[-1].positions]

        merged = dict(start_positions)
        for name, value in zip(names, arm_positions):
            merged[name] = value

        msg = JointState()
        msg.header.stamp = node.get_clock().now().to_msg()
        msg.name = list(ALL_JOINTS)
        msg.position = [float(merged.get(name, 0.0)) for name in ALL_JOINTS]
        publisher.publish(msg)

    start = time.monotonic()
    sleep_sec = 1.0 / max(1.0, float(rate_hz))
    while rclpy.ok():
        elapsed = (time.monotonic() - start) * float(speed_scale)
        if elapsed >= duration:
            break
        publish_at(elapsed)
        rclpy.spin_once(node, timeout_sec=0.0)
        time.sleep(sleep_sec)
    publish_at(duration)
    rclpy.spin_once(node, timeout_sec=0.0)


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Move the Bajie arm TCP to an xyz target using MoveIt 2.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("x", type=float, help="target x in the selected frame (m)")
    parser.add_argument("y", type=float, help="target y in the selected frame (m)")
    parser.add_argument("z", type=float, help="target z in the selected frame (m)")
    parser.add_argument(
        "--frame", default="base_footprint",
        help="target frame; base_footprint (URDF root) or base_link",
    )
    parser.add_argument("--tip-link", default="objects_link", help="TCP link to plan")
    parser.add_argument("--group", default="arm", help="MoveIt planning group")
    parser.add_argument("--srdf", default=None, help="optional SRDF path override")

    orientation = parser.add_mutually_exclusive_group()
    orientation.add_argument(
        "--rpy", nargs=3, type=float, metavar=("R", "P", "Y"),
        help="target orientation as URDF RPY (rad)",
    )
    orientation.add_argument(
        "--quat", nargs=4, type=float, metavar=("X", "Y", "Z", "W"),
        help="target orientation as quaternion",
    )
    orientation.add_argument(
        "--free-orientation", action="store_true",
        help="only constrain position; let the planner choose orientation",
    )

    parser.add_argument(
        "--relative", action="store_true",
        help="interpret x/y/z as a delta from the current TCP position",
    )
    parser.add_argument(
        "--position-tolerance", type=float, default=0.01,
        help="goal position box size (m)",
    )
    parser.add_argument(
        "--tip-offset", type=float, default=0.0,
        help="controlled point is this far along the tip_link x-axis (tool axis) "
        "from the planning tip; e.g. ~0.0085 for the fingertip center at finger "
        "angle 0.191, ~0.0103 at closed fingers",
    )
    parser.add_argument(
        "--orientation-tolerance", type=float, default=0.05,
        help="goal orientation tolerance per axis (rad)",
    )
    parser.add_argument(
        "--max-joint-delta", type=float, default=0.0,
        help="keep every arm joint within this delta of the start value (rad); 0 disables",
    )

    parser.add_argument("--planning-time", type=float, default=5.0, help="seconds")
    parser.add_argument("--planning-attempts", type=int, default=10)
    parser.add_argument("--planner", default="RRTConnect", help="OMPL planner id")
    parser.add_argument("--velocity-scaling", type=float, default=0.3)
    parser.add_argument("--acceleration-scaling", type=float, default=0.3)
    parser.add_argument(
        "--controller-name", default="arm_controller",
        help="MoveIt controller name; used for --execute",
    )
    parser.add_argument(
        "--action-ns", default="follow_joint_trajectory",
        help="FollowJointTrajectory action namespace under the controller name",
    )

    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan-only", action="store_true", help="plan but do not execute")
    mode.add_argument(
        "--play", action="store_true",
        help="publish the planned trajectory to /joint_states (RViz / simulation)",
    )
    mode.add_argument(
        "--execute", action="store_true",
        help="execute through the MoveIt controller manager (FollowJointTrajectory)",
    )

    parser.add_argument(
        "--joint-state-topic", default="/joint_states",
        help="topic used to read the current joint state",
    )
    parser.add_argument(
        "--state-timeout", type=float, default=2.0,
        help="seconds to wait for the first /joint_states message",
    )
    parser.add_argument(
        "--start-joint-state", default=None,
        help="optional JSON file with joint positions (overrides /joint_states)",
    )
    parser.add_argument(
        "--lift-joint", type=float, default=None,
        help="current lift_joint position in metres; the real robot publishes only "
        "the six arm joints on /joint_states",
    )
    parser.add_argument(
        "--allow-default-state", action="store_true",
        help="if no joint state is received, use the URDF default (all zeros)",
    )
    parser.add_argument(
        "--output", default=None,
        help="optional JSON file for the target and planned trajectory",
    )
    parser.add_argument(
        "--play-rate", type=float, default=50.0,
        help="publish rate for --play",
    )
    parser.add_argument(
        "--play-speed", type=float, default=1.0,
        help="speed scale for --play; 0.5 is half speed",
    )

    args, _unknown = parser.parse_known_args(argv)
    if not (args.plan_only or args.play or args.execute):
        args.execute = True
    return args


def main(argv: Optional[Sequence[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = parse_args(argv)

    rclpy.init(args=sys.argv)
    node = rclpy.create_node("bajie_move_xyz_cli")
    _KEEP_ALIVE.append(node)
    moveit = None
    try:
        config_dict = build_moveit_config(
            args.srdf,
            controller_name=args.controller_name,
            action_ns=args.action_ns,
        )
        moveit = MoveItPy(node_name="bajie_move_xyz", config_dict=config_dict)
        _KEEP_ALIVE.append(moveit)
        robot_model = moveit.get_robot_model()
        planning_component = moveit.get_planning_component(args.group)
        _KEEP_ALIVE.extend([robot_model, planning_component])

        # 1. Current joint state
        if args.start_joint_state:
            positions = load_joint_state_file(args.start_joint_state)
        else:
            listener = JointStateListener(node, args.joint_state_topic)
            msg = listener.wait(args.state_timeout)
            if msg is None:
                if not args.allow_default_state:
                    raise RuntimeError(
                        f"no message on {args.joint_state_topic} within "
                        f"{args.state_timeout:.1f}s; start joint_state_publisher or pass "
                        "--start-joint-state / --allow-default-state"
                    )
                print("[move_xyz] warning: no joint state received, using all-zero default")
                positions = {}
            else:
                positions = {
                    name: float(value) for name, value in zip(msg.name, msg.position)
                }

        if args.lift_joint is not None:
            positions["lift_joint"] = float(args.lift_joint)
        start_state, full_positions = make_robot_state(robot_model, positions)
        planning_component.set_start_state(robot_state=start_state)

        if not check_start_state(moveit, full_positions):
            print("[move_xyz] refusing to plan from a self-colliding start state")
            return 1

        # 2. Goal
        current_pose = tcp_pose_in_frame(start_state, args.frame, args.tip_link)
        target = Vector3(
            x=float(args.x),
            y=float(args.y),
            z=float(args.z),
        )
        if args.relative:
            target.x += current_pose.position.x
            target.y += current_pose.position.y
            target.z += current_pose.position.z

        if args.quat:
            target_orientation = normalize_quat(args.quat)
        elif args.rpy:
            target_orientation = normalize_quat(
                matrix_to_quat_xyzw(rpy_to_matrix(*args.rpy))
            )
        elif args.free_orientation:
            target_orientation = None
        else:
            target_orientation = current_pose.orientation

        if args.tip_offset:
            if target_orientation is None:
                raise RuntimeError("--tip-offset requires a fixed orientation")
            tool_axis = quat_to_matrix(target_orientation)[:, 0]
            target.x -= float(args.tip_offset) * float(tool_axis[0])
            target.y -= float(args.tip_offset) * float(tool_axis[1])
            target.z -= float(args.tip_offset) * float(tool_axis[2])
            print(
                f"[move_xyz] tip offset {args.tip_offset:.5f} m along tool axis; "
                f"objects_link target=({target.x:.4f}, {target.y:.4f}, {target.z:.4f})"
            )

        constraints = build_goal_constraints(
            args.frame,
            args.tip_link,
            target,
            target_orientation,
            args.position_tolerance,
            args.orientation_tolerance,
            args.max_joint_delta,
            full_positions,
        )
        planning_component.set_goal_state(motion_plan_constraints=[constraints])

        # 3. Plan
        params = PlanRequestParameters(moveit)
        params.planning_pipeline = "ompl"
        params.planner_id = args.planner
        params.planning_time = float(args.planning_time)
        params.planning_attempts = int(args.planning_attempts)
        params.max_velocity_scaling_factor = float(args.velocity_scaling)
        params.max_acceleration_scaling_factor = float(args.acceleration_scaling)

        print(
            f"[move_xyz] planning to frame={args.frame} "
            f"target=({target.x:.4f}, {target.y:.4f}, {target.z:.4f}) "
            f"orientation={'free' if target_orientation is None else 'constrained'}"
        )
        plan = planning_component.plan(params)
        if plan is None or int(plan.error_code.val) != MoveItErrorCodes.SUCCESS:
            code = None if plan is None else int(plan.error_code.val)
            name = ERROR_NAMES.get(code, "UNKNOWN")
            print(f"[move_xyz] planning failed: code={code} ({name})")
            return 1

        trajectory = plan.trajectory
        _KEEP_ALIVE.extend([plan, trajectory])
        trajectory_msg = trajectory.get_robot_trajectory_msg()
        print(
            f"[move_xyz] plan ok: duration={trajectory.duration:.2f}s, "
            f"points={len(trajectory_msg.joint_trajectory.points)}"
        )

        if args.output:
            output = {
                "frame": args.frame,
                "tip_link": args.tip_link,
                "target": {
                    "x": target.x,
                    "y": target.y,
                    "z": target.z,
                    "orientation": None
                    if target_orientation is None
                    else {
                        "x": target_orientation.x,
                        "y": target_orientation.y,
                        "z": target_orientation.z,
                        "w": target_orientation.w,
                    },
                },
                "planned_trajectory": trajectory_to_dict(trajectory_msg),
            }
            with open(args.output, "w", encoding="utf-8") as handle:
                json.dump(output, handle, indent=2)
            print(f"[move_xyz] wrote {args.output}")

        # 4. Execute
        if args.play:
            print("[move_xyz] publishing planned trajectory to /joint_states")
            play_trajectory(
                node,
                trajectory_msg,
                full_positions,
                rate_hz=args.play_rate,
                speed_scale=args.play_speed,
            )
            print("[move_xyz] trajectory playback finished")
        elif args.execute:
            print("[move_xyz] executing through MoveIt controller manager")
            try:
                status = moveit.execute(args.group, trajectory, blocking=True)
                status_name = str(status.status)
                print(f"[move_xyz] execution status: {status_name}")
                if status_name != "SUCCEEDED":
                    return 1
            except Exception as exc:  # noqa: BLE001
                print(
                    "[move_xyz] execution failed: "
                    f"{type(exc).__name__}: {exc}\n"
                    "  Check that the FollowJointTrajectory action server configured in "
                    "moveit_controllers.yaml is running. Use --plan-only or --play to "
                    "validate planning without a controller."
                )
                return 1
        else:
            print("[move_xyz] plan-only mode; no motion executed")

        return 0
    finally:
        # Let the process exit; explicitly calling MoveItPy.shutdown() here can
        # shut rclcpp down while Python still owns planning-scene objects.
        pass


def entrypoint() -> None:
    """Console entry point.

    MoveItPy (Humble) and a rclpy node in the same process can segfault while
    Python tears down the C++ planning scene. Bypass the teardown after the
    work is done; the OS reclaims the process memory.
    """
    code = 0
    try:
        code = main()
    except Exception as exc:  # noqa: BLE001
        print(f"[move_xyz] error: {type(exc).__name__}: {exc}", file=sys.stderr)
        code = 1
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(int(code))


if __name__ == "__main__":
    entrypoint()
