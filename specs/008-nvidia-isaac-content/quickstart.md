# Quickstart: NVIDIA Isaac Module

**Feature**: 008-nvidia-isaac-content

## Environment Verification

1. **Verify NVIDIA Driver & CUDA**:
   ```bash
   nvidia-smi
   nvcc --version
   ```

2. **Launch Isaac Sim**:
   - Open **Omniverse Launcher**.
   - Navigate to **Library** -> **Isaac Sim**.
   - Click **Launch**.

3. **Verify Isaac ROS Docker**:
   ```bash
   # Clone the repo if not already present
   git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common.git
   cd isaac_ros_common
   # Start the dev container
   ./scripts/run_dev.sh
   ```

## Test Scenario: Simple Robot Spawn

1. In Isaac Sim, go to `Create` -> `Isaac` -> `Robots` -> `Humanoid`.
2. Open a terminal inside the Docker container.
3. Verify ROS 2 topics:
   ```bash
   ros2 topic list
   ```
   (Should see `/tf` and `/joint_states` if bridge is active).
