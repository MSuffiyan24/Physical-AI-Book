---
sidebar_position: 3
title: ROS-Unity Bridge
---

# ROS-Unity Bridge

Connecting Unity to ROS 2 requires a TCP-based bridge. This involves two components: the **ROS-TCP-Endpoint** (ROS 2 side) and the **ROS-TCP-Connector** (Unity side).

## ROS 2 Side (TCP Endpoint)

The endpoint acts as a server that listens for incoming TCP connections from Unity and converts them to standard ROS 2 messages.

### Installation
```bash
sudo apt-get update
sudo apt-get install ros-${ROS_DISTRO}-ros-tcp-endpoint
```

### Starting the Endpoint
```bash
ros2 run ros_tcp_endpoint default_server_endpoint --ros-args -p ROS_IP:=0.0.0.0
```
**Important**: Setting `ROS_IP` to `0.0.0.0` tells the endpoint to listen on all available network interfaces.

## Unity Side (TCP Connector)

The connector allows your scripts to publish and subscribe to ROS 2 topics via the TCP link.

1.  In your Unity Scene, create a new GameObject called `ROSConnection`.
2.  Add the **ROS Connection** component.
3.  In the inspector, set the **ROS IP Address** to the IP of your ROS 2 machine.
4.  Ensure the **ROS Port** is set to `10000` (default).

## WSL2 Networking

If you are running ROS 2 inside WSL2 and Unity on your Windows host, you must use the WSL2 instance's IP.

1.  In WSL2, find your IP: `hostname -I`.
2.  Use this IP in Unity's **ROS Settings**.
3.  Note: Every time you restart WSL2, this IP may change.
