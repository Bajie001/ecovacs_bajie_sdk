#!/usr/bin/env python3
"""Print the current Bajie joint state as JSON for ``move_xyz --start-joint-state``.

The real robot publishes only ``joint1``..``joint6`` on ``/joint_states``.  The
lift joint is recovered from TF (``base_link`` -> ``arm_base_link``) so that the
host planner computes the correct TCP height.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time

import rclpy
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import JointState
from tf2_ros import Buffer, TransformListener

ARM_JOINTS = ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"]
FINGER_JOINTS = ["arm_finger_joint1", "arm_finger_joint2"]
#: URDF sum of base_link -> lift_base_link -> lift_link -> arm_base_link at lift=0.
LIFT_ZERO_Z = 0.095 + 0.1 + 0.28767


class StateNode(Node):
    def __init__(self) -> None:
        super().__init__("bajie_robot_state")
        self.positions: dict[str, float] = {}
        self.stamp: float | None = None
        self.create_subscription(JointState, "/joint_states", self._on_joint_state, 10)
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

    def _on_joint_state(self, msg: JointState) -> None:
        for name, position in zip(msg.name, msg.position):
            self.positions[str(name)] = float(position)
        if all(name in self.positions for name in ARM_JOINTS):
            self.stamp = time.monotonic()

    def wait_for_arm(self, timeout: float) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)
            if self.stamp is not None:
                return True
        return False

    def lift_position(self, fallback: float | None) -> float | None:
        deadline = time.monotonic() + 2.0
        while time.monotonic() < deadline:
            try:
                transform = self.tf_buffer.lookup_transform(
                    "base_link", "arm_base_link", Time()
                )
                return float(transform.transform.translation.z) - LIFT_ZERO_Z
            except Exception:
                rclpy.spin_once(self, timeout_sec=0.1)
        return fallback


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument(
        "--lift-joint",
        type=float,
        default=None,
        help="fallback lift position when TF is unavailable",
    )
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args(argv)

    rclpy.init()
    node = StateNode()
    try:
        if not node.wait_for_arm(args.timeout):
            print("no complete arm /joint_states", file=sys.stderr)
            return 1
        state = {name: round(node.positions[name], 6) for name in ARM_JOINTS}
        lift = node.lift_position(args.lift_joint)
        if lift is not None:
            state["lift_joint"] = round(lift, 4)
        for name in FINGER_JOINTS:
            if name in node.positions:
                state[name] = round(node.positions[name], 6)
        print(json.dumps(state, indent=2 if args.pretty else None))
        return 0
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    sys.exit(main())
