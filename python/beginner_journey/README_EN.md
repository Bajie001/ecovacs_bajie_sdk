[简体中文](README.md) | [English](README_EN.md)

# BAJIE Robot SDK: Beginner Learning Path

This Jupyter Notebook course introduces embodied AI development with BAJIE, progressing from environment setup to a complete perception-and-manipulation loop.

## Course Outline

| Notebook | Topic |
|:---|:---|
| `00` | BAJIE hardware, SDK architecture, and embodied AI concepts |
| `01` | Python environment setup and SDK installation |
| `02` | Establishing the first robot connection |
| `03` | Discovering APIs, request schemas, and response fields |
| `04` | Robot telemetry, operational state, and safety checks |
| `05` | Multi-camera image acquisition and visual understanding |
| `06` | Open-vocabulary object detection |
| `07` | Navigation and mobile-base control |
| `08` | Synchronous missions, asynchronous callbacks, and mission control |
| `09` | Minimal closed-loop pick-and-place task |
| `10` | Advanced task orchestration and demo walkthroughs |

## Setup

```bash
cd python/beginner_journey
bash install.sh
jupyter notebook
```

Work through the notebooks in numerical order. Before commanding motion, complete the safety checklist, undock the robot, clear the operating area, and keep the emergency stop accessible. Navigation exercises require a map; VLM-powered exercises require a configured API key.
