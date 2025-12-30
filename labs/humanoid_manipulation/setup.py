from setuptools import find_packages, setup

package_name = 'humanoid_manipulation'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Suffiyan',
    maintainer_email='suffiyan@example.com',
    description='Humanoid Manipulation module for ROS 2 and Isaac Sim',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'arm_controller = humanoid_manipulation.arm_controller:main',
            'hand_controller = humanoid_manipulation.hand_controller:main',
            'force_controller = humanoid_manipulation.force_controller:main',
        ],
    },
)
