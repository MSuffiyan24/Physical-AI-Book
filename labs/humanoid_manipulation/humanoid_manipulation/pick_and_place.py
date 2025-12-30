import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import Int8
import time

class PickAndPlace(Node):
    def __init__(self):
        super().__init__('pick_and_place')
        
        self.arm_pub = self.create_publisher(PoseStamped, '/arm/target_pose', 10)
        self.hand_pub = self.create_publisher(Int8, '/hand/grasp_command', 10)
        
        self.get_logger().info("Pick and Place Node Initialized")
        
    def execute_sequence(self):
        # 1. Reach
        self.get_logger().info("Step 1: Reaching...")
        # ... publish pose ...
        time.sleep(5)
        
        # 2. Grasp
        self.get_logger().info("Step 2: Grasping...")
        self.hand_pub.publish(Int8(data=1))
        time.sleep(2)
        
        # 3. Lift
        self.get_logger().info("Step 3: Lifting...")
        # ... publish pose ...
        time.sleep(3)
        
        # 4. Place
        self.get_logger().info("Step 4: Placing...")
        self.hand_pub.publish(Int8(data=0))
        
def main(args=None):
    rclpy.init(args=args)
    node = PickAndPlace()
    # node.execute_sequence()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
