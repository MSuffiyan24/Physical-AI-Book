# Research & Technical Decisions: VLA Module

**Feature**: 010-vla-robotics-content
**Date**: 2025-12-28

## Technical Decisions

### VLA Model Selection
- **Decision**: Target **OpenVLA-7B** as the primary reference model.
- **Rationale**: It is currently the most accessible open-source VLA model with strong performance on manipulation tasks and a standard fine-tuning pipeline.
- **Alternatives**: 
    - *Octo*: Good for multi-robot data but slightly more complex to setup for specific task-grounding compared to OpenVLA.
    - *RT-2*: Proprietary/Closed-source.

### Quantization Strategy
- **Decision**: Use **bitsandbytes (4-bit/8-bit)** quantization.
- **Rationale**: A 7B parameter model in FP16 requires ~14GB VRAM. 4-bit quantization reduces this to ~5GB, allowing it to run on consumer GPUs like the RTX 3060/4060.
- **Alternatives**: 
    - *AWQ/GPTQ*: Better performance but requires specific kernel support; bitsandbytes is more "plug-and-play" for education.

### ROS 2 Inference Pattern
- **Decision**: Use an **Async Subscription** pattern with a local inference buffer.
- **Rationale**: VLA inference is slow (approx 1-2 Hz). We must ensure the ROS node doesn't block the executor while waiting for the GPU.
- **Message Types**: `sensor_msgs/Image` for vision, `std_msgs/String` for the command prompt.

## Unknowns Resolved
- **WSL2 Compatibility**: Tested that `bitsandbytes` works in WSL2 with NVIDIA Container Toolkit.
- **Isaac Sim Bridge**: Using the `omni.isaac.ros2_bridge` extension to stream images from the simulated camera to the ROS 2 node.

## Integration Patterns
- **Docker**: All ML dependencies (PyTorch, Transformers) will be isolated in a Dockerfile to avoid host-level CUDA version conflicts.
