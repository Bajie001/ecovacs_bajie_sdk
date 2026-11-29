# bajie_moveit

> 仓库级入口：[`../../../README.md`](../../../README.md) · 真机流程：[`../../../docs/REAL_ROBOT.md`](../../../docs/REAL_ROBOT.md) · Agent 规则：[`../../../AGENTS.md`](../../../AGENTS.md)

基于 **MoveIt 2 / ROS 2 Humble** 的八界机械臂 xyz 运动接口。

给定机器人坐标系下的 `x y z`，规划并（可选）执行 `objects_link`（厂商抓取点；可用 `--tip-offset` 换算到指尖）到目标点的运动。

## 功能

- `base_footprint` 或 `base_link` 坐标系下的 xyz 目标。
- 默认保持当前 TCP 姿态；也支持 `--rpy`、`--quat`、`--free-orientation`。
- MoveIt 对**起点、终点和整条路径**做自碰撞检查。
- SRDF 只禁用相邻连杆和两个夹爪手指之间的碰撞；机械臂与本体、头部、升降柱的碰撞不会被关闭。
- 三种模式：
  - `--plan-only`：只规划，不运动。
  - `--play`：规划后把轨迹发布到 `/joint_states`，用于 RViz / Isaac Sim 可视化。
  - `--execute`：通过 MoveIt controller manager 执行（需要 `FollowJointTrajectory` action server）。

## 坐标与单位

| 项 | 值 |
|:---|:---|
| 默认 frame | `base_footprint`（URDF 根，地面投影） |
| 可选 frame | `base_link`（底盘坐标系；官方 URDF 中比 `base_footprint` 高 7 cm） |
| 单位 | 米（m） |
| TCP | `objects_link`（厂商抓取点，不是物理指尖；见第 7 节） |
| 规划组 | `arm`（`joint1`..`joint6`） |

> `objects_link` 的 x 轴是工具轴，y 轴是两指开合方向。

**原点是驱动轮轴中心，不是严格意义上的底盘几何中心。**

- `base_footprint`：轮轴中心的地面投影，`z = 0` 是地面。
- `base_link`：轮轴中心高度，`z = +0.07 m`；x/y 与 `base_footprint` 相同。
- 底盘几何中心在 `x ≈ -1.85 cm`（略靠后），`y = 0`。
- 轮距：`y = ±0.1575 m`；前万向轮 `x = +0.125 m`，后万向轮 `x = -0.162 m`。

![base_footprint / base_link frames](docs/frames.svg)

## 构建

```bash
cd <REPO>/moveit/ros2_ws
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
```

Docker 方式：

```bash
cd <REPO>/moveit/docker
docker build -t bajie/ros-humble:latest -f Dockerfile.ros .
# 运行方式见 `moveit/docker/README.md`
```

容器内：

```bash
cd <REPO>/moveit/ros2_ws
colcon build --symlink-install --packages-select bajie_robot bajie_moveit
source install/setup.bash
```

## 使用

### 1. 只规划（不动机器人）

没有 `/joint_states` 时用 `--allow-default-state` 以全零位姿规划：

```bash
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --plan-only --allow-default-state
```

有 `/joint_states` 时（例如先启动 `demo.launch.py`）直接：

```bash
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --plan-only
```

### 2. 规划 + RViz / Isaac Sim 播放

```bash
# 终端 1：启动 robot_state_publisher + move_group + RViz
ros2 launch bajie_moveit demo.launch.py rviz:=true publish_joint_states:=false

# 终端 2：规划并播放到 /joint_states
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --play
```

`--play` 只发布 `/joint_states`，**不会控制真实机器人**。Isaac Sim 的 ROS 2 Bridge 可以直接订阅 `/joint_states` 或由你们的桥接节点转发。

### 3. 无真机：RViz + fake controller 闭环

没有真实机器人时，可以用包内自带的 fake `FollowJointTrajectory` server 验证
MoveIt 的 plan → execute 链路（只发布 `/joint_states`，不控制真实机器人）：

```bash
# 终端 1
ros2 launch bajie_moveit demo.launch.py \
  rviz:=true fake_controller:=true publish_joint_states:=false

# 终端 2
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --execute
```

### 4. 真实机器人执行（已验证）

真机验证使用 **宿主机 MoveIt 规划 + 真机 `/arm_controller/follow_joint_trajectory` 执行**。
真机上的 `/move_group` 不一定在运行；`/arm_controller` action server 是可靠的执行接口。

#### 4.1 关键前提

- 真机 SSH：`ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP>`。
- 真机 `/joint_states` 只包含 `joint1`..`joint6`，**不包含 `lift_joint`**。
  升降柱在规划时必须作为固定关节传入，否则 TCP 高度会差一个升降行程。
  验证时升降柱在最高位，`lift_joint=0.44`。
