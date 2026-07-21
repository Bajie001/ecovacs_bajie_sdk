[简体中文](README.md) | [English](README_EN.md)

# Toy Storage Demo (Python)

This demo uses `BajieRobot.eco_*` APIs to implement a complete toy-storage loop: locate a container, find toys outside it, grasp each toy, and place it inside the container.

## Capability Flow

| Step | Capability |
|:---|:---|
| 1 | Locate the storage container with `eco_findObject` |
| 2 | Search for toys while filtering objects already inside the container |
| 3 | Align the wrist camera and acquire an image |
| 4 | Run open-vocabulary detection and execute `eco_pick` |
| 5 | Align the head camera with the container and acquire an image |
| 6 | Infer the placement region with `eco_put_where_summary` |
| 7 | Execute container-aware placement with `eco_place_in` |

Grasping and placement each allow three retries. A dropped-object error fails only the current grasp attempt. The workflow exits normally when no new toy can be found.

## Run

```bash
cd python
python3 -m toy_storage.toy_storage_demo \
  --ws-url ws://10.10.10.11:9900/ \
  --max-rounds 1
```

Common options include `--area-name`, `--user-id`, `--direction`, `--pick-index`, `--search-pose-index`, `--max-rounds`, and `--connect-timeout-sec`. Set `--max-rounds 0` to continue until interrupted. Use `127.0.0.1` for onboard execution.
