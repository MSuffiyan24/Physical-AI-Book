---
sidebar_position: 4
title: Sensor Simulation
---

# Sensor Simulation

Simulating sensors like Lidar and Cameras is essential for testing perception and planning algorithms.

## Sensors in Gazebo

Gazebo uses **Plugins** to simulate sensors. These are defined in the URDF/SDF file.

### Lidar (GPU Lidar)
```xml
<sensor name='gpu_lidar' type='gpu_lidar'>
  <topic>scan</topic>
  <update_rate>10</update_rate>
  <lidar>
    <scan>
      <horizontal>
        <samples>640</samples>
        <resolution>1</resolution>
        <min_angle>-3.14159</min_angle>
        <max_angle>3.14159</max_angle>
      </horizontal>
    </scan>
  </lidar>
</sensor>
```

### Camera
```xml
<sensor name='camera' type='camera'>
  <topic>camera/image_raw</topic>
  <update_rate>30</update_rate>
</sensor>
```

## Sensors in Unity

In Unity, sensors are implemented using C# scripts that interface with the `ROSConnection`.

### Lidar
Use the **LaserScanSensor** component provided by the Unity Robotics Hub samples. It performs raycasting and packages the results into a `sensor_msgs/msg/LaserScan` message.

### Camera
Attach a camera to your robot and use an **ImagePublisher** script. This captures the camera's render texture and publishes it as a `sensor_msgs/msg/Image`.

## Verifying Sensor Data

In ROS 2, you can verify that simulation data is being published using:

```bash
ros2 topic echo /scan
ros2 run rqt_image_view rqt_image_view
```
