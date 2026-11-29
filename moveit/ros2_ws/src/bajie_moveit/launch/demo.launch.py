"""Launch MoveIt move_group, robot_state_publisher, joint_state_publisher and RViz."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import AndSubstitution, LaunchConfiguration, NotSubstitution
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def load_moveit_config():
    return (
        MoveItConfigsBuilder("bajie_robot", package_name="bajie_moveit")
        .robot_description(file_path="config/bajie_robot.urdf.xacro")
        .robot_description_semantic(file_path="config/bajie_robot.srdf")
        .trajectory_execution(file_path="config/moveit_controllers.yaml")
        .planning_pipelines(pipelines=["ompl"], load_all=False)
        .to_moveit_configs()
    )


def generate_launch_description():
    moveit_config = load_moveit_config()
    share = get_package_share_directory("bajie_moveit")
    rviz_config = os.path.join(share, "rviz", "moveit.rviz")

    use_sim_time = LaunchConfiguration("use_sim_time")
    rviz = LaunchConfiguration("rviz")
    gui = LaunchConfiguration("gui")
    publish_joint_states = LaunchConfiguration("publish_joint_states")
    fake_controller = LaunchConfiguration("fake_controller")
    fake_action_name = LaunchConfiguration("fake_action_name")

    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description, {"use_sim_time": use_sim_time}],
    )

    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        output="screen",
        parameters=[moveit_config.robot_description],
        condition=IfCondition(gui),
    )

    joint_state_publisher = Node(
        package="joint_state_publisher",
        executable="joint_state_publisher",
        output="screen",
        parameters=[moveit_config.robot_description],
        condition=IfCondition(
            AndSubstitution(
                AndSubstitution(publish_joint_states, NotSubstitution(gui)),
                NotSubstitution(fake_controller),
            )
        ),
    )

    fake_controller_node = Node(
        package="bajie_moveit",
        executable="fake_arm_controller",
        output="screen",
        parameters=[{"action_name": fake_action_name}],
        condition=IfCondition(fake_controller),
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
            DeclareLaunchArgument("rviz", default_value="true"),
            DeclareLaunchArgument(
                "gui",
                default_value="false",
                description="use joint_state_publisher_gui instead of joint_state_publisher",
            ),
            DeclareLaunchArgument(
                "publish_joint_states",
                default_value="true",
                description="start joint_state_publisher; disable when move_xyz --play publishes /joint_states",
            ),
            DeclareLaunchArgument(
                "fake_controller",
                default_value="false",
                description="start a fake FollowJointTrajectory server (RViz demo only)",
            ),
            DeclareLaunchArgument(
                "fake_action_name",
                default_value="/arm_controller/follow_joint_trajectory",
                description="action name for the fake controller",
            ),
            robot_state_publisher,
            joint_state_publisher_gui,
            joint_state_publisher,
            fake_controller_node,
            move_group,
            rviz_node,
        ]
    )
