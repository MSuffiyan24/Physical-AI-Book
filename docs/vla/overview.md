---
sidebar_position: 1
title: Overview
---

# Vision-Language-Action (VLA)

Vision-Language-Action (VLA) models represent the cutting edge of **Embodied AI**. Unlike traditional robotics pipelines that separate perception, planning, and control, VLAs provide a unified end-to-end transformer architecture that maps visual observations and natural language instructions directly to robotic actions.

## Architecture: ViT + LLM

Modern VLAs (like OpenVLA or RT-2) leverage the power of pre-trained Vision-Language Models (VLMs).

### 1. Vision Transformer (ViT)
The vision encoder (e.g., SigLIP or CLIP) processes the raw RGB input from the robot's camera. It breaks the image into patches and converts them into **Visual Tokens**. These tokens capture the spatial relationships and object features in the scene.

### 2. Large Language Model (LLM) Backbone
The LLM (e.g., Vicuna or Llama) acts as the reasoning engine. It receives two types of input:
-   **Text Tokens**: The natural language command (e.g., "Pick up the red block").
-   **Visual Tokens**: The features extracted by the ViT.

The LLM processes these tokens through multiple self-attention layers to understand the context and the required action.

### 3. Action Tokenization
Crucially, these models are fine-tuned to predict **Action Tokens**. Instead of predicting the next word in a sentence, the model predicts discretized values for the robot's joints or end-effector velocities.

## Practical Inference Example

To run inference on a VLA model within a ROS 2 system, we typically use a Python node that wraps the model weights. This requires processing standard [ROS 2 Image messages](../ros2/nodes-topics-services.md).

```python
# Conceptual VLA Inference Loop
import torch
from transformers import AutoModelForVision2Seq

# 1. Load the model (quantized for efficiency)
model = AutoModelForVision2Seq.from_pretrained("openvla/openvla-7b", load_in_4bit=True)

# 2. Prepare inputs
prompt = "Pick up the yellow banana."
image = get_latest_ros_image() # From sensor_msgs/Image

# 3. Generate action
inputs = processor(text=prompt, images=image, return_tensors="pt")
action_tokens = model.generate(**inputs, max_new_tokens=64)

# 4. Decode and publish
joint_velocities = processor.decode_actions(action_tokens)
publish_to_joint_controller(joint_velocities)
```

## Why VLA?

The primary advantage of VLA models is **Zero-Shot Generalization**. Because they are trained on massive datasets (like RT-X), they can often perform tasks they haven't been specifically programmed for, such as "move the object that doesn't belong," by leveraging the semantic knowledge embedded in the LLM.

---
**Next Step**: [VLA Architecture Deep Dive](./vla-overview.md)
