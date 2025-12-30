import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String, Float64MultiArray
from cv_bridge import CvBridge
import torch
import time

# Local utility
from scripts.vla_loader import load_vla_model

class VLAInferenceNode(Node):
    def __init__(self):
        super().__init__('vla_inference_node')
        
        # Parameters
        self.declare_parameter('model_id', 'openvla/openvla-7b')
        self.declare_parameter('quantization', '4bit')
        
        model_id = self.get_parameter('model_id').value
        quantization = self.get_parameter('quantization').value
        
        # Load Model
        self.model, self.processor = load_vla_model(model_id, quantization)
        self.bridge = CvBridge()
        
        # State
        self.current_image = None
        self.current_prompt = "Pick up the red cube." # Default
        
        # Subscriptions
        self.image_sub = self.create_subscription(
            Image, '/camera/image_raw', self.image_callback, 10)
        self.prompt_sub = self.create_subscription(
            String, '/vla/task_prompt', self.prompt_callback, 10)
            
        # Publishers
        self.action_pub = self.create_publisher(
            Float64MultiArray, '/joint_commands', 10)
            
        # Timer for inference loop (Async behavior)
        self.timer = self.create_timer(0.1, self.inference_loop)
        
        self.get_logger().info("VLA Inference Node Initialized")

    def image_callback(self, msg):
        self.current_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='rgb8')

    def prompt_callback(self, msg):
        self.current_prompt = msg.data
        self.get_logger().info(f"New task prompt received: {self.current_prompt}")

    def inference_loop(self):
        if self.current_image is None:
            return

        start_time = time.time()
        
        # Pre-process
        inputs = self.processor(text=self.current_prompt, images=self.current_image, return_tensors="pt").to("cuda")
        
        # Generate Action Tokens
        with torch.no_grad():
            generated_ids = self.model.generate(**inputs, max_new_tokens=64)
        
        # De-tokenize actions (Conceptual - depends on specific VLA implementation)
        # For OpenVLA, this involves mapping tokens back to joint values
        # action = self.processor.decode_actions(generated_ids) 
        
        latency = (time.time() - start_time) * 1000
        self.get_logger().info(f"Inference completed in: {latency:.2f}ms")
        
        # Mock action for demonstration
        action_msg = Float64MultiArray()
        action_msg.data = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0] # 7-DoF
        self.action_pub.publish(action_msg)

def main(args=None):
    rclpy.init(args=args)
    node = VLAInferenceNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
