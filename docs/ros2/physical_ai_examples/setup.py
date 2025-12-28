import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'physical_ai_examples'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Suffiyan',
    maintainer_email='suffiyan@example.com',
    description='ROS 2 examples for Physical AI course',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'minimal_publisher = physical_ai_examples.minimal_publisher:main',
            'minimal_subscriber = physical_ai_examples.minimal_subscriber:main',
            'vla_planner = physical_ai_examples.vla_planner:main',
            'simple_action_server = physical_ai_examples.simple_action_server:main',
            'simple_action_client = physical_ai_examples.simple_action_client:main',
            'simple_service_server = physical_ai_examples.simple_service_server:main',
            'simple_service_client = physical_ai_examples.simple_service_client:main',
            'param_node = physical_ai_examples.param_node:main',
        ],
    },
)
