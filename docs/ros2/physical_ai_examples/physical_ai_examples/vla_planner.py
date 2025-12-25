import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json

class VLAPlanner(Node):
    """
    A mock VLA Planner node that interfaces with a (mock) LLM to plan robot actions.
    """
    def __init__(self):
        super().__init__('vla_planner')
        self.publisher_ = self.create_publisher(String, 'robot_plan', 10)
        self.subscription = self.create_subscription(
            String,
            'voice_command',
            self.voice_callback,
            10)
        self.get_logger().info('VLA Planner started. Waiting for voice commands...')

    def voice_callback(self, msg):
        self.get_logger().info(f'Received voice command: "{msg.data}"')
        plan = self.generate_llm_plan(msg.data)
        
        plan_msg = String()
        plan_msg.data = json.dumps(plan)
        self.publisher_.publish(plan_msg)
        self.get_logger().info(f'Published robot plan: {plan_msg.data}')

    def generate_llm_plan(self, command):
        # Mock LLM API call
        self.get_logger().info('Calling LLM for planning...')
        
        # Simple mock logic based on keywords
        if "pick up" in command.lower():
            return {"action": "grasp", "target": "object", "priority": "high"}
        elif "move" in command.lower():
            return {"action": "navigate", "target": "coordinates", "value": [1.0, 2.0]}
        
        return {"action": "wait", "reason": "unknown_command"}

def main(args=None):
    rclpy.init(args=args)
    vla_planner = VLAPlanner()
    rclpy.spin(vla_planner)
    vla_planner.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
