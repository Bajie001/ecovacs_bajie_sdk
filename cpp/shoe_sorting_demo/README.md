[简体中文](README.md) | [English](README_EN.md)

# 八界鞋履整理 Demo（C++）

## 一、路径：

- Python：`python/shoe_sorting/`
- C++：`cpp/shoe_sorting_demo/`

## 二、运行方式：

### 2.1 前置条件：

1. 需要语义建图完成，机身电量高于百分之 30
2. 在可视化平台语义地图模块，点击鞋子整理，划出鞋子整理区域
   > area_name 是填建立的语义地图中的需要整理的区域名称（单个，非家具），如"玄关"
   >

### 2.2 怎么填 IP

触发时候，需要保证代码位置与 sdk 保持一致，即比如都放在 pc 端，或者都放在上板

默认连 **10.10.10.12:9900**（需要根据屏幕显示的IP地址替换默认IP地址，通常机器屏幕联网后，在屏幕的最下方会有类似这样的地址：http://10.10.10.12:17890的白色字体，其中10.10.10.12就是机器的IP，根据屏幕显示的当前IP进行替换即可）。程序运行在机器人内部用 `127.0.0.1`，不能填自己的相对 IP。

### 2.3 C++ 运行方式

**构建**：

```Bash
cd cpp
make build              # 构建 x86（默认）
make build ARCH=arm     # 交叉编译 ARM
```

产物：`out/x86/shoe_sorting_demo`

**PC 端**（示例机器人IP `192.168.1.107`，按实际替换）：

```Bash
./out/x86/shoe_sorting_demo \
  ws://192.168.1.107:9900/ \
  --area-name "玄关" \
  --vis-out /tmp/shoe_vis
```

**机器人端触发**：

> 将demo工程传入机器人，可通过可视化平台中File Browser功能传入

```Bash
./out/x86/shoe_sorting_demo \
  ws://127.0.0.1:9900/ \
  --area-name "玄关" \
  --vis-out /tmp/shoe_vis
```

## 三、工作流程

1. 取消任务 → 准备姿态
2. **语义导航**——有 `carrier_box`+`front_edge` 时创建临时语义区域，否则用 `area_name`；然后导航到目标区域
3. **头部拍照**——`eco_captureImages(CameraType.HEAD)`
4. **鞋子检测**——OVD 检测（`entry=OvdEndpoint.SHOE`），返回检测到的鞋子列表
5. **鞋子配对**：

   1. 优先：按 name 分组，同组两两配对
   2. 剩余未配对：pairwise 服务匹配
6. **抓放规划**——`eco_generate_shoe_plan_steps`，生成鞋子整理pickplace步骤列表
7. **循环执行每一步**：

   1. **手臂对准**——根据 bbox / 3D 坐标定位到目标鞋子
   2. **臂图拍照**——手臂相机拍照
   3. **臂图检测**——VLM 检测臂图中的鞋子
   4. **跨视图匹配**——头图 ↔ 臂图匹配，确定精确抓取位置
   5. **抓取**——`eco_pick` / `eco_AccurateGrab`
   6. **放置**——`eco_place_3D` / `eco_AccuratePlace`，按 front_edge 计算放置朝向
8. 结束姿态 → 清理临时语义区域
