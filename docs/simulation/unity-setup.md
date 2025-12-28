---
sidebar_position: 2
title: Unity Setup
---

# Unity Setup

While Gazebo is excellent for standard ROS 2 tasks, **Unity** provides the high-fidelity physics and photo-realistic rendering required for advanced Humanoid Robotics and Reinforcement Learning (RL).

## Installation

### 1. Unity Hub
1.  Download **Unity Hub** from the [official Unity website](https://unity.com/download).
2.  Install and log in with your Unity ID.

### 2. Unity Editor (2022.3 LTS)
We recommend using **Unity 2022.3 LTS** for maximum stability with the Robotics Hub tools.

1.  Open Unity Hub.
2.  Go to the **Installs** tab.
3.  Click **Install Editor**.
4.  Select **2022.3.x (LTS)** and click Install.

## Unity Robotics Hub Setup

The Unity Robotics Hub provides the essential packages to bridge Unity with ROS 2.

### Installing Packages
1.  Open your Unity project.
2.  Open the **Package Manager** (`Window > Package Manager`).
3.  Click the **+** button and select **Add package from git URL...**.
4.  Enter the following URLs one by one:
    - **URDF Importer**: `https://github.com/Unity-Technologies/Unity-Robotics-Hub.git?path=/com.unity.robotics.urdf-importer`
    - **ROS-TCP-Connector**: `https://github.com/Unity-Technologies/ROS-TCP-Connector.git?path=/com.unity.robotics.ros-tcp-connector`

## Importing a URDF

Once the URDF Importer is installed, you can import your robot model:

1.  Right-click in the **Project** window.
2.  Select **Import Robot from URDF**.
3.  Navigate to your `.urdf` file.
4.  The importer will automatically create a GameObject hierarchy with **Articulation Bodies** for each link and joint.
