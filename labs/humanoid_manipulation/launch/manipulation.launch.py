import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='humanoid_manipulation',
            executable='arm_controller',
            name='arm_controller',
            parameters=[{'robot_model': 'unitree_h1'}]
        ),
        Node(
            package='humanoid_manipulation',
            executable='hand_controller',
            name='hand_controller',
        ),
        Node(
            package='humanoid_manipulation',
            executable='force_controller',
            name='force_controller',
        )
    ])
