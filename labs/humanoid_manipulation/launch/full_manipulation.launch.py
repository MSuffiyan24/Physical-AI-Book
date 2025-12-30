from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='humanoid_manipulation',
            executable='arm_controller',
            name='arm_controller',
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
        ),
        Node(
            package='humanoid_manipulation',
            executable='pick_and_place',
            name='pick_and_place',
        )
    ])
