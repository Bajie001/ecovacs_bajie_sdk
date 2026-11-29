# Docker image — ROS 2 Humble + MoveIt 2

`Dockerfile.ros` builds a ROS 2 Humble image with:

- MoveIt 2 (`ros-humble-moveit`, `moveit_py`, planners, kinematics, visualization)
- RViz 2
- xacro / URDF
- robot_state_publisher / joint_state_publisher
- TF tools

## Build

```bash
cd moveit/docker
docker build -t bajie/ros-humble:latest -f Dockerfile.ros .
```

The Dockerfile uses Tsinghua mirrors for `packages.ros.org` and Ubuntu; adjust the
`sed` lines if your network needs different mirrors.

## Run

```bash
docker run --rm -it \
  --network host \
  -v "$HOME:$HOME" \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -e DISPLAY="${DISPLAY:-:0}" \
  -e HOME="$HOME" \
  --user "$(id -u):$(id -g)" \
  -w "$PWD" \
  bajie/ros-humble:latest
```

Inside the container:

```bash
source /opt/ros/humble/setup.bash
cd moveit/ros2_ws
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
ros2 pkg executables bajie_moveit
```

## DDS note

This image contains **Fast DDS only**. The real Bajie arm controller uses
**Cyclone DDS** for action communication; with Fast DDS the action server is visible
but goal responses fail (`RTPS_READER_HISTORY`, goal response timeout).

The validated real-robot flow is:

1. Plan on the host (this image).
2. Copy the plan and `execute_plan.py` to the robot.
3. Execute on the robot with `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`.

If you want to execute directly from the container, install
`ros-humble-rmw-cyclonedds-cpp` in the image and verify DDS discovery between the
container and the robot. That path was not validated here.
