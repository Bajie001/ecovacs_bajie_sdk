"""Launch MoveIt move_group and robot_state_publisher (no joint_state_publisher).

Use this on the real robot where /joint_states is published by the robot's
ros2_control stack. Add ``rviz:=true`` to also start RViz.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    moveit_config = (
        MoveItConfigsBuilder("bajie_robot", package_name="bajie_moveit")
        .robot_description(file_path="config/bajie_robot.urdf.xacro")
        .robot_description_semantic(file_path="config/bajie_robot.srdf")
        .trajectory_execution(file_path="config/moveit_controllers.yaml")
        .planning_pipelines(pipelines=["ompl"], load_all=False)
        .to_moveit_configs()
    )
    share = get_package_share_directory("bajie_moveit")
    rviz_config = os.path.join(share, "rviz", "moveit.rviz")
    use_sim_time = LaunchConfiguration("use_sim_time")
    rviz = LaunchConfiguration("rviz")
    publish_robot_state = LaunchConfiguration("publish_robot_state")

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description, {"use_sim_time": use_sim_time}],
        condition=IfCondition(publish_robot_state),
    )

    move_group = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[moveit_config.to_dict(), {"use_sim_time": use_sim_time}],
    )

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        output="log",
        arguments=["-d", rviz_config],
        parameters=[
            moveit_config.robot_description,
            moveit_config.robot_description_semantic,
            moveit_config.robot_description_kinematics,
            moveit_config.planning_pipelines,
            moveit_config.joint_limits,
            {"use_sim_time": use_sim_time},
        ],
        condition=IfCondition(rviz),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument("use_sim_time", default_value="false"),
            DeclareLaunchArgument("rviz", default_value="false"),
            DeclareLaunchArgument(
                "publish_robot_state",
                default_value="true",
                description="start robot_state_publisher; disable if the robot already publishes TF",
            ),
            robot_state_publisher,
            move_group,
            rviz_node,
        ]
    )
