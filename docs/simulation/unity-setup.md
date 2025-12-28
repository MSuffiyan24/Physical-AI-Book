---
sidebar_position: 2
title: Unity Setup
---

# Unity Setup

Unity provides high-fidelity physics and rendering, making it ideal for training complex humanoid behaviors.

## Installing Unity Hub

1.  Download **Unity Hub** from the [official Unity website](https://unity.com/download).
2.  Install and log in with your Unity ID.

## Installing Unity Editor (2022.3 LTS)

We recommend using **Unity 2022.3 LTS** for maximum compatibility with the Robotics Hub packages.

1.  Open Unity Hub.
2.  Go to the **Installs** tab.
3.  Click **Install Editor**.
4.  Select **2022.3.x (LTS)** and click Install.

## Unity Robotics Hub Setup

The Unity Robotics Hub provides the tools needed to connect Unity with ROS 2.

1.  Open your Unity project.
2.  Open the **Package Manager** (`Window > Package Manager`).
3.  Click the **+** button and select **Add package from git URL...**.
4.  Enter `https://github.com/Unity-Technologies/Unity-Robotics-Hub.git?path=/com.unity.robotics.urdf-importer` to install the **URDF Importer**.
5.  Repeat for the **ROS-TCP-Connector**: `https://github.com/Unity-Technologies/ROS-TCP-Connector.git?path=/com.unity.robotics.ros-tcp-connector`.