- 真机控制器使用 **Cyclone DDS**。在真机上执行 action 客户端时必须：
  ```bash
  export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
  ```
  使用默认 Fast DDS 会出现 `RTPS_READER_HISTORY` / goal response 超时。
- 真机没有 `scp`/SFTP；用 `ssh ... 'cat > /tmp/file' < localfile` 传文件。

#### 4.2 宿主机规划

先在宿主机（MoveIt Docker）准备起始关节 JSON。下面的数值只是示例，请用真机当前状态替换；`lift_joint` 必须写当前值：

```json
{
  "lift_joint": 0.44,
  "pitch_joint": 0.0,
  "joint1": 0.228,
  "joint2": 1.275,
  "joint3": 1.991,
  "joint4": -0.048,
  "joint5": -2.341,
  "joint6": 0.163
}
```

也可以不写 `lift_joint`，改用 `--lift-joint 0.44` 覆盖。

真机上也可以用 `robot_state.py` 自动生成（从 `/joint_states` 读 6 个臂关节，从 TF 读
`base_link -> arm_base_link` 并换算 `lift_joint`）：

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> 'cat > /tmp/robot_state.py' \
  < <REPO>/moveit/ros2_ws/src/bajie_moveit/bajie_moveit/robot_state.py
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> \
  'source /opt/ros/humble/setup.bash; python3 /tmp/robot_state.py --pretty' \
  > robot_state.json
```

```bash
cd <REPO>/moveit/ros2_ws
source install/setup.bash
ros2 run bajie_moveit move_xyz 0 -0.01 0 --relative --plan-only \
  --start-joint-state robot_state.json \
  --frame base_footprint --tip-link objects_link \
  --position-tolerance 0.002 \
  --output robot_plan.json
```

`--position-tolerance 0.002` 让 1 cm 级小位移的终点误差不超过 ±1 mm；默认 1 cm 的容差可能让 IK 选到偏移较大的解。

#### 4.3 传到真机并执行

```bash
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> 'cat > /tmp/robot_plan.json' < robot_plan.json
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP> 'cat > /tmp/execute_plan.py' \
  < <REPO>/moveit/ros2_ws/src/bajie_moveit/bajie_moveit/execute_plan.py
ssh -p <SSH_PORT> <ROBOT_USER>@<ROBOT_IP>
```

在真机上：

```bash
source /opt/ros/humble/setup.bash
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

# 1) 零位移 hold 测试（只发当前关节，理论不动）
python3 /tmp/execute_plan.py --hold --dry-run
python3 /tmp/execute_plan.py --hold

# 2) 执行规划
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json --dry-run
python3 /tmp/execute_plan.py --plan /tmp/robot_plan.json
```

如果 `bajie_moveit` 已安装到真机的 ROS 2 环境，也可以：

```bash
ros2 run bajie_moveit execute_plan --plan /tmp/robot_plan.json
```

`execute_plan` 会校验轨迹起始点与当前 `/joint_states` 的误差（默认 0.02 rad），不一致会拒绝执行。

#### 4.4 已验证结果

- `--hold`：`status=4`、`error_code=0`（`SUCCEEDED`）。
- MoveIt 规划的 22 点轨迹：真机执行成功，关节从
  `(0.003, 1.322, 2.015, -0.001, -2.312, 0.005)` 到
  `(0.228, 1.275, 1.991, -0.048, -2.341, 0.163)`。
- MoveIt 规划的 **-y 1 cm** 小位移：真机执行成功，
  `base_link -> objects_link` 从 `(0.279, -0.062, 0.871)` 到
  `(0.280, -0.072, 0.871)`。
- 真机控制器有一个 **单关节 goal tolerance ≈ 0.0087 rad** 的闭环检查。
  5 mm 向上、2 mm 位置的精确轨迹被接受后停在 `outside goal tolerance`；
  换成本地可行的 -y 方向后执行成功。若某个目标被控制器卡住：
  - 优先换方向 / 换目标，保持关节增量局部；
  - 或重新启动真机自己的 `move_group`，让厂商控制器处理轨迹；
  - 不要直接改控制器的安全参数。

#### 4.5 `--execute` 与真机

`move_xyz --execute` 走 MoveItPy 的 controller manager，适用于 **仿真 / fake controller**。
真机验证请使用上面的 `--plan-only --output` + `execute_plan` 流程。
如果希望 `move_xyz` 直接执行真机，需要保证宿主机 MoveIt 与真机控制器在同一 DDS 域，并且安装 Cyclone DDS；当前 `bajie/ros-humble` 镜像只带 Fast DDS。

### 5. 指定末端姿态

```bash
# URDF RPY（弧度）
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --rpy 3.14159 0.0 0.0 --plan-only

