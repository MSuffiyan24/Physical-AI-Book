# Quickstart: VLA Module

**Feature**: 010-vla-robotics-content

## Environment Verification

1. **Verify GPU Access**:
   ```bash
   nvidia-smi
   ```

2. **Test Docker Container**:
   ```bash
   # Launch the VLA dev container
   ./scripts/run_vla_container.sh
   # Inside container
   python3 -c "import torch; print(torch.cuda.is_available())"
   ```

## Running the Inference Node

1. **Start the Simulator**:
   Launch Isaac Sim with the "Red Cube" scene.

2. **Launch the VLA Node**:
   ```bash
   ros2 run physical_ai_vla vla_inference_node --ros-args -p model_path:=/models/openvla-7b
   ```

3. **Send a Command**:
   ```bash
   ros2 topic pub --once /vla/task_prompt std_msgs/String "{data: 'Pick up the red cube'}"
   ```

## Benchmarking Latency
Monitor the node terminal output for "Inference completed in: XXXms". Target is < 800ms.
