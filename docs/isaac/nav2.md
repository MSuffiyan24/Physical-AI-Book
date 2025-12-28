---
sidebar_position: 7
title: Nav2 Lab
---

# Nav2 (Navigation 2)

The spiritual successor to the ROS Navigation Stack.

## Capabilities

- Path Planning
- Obstacle Avoidance
- Behavior Trees

## Hands-on Lab: Configuring Nav2 for a Differential Drive Robot

**Goal**: Configure the core Nav2 parameters to enable autonomous navigation for a standard differential drive mobile base.

### Prerequisites

- [ ] ROS 2 Humble/Iron
- [ ] Nav2 packages installed (`ros-humble-navigation2`, `ros-humble-nav2-bringup`)
- [ ] A URDF of a differential drive robot (e.g., TurtleBot3)

### Steps

1.  **Create the Parameter File**:
    Create `nav2_params.yaml` defining the costmap and planner configurations.

    ```yaml
    amcl:
      ros__parameters:
        use_sim_time: True
        alpha1: 0.2
        alpha2: 0.2
        base_frame_id: "base_link"
        scan_topic: "scan"

    bt_navigator:
      ros__parameters:
        use_sim_time: True
        global_frame: "map"
        robot_base_frame: "base_link"
        odom_topic: "odom"
        default_nav_through_poses_bt_xml: "{path}/navigate_through_poses_w_replanning_and_recovery.xml"
        goal_blackboard_id: "goal"

    controller_server:
      ros__parameters:
        use_sim_time: True
        controller_frequency: 20.0
        min_x_velocity_threshold: 0.001
        min_y_velocity_threshold: 0.5
        min_theta_velocity_threshold: 0.001
        controller_plugins: ["FollowPath"]

        FollowPath:
          plugin: "dwb_core::DWBLocalPlanner"
          debug_trajectory_details: True
          min_vel_x: 0.0
          min_vel_y: 0.0
          max_vel_x: 0.26
          max_vel_theta: 1.0
          vx_samples: 20
          vy_samples: 5
          vtheta_samples: 20
    ```

2.  **Launch Nav2**: Run the bringup launch file pointing to your new parameters.
    ```bash
    ros2 launch nav2_bringup bringup_launch.py params_file:=/path/to/nav2_params.yaml
    ```
3.  **Set Initial Pose**: In RViz, use the "2D Pose Estimate" tool to align the robot with the map.
4.  **Navigate**: Use "2D Nav Goal" to send the robot to a destination.

### Challenge

The default `max_vel_x` is set to 0.26 m/s. Try increasing it to 0.5 m/s and observe if the robot creates safe trajectories around tight corners. If it collides, adjust the `inflation_radius` in the local costmap parameters (not shown above, add it!).

### Expected Outcome

- The Nav2 stack should start without errors.
- The robot should successfully plan a global path (green line) and follow it using the local planner (blue/red trajectory) to reach the goal.