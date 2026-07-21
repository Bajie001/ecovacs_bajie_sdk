# C++ 运行方式（desk_demo）

## 构建

在 `cpp` 根目录统一编译（会编出 `desk_demo` 等 demo）：

```bash
cd cpp
make build              # x86（默认）
make build ARCH=arm     # ARM（机器人）
```

产物：

- PC：`out/x86/desk_demo`
- 机器人：`out/arm/desk_demo`

（同目录下有 `librobot_sdk.so*`，运行前需在该目录下执行。）

> 运行不要用 `build/bin/desk_demo`，那是进 `desk_demo` 子目录单独 cmake 才有的路径；与上面 `make build` 不是一套。

## 运行

### PC 端（示例机器人 192.168.1.102，按实际替换）

```bash
cd cpp/out/x86
export ECO_ROBOT_HOST=192.168.1.102
./desk_demo \
  --ws-url ws://192.168.1.102:9900/ \
  --area-name "房间0的桌子1" \
  --user-input "把玩偶放到日历前面"
```

### 机器人下板本机

```bash
cd cpp/out/arm
export ECO_ROBOT_HOST=10.10.10.12
./desk_demo \
  --ws-url ws://127.0.0.1:9900/ \
  --area-name "房间0的桌子1" \
  --user-input "把玩偶放到日历前面"
```

### 机器人上板本机

```bash
cd cpp/out/arm
export ECO_ROBOT_HOST=127.0.0.1
./desk_demo \
  --ws-url ws://10.10.10.11:9900/ \
  --area-name "房间0的桌子1" \
  --user-input "把玩偶放到日历前面"
```
