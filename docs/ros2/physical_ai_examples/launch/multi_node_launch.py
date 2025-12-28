from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='physical_ai_examples',
            executable='simple_service_server',
            name='my_service_server'
        ),
        Node(
            package='physical_ai_examples',
            executable='param_node',
            name='my_param_node',
            output='screen',
            parameters=[
                {'my_str_param': 'Launched via Launch File'},
                {'my_int_param': 42}
            ]
        )
    ])
