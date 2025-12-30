# Force & Impedance Control

Compliant interaction is critical for humanoid robots operating in human environments. This module implements **Task-space Impedance Control**.

## Theory: Mass-Spring-Damper
The robot's end-effector is modeled as a virtual mass-spring-damper system connected to a target pose.
- **Stiffness (K)**: Controls how "hard" the robot resists deviations from the target.
- **Damping (D)**: Prevents oscillations and ensures smooth contact.

## Force Controller Node

The `force_controller` node calculates the necessary joint torques to achieve the desired Cartesian impedance.

### ROS 2 Interface
- **Subscription**: `/arm/stiffness` (`std_msgs/Float64`)
- **Subscription**: `/arm/force_feedback` (`geometry_msgs/WrenchStamped`)
- **Parameter**: `stiffness`, `damping`

## Compliance Tuning
1.  **Low Stiffness**: Useful for safety and manual guidance.
2.  **High Stiffness**: Necessary for precise tasks like button pushing.

### Contact Stability
The controller monitors force feedback from the simulator's force/torque sensors to ensure that contact is maintained without instability or bouncing.