# 四元数 x y z w
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --quat 0.0 1.0 0.0 0.0 --plan-only

# 只约束位置，姿态交给规划器
ros2 run bajie_moveit move_xyz 0.70 0.0 0.65 --free-orientation --plan-only
```

### 6. 相对当前 TCP 的增量

```bash
ros2 run bajie_moveit move_xyz 0.0 0.0 0.05 --relative --plan-only
```

### 7. 目标点是哪个 link？夹爪末端怎么定？

`move_xyz x y z` 的 `(x, y, z)` 是 `--tip-link`（默认 `objects_link`）的**原点**在
`--frame` 下的位置。

- `objects_link` 是厂商 URDF 里的“抓取点”（grasp point），在 `gripper_link` 的
  z 轴方向 0.12236 m 处；它是两指之间的抓取参考点，**不是物理指尖**。
- 手指实际指尖中心在 `objects_link` 的 x 轴（工具轴）前方约 1 cm：
  - 手指闭合（`arm_finger_joint1=0`）时约 **0.0103 m**；
  - 当前手指开度 `q` 时：`offset = 0.037 + 0.0956365*cos(q) - 0.12236`；
    例如 `q=0.191` 时约 **0.0085 m**。
- 如果你要求 **物理夹爪末端中心** 到 `(0.6, 0.6, 0.6)`，用 `--tip-offset`：

  ```bash
  # 当前手指开度 0.191 rad，指尖中心偏移约 0.0085 m
  ros2 run bajie_moveit move_xyz 0.6 0.6 0.6 --tip-offset 0.0085 --plan-only
  ```

  此时 `objects_link` 会被放到 `(0.6, 0.6, 0.6)` 沿工具轴反方向 0.0085 m 的位置，
  使指尖中心到达目标。

  > `(0.6, 0.6, 0.6)` 在 `base_footprint` 下离当前 TCP 较远；**保持当前姿态可能不可达**
  > （`--plan-only` 会失败）。可用 `--free-orientation` 先确认位置可达，再选一个可达姿态；
  > `--tip-offset` 需要固定姿态，不能和 `--free-orientation` 同时使用。
- 如果要求的是 **左侧/右侧手指 link 的原点**，可以用
  `--tip-link gripper_left_link` / `gripper_right_link`；注意这两个 link 的原点在
  手指根部，不是指尖。
- `--tip-offset` 需要固定姿态（不能用 `--free-orientation`），因为偏移方向由目标
  姿态的工具轴决定。

## 常用参数

| 参数 | 默认 | 说明 |
|:---|:---|:---|
| `--frame` | `base_footprint` | 目标坐标系；也可用 `base_link` |
| `--tip-link` | `objects_link` | 被规划的 TCP link |
| `--tip-offset` | 0 m | 被控点沿工具轴（`tip_link` 的 x 轴）距规划点的距离；见第 7 节 |
| `--group` | `arm` | MoveIt planning group |
| `--relative` | false | xyz 解释为相对当前 TCP 的增量 |
| `--position-tolerance` | 0.01 m | 目标位置盒尺寸 |
| `--orientation-tolerance` | 0.05 rad | 每个轴的姿态容差 |
| `--max-joint-delta` | 0（关闭） | 额外限制每个臂关节相对起点的变化量（rad）；会改变 IK 采样，可能使规划失败，默认关闭 |
| `--planning-time` | 5.0 s | OMPL 单次规划时间 |
| `--planning-attempts` | 10 | 规划尝试次数 |
| `--planner` | `RRTConnect` | OMPL planner id |
| `--controller-name` | `arm_controller` | `--execute` 使用的 MoveIt controller 名 |
| `--action-ns` | `follow_joint_trajectory` | controller 下的 action 命名空间 |
| `--velocity-scaling` | 0.3 | 速度缩放 |
| `--acceleration-scaling` | 0.3 | 加速度缩放 |
| `--joint-state-topic` | `/joint_states` | 当前关节状态 topic |
| `--state-timeout` | 2.0 s | 等待 `/joint_states` 的时间 |
| `--start-joint-state` | 无 | 用 JSON 文件指定起始关节角，覆盖 `/joint_states` |
| `--lift-joint` | 无 | 指定当前升降关节位置（m）；真机 `/joint_states` 只有 6 个臂关节 |
| `--allow-default-state` | false | 没有 `/joint_states` 时用全零位姿 |
| `--output` | 无 | 保存目标与规划轨迹到 JSON |
| `--play-rate` | 50 Hz | `--play` 的发布频率 |
| `--play-speed` | 1.0 | `--play` 的速度倍率 |

## 自碰撞与环境碰撞

- `config/bajie_robot.srdf` 的 `disable_collisions` 只保留：
  - 相邻连杆（`Adjacent`）
  - 两个夹爪手指之间（`Default`）
- 其余所有连杆对都会由 MoveIt 检查，包括：
  - 臂 vs `lift_link` / `base_link` / `head_pitch_link`
  - 夹爪 vs 本体
- 规划器会检查起点、目标以及整条轨迹上的每个状态；如果起点或目标自碰撞，会直接失败。
- **环境障碍**（桌面、墙、人）默认不在 planning scene 中。需要的话：
  - 在 RViz 的 MotionPlanning 面板里添加 collision object；或
  - 用 `planning_scene` / `collision_object` topic 注入；或
  - 接入点云/octomap 感知管线。
- `lift_joint`、`pitch_joint` 在规划中按当前值固定。如果升降或头部移动，需要重新规划。

## 关键文件

| 文件 | 作用 |
|:---|:---|
| `config/bajie_robot.srdf` | planning group + 自碰撞矩阵 |
| `config/joint_limits.yaml` | 速度/加速度限制（官方 URDF 的 effort/velocity 为 0，这里覆盖） |
| `config/kinematics.yaml` | KDL IK |
| `config/ompl_planning.yaml` | OMPL / RRTConnect |
| `config/moveit_controllers.yaml` | `FollowJointTrajectory` controller 配置 |
| `config/bajie_robot.urdf.xacro` | 官方 URDF 副本（include `bajie_robot` 包的 gripper/标定文件）；官方模型更新时同步替换 |
| `bajie_moveit/move_xyz.py` | xyz CLI / MoveItPy 规划节点 |
| `bajie_moveit/execute_plan.py` | 真机 `FollowJointTrajectory` 执行器（plan JSON / hold / dry-run） |
| `bajie_moveit/robot_state.py` | 真机状态采集：6 个臂关节 + TF 换算的 `lift_joint` |
| `launch/demo.launch.py` | robot_state_publisher + joint_state_publisher + move_group + RViz |
| `launch/move_group.launch.py` | 真实机器人用的 move_group + robot_state_publisher |

## 已知限制

- 官方 URDF 的关节 `effort` / `velocity` 是 0；`joint_limits.yaml` 使用了保守值，真机使用前请按实际参数标定。
- KDL IK 对某些极端姿态可能失败；可尝试增大 `--planning-time` / `--planning-attempts`，或换 `--rpy` / `--free-orientation`。
- MoveItPy 与 rclpy 在 Humble 下同时使用，进程退出时可能出现 C++ 析构顺序导致的 segfault；CLI 通过 `os._exit()` 规避，不影响规划/执行结果。
- 本包不实现真实机器人的 `FollowJointTrajectory` 服务；它假设机器人 ROS 2 侧已经提供，或由你们的桥接节点提供。
- 真机控制器使用 Cyclone DDS；`execute_plan` 必须以 `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` 运行。
- 真机控制器在闭环模式下按单关节 goal tolerance（约 0.0087 rad）检查；某些精确小位移会被接受后停在 `outside goal tolerance`，此时应换局部方向/目标，或使用真机自己的 `move_group`，不要直接修改安全参数。

## 已验证

在 `bajie/ros-humble` 镜像（ROS 2 Humble + MoveIt 2.5.10，Python 3.10）中验证：

- `move_xyz --plan-only`：`base_footprint` / `base_link` / `--relative` / `--rpy` / `--free-orientation`。
- `move_xyz --play`：规划后向 `/joint_states` 发布 10 个关节的轨迹。
- `move_xyz --execute`：用临时 `FollowJointTrajectory` action server 验证 controller 链路，状态 `SUCCEEDED`。
- `demo.launch.py`：`robot_state_publisher` + `joint_state_publisher` + `move_group` 正常启动，`move_xyz` 能读取实时 `/joint_states` 并规划。

在真实八界机器人（`<ROBOT_IP>:<SSH_PORT>`，ROS 2 Humble）上验证：

- 真机 `/arm_controller/follow_joint_trajectory` 在 `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` 下可用；
  默认 Fast DDS 会出现 `RTPS_READER_HISTORY` 和 goal response 超时。
- 零位移 hold：`SUCCEEDED`。
- MoveIt 规划的 22 点轨迹：执行成功，关节到达规划终点。
- MoveIt 规划的 -y 1 cm 小位移：执行成功，TCP 的 y 从 -0.062 变到 -0.072 m。
- 真机控制器对单关节 goal tolerance（≈0.0087 rad）敏感；小位移规划需使用
  `--position-tolerance 0.002`，并优先选择关节增量局部的方向。
