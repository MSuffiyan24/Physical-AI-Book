# Data Model & Interfaces: VLA Module

**Feature**: 010-vla-robotics-content
**Date**: 2025-12-28

## Documentation Entities

| Filename | Title | Key Sections | Status |
|----------|-------|--------------|--------|
| `vla-overview.md` | VLA Fundamentals | ViT, LLM Backbones, Tokenization, Robotics datasets | New |
| `openvla-setup.md` | OpenVLA Integration | Docker, Model Weights, Quantization (bnb) | New |
| `inference-node.md` | ROS 2 Inference | Node structure, Topic mapping, Async callbacks | New |
| `sim-manipulation.md` | Isaac Sim Tasks | Scene setup, "Pick and Place" grounding | New |
| `prompt-engineering.md` | Robotic Prompting | Instruction tuning, Command structure | New |

## Technical Entities (Conceptual)

### 1. Action Tokenizer
- **Vocabulary Size**: 256 or 512 (Standard discretization).
- **Mapping**: Map VLA output tokens back to joint velocity/position targets.

### 2. Inference State
- **Image Buffer**: Last N frames for temporal context (if using Octo/RT-2 style).
- **Prompt State**: Currently active natural language instruction.

## ROS 2 Topic Interface

| Topic | Type | Description |
|-------|------|-------------|
| `/camera/image_raw` | `sensor_msgs/Image` | Visual input from simulation/hardware. |
| `/vla/task_prompt` | `std_msgs/String` | Natural language command (e.g. "Pick up red block"). |
| `/joint_commands` | `std_msgs/Float64MultiArray` | Predicted action outputs for robot controllers. |
