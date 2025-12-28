---
sidebar_position: 6
title: Synthetic Data
---

# Synthetic Data Generation with Omniverse Replicator

Omniverse Replicator is a highly extensible framework that allows you to generate high-quality synthetic datasets for training computer vision models.

## 1. Introduction to Replicator Python API

Replicator is accessed via a Python API that allows you to define "Randomizers" and "Annotators".

### Basic Script Structure
```python
import omni.replicator.core as rep

with rep.new_layer():
    # 1. Define Assets
    camera = rep.create.camera(position=(0, 5, 0))
    robot = rep.create.from_usd("/World/Humanoid.usd")
    
    # 2. Define Randomization Logic
    with rep.trigger.on_frame(num_frames=100):
        with robot:
            rep.modify.pose(
                position=rep.distribution.uniform((-1, 0, -1), (1, 0, 1)),
                rotation=rep.distribution.uniform((0, 0, 0), (0, 360, 0))
            )
```

## 2. Randomization Patterns

To create robust AI models, you must randomize the simulation environment to cover various real-world scenarios.

-   **Pose Randomization**: Varing the robot's joint positions and overall location.
-   **Lighting Randomization**: Changing the intensity, color, and direction of light sources.
-   **Texture Randomization**: Swapping textures on the floor and walls to prevent the model from over-fitting to a specific room.

## 3. Dataset Labeling & Annotators

Replicator automatically generates labels (ground truth) for every rendered frame.

### Available Annotators
-   **RGB**: The standard camera image.
-   **BoundingBox2D/3D**: Used for object detection.
-   **Semantic Segmentation**: Labeled pixel maps for identifying different parts of the robot or environment.
-   **Depth**: Pixel-wise distance from the camera.

### Running the Generation
Execute your replicator script using the Isaac Sim Python interpreter:
```bash
./python.sh path/to/your_replicator_script.py
```
Labeled images and JSON metadata will be saved to the specified output directory.
