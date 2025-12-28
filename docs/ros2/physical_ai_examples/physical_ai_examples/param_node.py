import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import ParameterDescriptor


class ParameterNode(Node):

    def __init__(self):
        super().__init__('parameter_node')
        
        my_str_descriptor = ParameterDescriptor(description='A string parameter')
        self.declare_parameter('my_str_param', 'Hello', my_str_descriptor)
        
        my_int_descriptor = ParameterDescriptor(description='An integer parameter')
        self.declare_parameter('my_int_param', 10, my_int_descriptor)

        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        my_str_param = self.get_parameter('my_str_param').get_parameter_value().string_value
        my_int_param = self.get_parameter('my_int_param').get_parameter_value().integer_value

        self.get_logger().info(f'Params: my_str_param="{my_str_param}", my_int_param={my_int_param}')


def main(args=None):
    rclpy.init(args=args)

    node = ParameterNode()

    rclpy.spin(node)
    
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
