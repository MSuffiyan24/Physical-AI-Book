# Fine-Tuning & Synthetic Data

While pre-trained VLA models are powerful, fine-tuning is often necessary to adapt them to specific robot kinematics or niche environments.

## Dataset Generation

To fine-tune a model like OpenVLA or Octo, you need a dataset of **(Image, Natural Language, Action)** triplets.

### Synthetic Data in Isaac Sim
You can use simulation to generate thousands of training examples automatically:
1.  **Scripted Rollouts**: Use a traditional motion planner (like MoveIt 2 or RMPflow) to perform a task.
2.  **Randomization**: Vary the object positions, lighting, and textures.
3.  **Data Capture**: Save the camera frames and the resulting joint velocities at each timestep.

## Fine-Tuning Process

We recommend using **LoRA (Low-Rank Adaptation)** for fine-tuning, as it significantly reduces hardware requirements.

### Hardware Requirements
- **VRAM**: 24GB (RTX 3090/4090) for 7B models with LoRA.
- **Storage**: ~100GB for dataset and checkpoints.

### Hyperparameters
| Parameter | Value |
|-----------|-------|
| Learning Rate | 1e-4 |
| Batch Size | 8 |
| LoRA Rank | 32 |
| Epochs | 5-10 |

## Dataset Format (RLDS)
Most VLA training pipelines use the **RLDS (Reinforcement Learning Datasets)** format.
- `observation`: Image from camera.
- `instruction`: "Pick up the red cube."
- `action`: Delta-joint positions or velocities.

### Tools
Use the `env-logger` or `tf_ds` libraries to convert your raw ROS 2 bags or Isaac Sim captures into RLDS format.