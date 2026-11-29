#!/usr/bin/env python3
"""A minimal FollowJointTrajectory server for RViz / no-hardware demos.

It publishes the received trajectory to /joint_states at 50 Hz. It does NOT
command a real robot. Use it only to validate the MoveIt plan/execute path.
"""

from __future__ import annotations

import time
from typing import Dict, List

import rclpy
from control_msgs.action import FollowJointTrajectory
from rclpy.action import ActionServer
from rclpy.node import Node
from sensor_msgs.msg import JointState

ALL_JOINTS = [
    "lift_joint",
    "pitch_joint",
    "joint1",
    "joint2",
    "joint3",
    "joint4",
    "joint5",
    "joint6",
    "arm_finger_joint1",
    "arm_finger_joint2",
]


def _time_from_start(point: object) -> float:
    return float(point.time_from_start.sec) + float(point.time_from_start.nanosec) * 1e-9


class FakeArmController(Node):
    def __init__(self) -> None:
        super().__init__("fake_arm_controller")
        self.declare_parameter("action_name", "/arm_controller/follow_joint_trajectory")
        self.declare_parameter("joint_states_topic", "/joint_states")
        self.declare_parameter("publish_rate", 50.0)

        action_name = str(self.get_parameter("action_name").value)
        topic = str(self.get_parameter("joint_states_topic").value)
        self.rate = float(self.get_parameter("publish_rate").value)
        self.publisher = self.create_publisher(JointState, topic, 10)
        self.busy = False
        self.server = ActionServer(
            self, FollowJointTrajectory, action_name, self.execute_callback
        )
        self.create_timer(0.1, self.publish_idle)
        self.get_logger().info(f"fake FollowJointTrajectory server on {action_name}")

    def publish(self, positions: Dict[str, float]) -> None:
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = list(ALL_JOINTS)
        msg.position = [float(positions.get(name, 0.0)) for name in ALL_JOINTS]
        self.publisher.publish(msg)

    def publish_idle(self) -> None:
        if not self.busy:
            self.publish({name: 0.0 for name in ALL_JOINTS})

    def execute_callback(self, goal_handle: object) -> FollowJointTrajectory.Result:
        self.busy = True
        trajectory = goal_handle.request.trajectory
        names: List[str] = list(trajectory.joint_names)
        points = list(trajectory.points)
        result = FollowJointTrajectory.Result()

        if not points:
            result.error_code = FollowJointTrajectory.Result.INVALID_GOAL
            goal_handle.abort()
            self.busy = False
            return result

        times = [_time_from_start(point) for point in points]
        duration = times[-1]
        start = time.monotonic()
        step = 1.0 / max(1.0, self.rate)

        while rclpy.ok():
            if goal_handle.is_cancel_requested:
                result.error_code = FollowJointTrajectory.Result.SUCCESSFUL
                goal_handle.canceled()
                self.busy = False
                return result

            elapsed = time.monotonic() - start
            if elapsed >= duration:
                break

            index = 0
            while index + 1 < len(times) and elapsed > times[index + 1]:
                index += 1
            if index + 1 < len(times):
                t0, t1 = times[index], times[index + 1]
                ratio = 0.0 if t1 <= t0 else max(0.0, min(1.0, (elapsed - t0) / (t1 - t0)))
                p0 = points[index].positions
                p1 = points[index + 1].positions
                arm_positions = [
                    float(a) + (float(b) - float(a)) * ratio for a, b in zip(p0, p1)
                ]
            else:
                arm_positions = [float(v) for v in points[-1].positions]

            positions = {name: 0.0 for name in ALL_JOINTS}
            for name, value in zip(names, arm_positions):
                positions[name] = value
            self.publish(positions)
            time.sleep(step)

        positions = {name: 0.0 for name in ALL_JOINTS}
        for name, value in zip(names, points[-1].positions):
            positions[name] = float(value)
        self.publish(positions)

        result.error_code = FollowJointTrajectory.Result.SUCCESSFUL
        goal_handle.succeed()
        self.busy = False
        return result


def main() -> None:
    rclpy.init()
    node = FakeArmController()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
