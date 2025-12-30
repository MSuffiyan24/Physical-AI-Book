# ROS 2 Inference

The VLA Inference Node serves as the bridge between high-level vision-language models and the low-level robot control system.

## Node Structure

The `vla_inference_node` is designed to be asynchronous, processing the latest camera frame whenever the inference engine is available.

### Subscriptions
- `/camera/image_raw` (`sensor_msgs/Image`): The visual input stream.
- `/vla/task_prompt` (`std_msgs/String`): Natural language instructions.

### Publishers
- `/joint_commands` (`std_msgs/Float64MultiArray`): The predicted joint targets.

## Topic Mapping

| Source | Topic | Message Type |
|--------|-------|--------------|
| Simulator | `/camera/image_raw` | `sensor_msgs/Image` |
| User Interface | `/vla/task_prompt` | `std_msgs/String` |
| VLA Node | `/joint_commands` | `std_msgs/Float64MultiArray` |

## Usage

1. **Launch the Node**:
   ```bash
   ros2 run physical_ai_vla vla_inference_node --ros-args -p quantization:=4bit
   ```

2. **Monitor Performance**:
   The node logs inference latency to the console. Ensure it stays below **800ms** for stable control.

## Async Inference Strategy
To prevent blocking the ROS executor, the inference process runs in a dedicated loop or timer, separate from the message callbacks. This ensures that camera frames are not dropped and the node remains responsive to new task prompts.