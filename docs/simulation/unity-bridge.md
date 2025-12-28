---
sidebar_position: 3
title: ROS-Unity Bridge
---

# ROS-Unity Bridge

To connect ROS 2 and Unity, we use the **ROS-TCP-Connector** architecture. This involves a `ros_tcp_endpoint` node in ROS 2 and a `ROSConnection` component in Unity.

## ROS 2 Setup (TCP Endpoint)

Install the endpoint package:
```bash
sudo apt-get install ros-${ROS_DISTRO}-ros-tcp-endpoint
```

Start the endpoint node:
```bash
ros2 run ros_tcp_endpoint default_server_endpoint --ros-args -p ROS_IP:=0.0.0.0
```
Setting `ROS_IP` to `0.0.0.0` allows the node to listen on all network interfaces, which is critical for WSL2 users.

## Unity Setup (Connector Config)

1.  In the Unity Editor, go to **Robotics > ROS Settings**.
2.  Set the **ROS IP Address** to the IP of your ROS 2 machine (see Networking section below).
3.  Ensure the **ROS Port** is set to `10000`.

## WSL2 Networking

If you are running ROS 2 in WSL2 and Unity on Windows, you must use the WSL2 IP address.

1.  In WSL2, find your IP: `hostname -I`.
2.  Use this IP in Unity's **ROS Settings**.
3.  Ensure Windows Firewall allows inbound connections on port `10000`.
