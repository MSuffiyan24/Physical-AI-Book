# VLA Fundamentals

Vision-Language-Action (VLA) models represent a paradigm shift in robotics, moving from task-specific controllers to general-purpose "Physical AI" brains.

## Prerequisites

Before starting this module, you should have a solid understanding of:
- **ROS 2 Basics**: Topics, Publishers, and Subscribers.
- **Deep Learning**: Basic understanding of Transformers and Vision Encoders.
- **Python**: Proficiency in PyTorch or similar ML frameworks.

## Architecture Overview

Modern VLA models (like **OpenVLA**, **Octo**, and **RT-2**) typically share a common architectural backbone consisting of three main components:

1.  **Vision Transformer (ViT)**: Processes raw pixel data from robot cameras into visual tokens.
2.  **Large Language Model (LLM)**: Acts as the "reasoning engine," processing natural language instructions and visual tokens.
3.  **Action Head/Tokenization**: Converts the LLM's output tokens into physical robot actions (joint velocities, end-effector poses).

### Vision-Language Integration
VLA models use a **Pre-trained Vision-Language Model (VLM)** as a base. For example, OpenVLA is built on top of **Prismatic VLM**, which combines a SigLIP vision encoder with a Vicuna LLM.

### Action Tokenization
Unlike standard LLMs that predict the next word, VLAs are fine-tuned to predict **Action Tokens**. These tokens represent discretized values for the robot's degrees of freedom (DoF).
- **Vocabulary**: Actions are typically discretized into 256 or 512 bins per dimension.
- **Inference**: The model outputs a sequence of tokens that are de-tokenized back into continuous control signals.

## Robotics Datasets

VLA models are trained on massive, heterogeneous datasets to achieve zero-shot generalization.

- **RT-X (Open X-Embodiment)**: A collaborative dataset containing 1M+ trajectories from 22 different robot platforms.
- **BridgeData**: Focused on kitchen manipulation tasks.
- **DROID**: A large-scale dataset for general-purpose robot manipulation.

By training on diverse data, these models learn to understand commands like "pick up the object on the left" even on robots they have never seen before.