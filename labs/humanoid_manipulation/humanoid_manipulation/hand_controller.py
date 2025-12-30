import rclpy
from rclpy.node import Node
from std_msgs.msg import Int8, Float64MultiArray

# Local import
from humanoid_manipulation.grasp_manager import GraspManager

class HandController(Node):
    def __init__(self):
        super().__init__('hand_controller')
        
        self.manager = GraspManager()
        
        # Subscribers
        self.command_sub = self.create_subscription(
            Int8, '/hand/grasp_command', self.command_callback, 10)
            
        # Publishers
        self.joint_pub = self.create_publisher(
            Float64MultiArray, '/hand/joint_commands', 10)
            
        self.get_logger().info("Hand Controller Initialized")

    def command_callback(self, msg):
        self.get_logger().info(f"Received grasp command: {msg.data}")
        targets = self.manager.get_joint_targets(msg.data)
        
        cmd = Float64MultiArray()
        cmd.data = targets
        self.joint_pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = HandController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
