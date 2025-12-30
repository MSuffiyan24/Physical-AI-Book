import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray
import pinocchio as pin
import numpy as np

# Local import
from humanoid_manipulation.ik_solver import IKSolver

class ArmController(Node):
    def __init__(self):
        super().__init__('arm_controller')
        
        # Parameters
        self.declare_parameter('urdf_path', '')
        self.declare_parameter('arm_joint_id', 7) # Example ID for hand
        
        urdf_path = self.get_parameter('urdf_path').value
        self.joint_id = self.get_parameter('arm_joint_id').value
        
        # IK Solver
        if urdf_path:
            self.solver = IKSolver(urdf_path)
        else:
            self.get_logger().warn("URDF path not provided, solver not initialized")
            self.solver = None
            
        # State
        self.current_q = None
        
        # Subscribers
        self.target_sub = self.create_subscription(
            PoseStamped, '/arm/target_pose', self.target_callback, 10)
        self.state_sub = self.create_subscription(
            JointState, '/joint_states', self.state_callback, 10)
            
        # Publishers
        self.joint_pub = self.create_publisher(
            Float64MultiArray, '/joint_commands', 10)
            
        self.get_logger().info("Arm Controller Initialized")

    def state_callback(self, msg):
        # In a real setup, we would map msg.position to Pinocchio joint order
        self.current_q = np.array(msg.position)

    def target_callback(self, msg):
        if self.solver is None or self.current_q is None:
            return

        self.get_logger().info("New target pose received")
        
        # Convert geometry_msgs/Pose to pinocchio.SE3
        p = np.array([msg.pose.position.x, msg.pose.position.y, msg.pose.position.z])
        q_quat = np.array([msg.pose.orientation.x, msg.pose.orientation.y, 
                          msg.pose.orientation.z, msg.pose.orientation.w])
        target_se3 = pin.XYZQUATToSE3(np.concatenate([p, q_quat]))
        
        # Solve IK
        q_sol, success = self.solver.solve_ik(target_se3, self.joint_id, self.current_q)
        
        if success:
            self.get_logger().info("IK solution found!")
            self.execute_trajectory(q_sol)
        else:
            self.get_logger().error("IK failed to converge")

    def execute_trajectory(self, q_target):
        # Simplified: Publish target immediately (interpolation would go here)
        cmd = Float64MultiArray()
        cmd.data = q_target.tolist()
        self.joint_pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = ArmController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
