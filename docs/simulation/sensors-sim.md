---
sidebar_position: 4
title: Sensor Simulation
---

# Sensor Simulation

Simulating sensors is vital for testing perception algorithms. Both Gazebo and Unity provide ways to simulate Lidar, Cameras, and IMUs.

## Sensors in Gazebo

Gazebo uses **Plugins** to simulate sensors. These are usually added directly to your URDF/SDF.

### Example: Lidar Plugin
```xml
<gazebo reference="lidar_link">
  <sensor name="lidar" type="gpu_lidar">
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
</gazebo>
```

## Sensors in Unity

In Unity, sensors are typically implemented as C# scripts that raycast or capture camera renders and publish them via the `ROSConnection`.

### Example: LaserScan Sensor
You can use the **LaserScanSensor** script provided in the Unity Robotics Hub samples. It uses Unity's high-performance `RaycastCommand` to simulate Lidar beams.

## Verifying Sensor Data

Once your simulation is running and bridged, you can verify the data in ROS 2:

### Echo the Topic
```bash
ros2 topic echo /scan
```

### Visualize in RViz
1.  Open RViz: `ros2 run rviz2 rviz2`.
2.  Add a **LaserScan** or **Image** display.
3.  Set the **Fixed Frame** to `base_link` or `camera_link`.
