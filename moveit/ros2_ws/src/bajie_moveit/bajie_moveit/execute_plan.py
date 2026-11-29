#!/usr/bin/env python3
"""Execute a ``move_xyz --output`` plan on the Bajie arm controller.

The plan is produced on a machine with MoveIt (for example the ``bajie/ros-humble``
Docker image), copied to the robot, and executed here.  The robot's arm controller
uses Cyclone DDS, so run this script with::

    export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

Fast DDS can discover the action server but fails to deserialize its goal/result
responses (``RTPS_READER_HISTORY`` errors).

Safety checks:
  * the plan only contains ``joint1``..``joint6``
  * its first point matches the current ``/joint_states`` within
    ``--max-start-error``
  * ``--dry-run`` prints the goal without sending it
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from typing import Any

import rclpy
from builtin_interfaces.msg import Duration
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionClient
from rclpy.node import Node
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectoryPoint

ARM_JOINTS = ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"]
DEFAULT_ACTION = "/arm_controller/follow_joint_trajectory"


def load_plan(path: str) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if "planned_trajectory" in data:
        data = data["planned_trajectory"]
    if "joint_names" not in data or "points" not in data:
        raise ValueError(f"{path}: expected planned_trajectory.joint_names/points")
    names = [str(name) for name in data["joint_names"]]
    if names != ARM_JOINTS:
        raise ValueError(f"{path}: expected joints {ARM_JOINTS}, got {names}")
    if not data["points"]:
        raise ValueError(f"{path}: empty trajectory")
    return data


def make_duration(seconds: float) -> Duration:
    seconds = max(0.0, float(seconds))
    sec = int(math.floor(seconds))
    nanosec = int(round((seconds - sec) * 1e9))
    if nanosec >= 1_000_000_000:
        sec += 1
        nanosec -= 1_000_000_000
    return Duration(sec=sec, nanosec=nanosec)


class Executor(Node):
    def __init__(self, action: str, max_start_error: float) -> None:
        super().__init__("bajie_execute_plan")
        self.max_start_error = max_start_error
        self.latest: JointState | None = None
        self._sub = self.create_subscription(
            JointState, "/joint_states", self._on_joint_state, 10
        )
        self.client = ActionClient(self, FollowJointTrajectory, action)

    def _on_joint_state(self, msg: JointState) -> None:
        if all(name in msg.name for name in ARM_JOINTS):
            self.latest = msg

    def wait_joint_state(self, timeout: float) -> JointState:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)
            if self.latest is not None:
                return self.latest
        raise RuntimeError(f"no complete /joint_states within {timeout:.1f}s")

    def build_goal(
        self, plan: dict[str, Any], current: JointState
    ) -> FollowJointTrajectory.Goal:
        positions = {
            name: float(position)
            for name, position in zip(current.name, current.position)
        }
        first = plan["points"][0]["positions"]
        start_error = max(
            abs(float(first[index]) - positions[name])
            for index, name in enumerate(ARM_JOINTS)
        )
        if start_error > self.max_start_error:
            raise RuntimeError(
                f"plan start state differs from /joint_states by {start_error:.4f} rad "
                f"(limit {self.max_start_error:.4f}); replan before executing"
            )
        self.get_logger().info(f"start state max error: {start_error:.5f} rad")

        goal = FollowJointTrajectory.Goal()
        goal.trajectory.header.stamp = self.get_clock().now().to_msg()
        goal.trajectory.joint_names = list(plan["joint_names"])
        for point in plan["points"]:
            trajectory_point = JointTrajectoryPoint()
            trajectory_point.positions = [float(v) for v in point["positions"]]
            trajectory_point.velocities = [
                float(v) for v in point.get("velocities", [])
            ]
            trajectory_point.accelerations = [
                float(v) for v in point.get("accelerations", [])
            ]
            trajectory_point.time_from_start = make_duration(
                float(point["time_from_start"])
            )
            goal.trajectory.points.append(trajectory_point)

        goal.goal_time_tolerance = make_duration(0.5)
        return goal

    def build_hold_goal(self, current: JointState) -> FollowJointTrajectory.Goal:
        positions = {
            name: float(position)
            for name, position in zip(current.name, current.position)
        }
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.header.stamp = self.get_clock().now().to_msg()
        goal.trajectory.joint_names = list(ARM_JOINTS)
        point = JointTrajectoryPoint()
        point.positions = [positions[name] for name in ARM_JOINTS]
        point.velocities = [0.0] * len(ARM_JOINTS)
        point.accelerations = [0.0] * len(ARM_JOINTS)
        point.time_from_start = make_duration(1.0)
        goal.trajectory.points.append(point)
        goal.goal_time_tolerance = make_duration(0.5)
        return goal

    def send(self, goal: FollowJointTrajectory.Goal, timeout: float) -> int:
        if not self.client.wait_for_server(timeout_sec=10.0):
            raise RuntimeError("FollowJointTrajectory action server not available")
        self.get_logger().info(
            f"sending {len(goal.trajectory.points)} point(s) to the arm controller"
        )
        future = self.client.send_goal_async(goal)
        rclpy.spin_until_future_complete(self, future, timeout_sec=10.0)
        handle = future.result()
        if handle is None:
            raise RuntimeError("goal response timed out")
        if not handle.accepted:
            raise RuntimeError("goal rejected")
        self.get_logger().info("goal accepted")
        result_future = handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future, timeout_sec=timeout)
        result = result_future.result()
        if result is None:
            raise RuntimeError(
                "goal result timed out; the controller may still be waiting for a "
                "collision check or a larger joint goal tolerance"
            )
        status = int(result.status)
        code = int(result.result.error_code)
        self.get_logger().info(f"result status={status} error_code={code}")
        return 0 if status == 4 and code == 0 else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Execute a move_xyz plan on /arm_controller/follow_joint_trajectory"
    )
    parser.add_argument("--plan", help="plan JSON from move_xyz --output")
    parser.add_argument(
        "--hold",
        action="store_true",
        help="send the current positions as a one-point hold trajectory",
    )
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-start-error", type=float, default=0.02, help="rad")
    parser.add_argument("--timeout", type=float, default=60.0, help="result timeout (s)")
    parser.add_argument("--action", default=DEFAULT_ACTION)
    args = parser.parse_args(argv)
    if not args.hold and not args.plan:
        parser.error("pass --hold or --plan")

    rclpy.init()
    node = Executor(args.action, args.max_start_error)
    try:
        current = node.wait_joint_state(5.0)
        if args.hold:
            goal = node.build_hold_goal(current)
        else:
            goal = node.build_goal(load_plan(args.plan), current)
        if args.dry_run:
            print(f"joint_names={goal.trajectory.joint_names}")
            print(f"points={len(goal.trajectory.points)}")
            print(f"first={list(goal.trajectory.points[0].positions)}")
            print(f"last={list(goal.trajectory.points[-1].positions)}")
            last_time = goal.trajectory.points[-1].time_from_start
            print(f"last_time={last_time.sec}.{last_time.nanosec:09d}")
            print("dry-run: not sending")
            return 0
        return node.send(goal, args.timeout)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    sys.exit(main())
