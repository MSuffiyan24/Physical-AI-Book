// @ts-check

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.

 @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */
const sidebars = {
  tutorialSidebar: [
    'intro',
    'hardware',
    {
      type: 'category',
      label: 'ROS 2 Fundamentals',
      items: [
        'ros2/overview',
        'ros2/nodes-topics-services',
        'ros2/actions',
        'ros2/parameters',
        'ros2/launch',
        'ros2/urdf-tf2',
        'ros2/urdf-humanoids',
        'ros2/ros2-control',
        'ros2/nav2-overview',
      ],
    },
    {
      type: 'category',
      label: 'Simulation',
      items: [
        'simulation/overview',
        'simulation/gazebo',
        'simulation/unity-setup',
        'simulation/unity-bridge',
        'simulation/sensors-sim',
        'simulation/troubleshooting',
      ],
    },
    {
      type: 'category',
      label: 'NVIDIA Isaac',
      items: [
        'isaac/isaac-sim-setup',
        'isaac/isaac-ros-docker',
        'isaac/ros2-bridge',
        'isaac/humanoid-import',
        'isaac/perception-gems',
        'isaac/nav2',
        'isaac/synthetic-data',
      ],
    },
    {
      type: 'category',
      label: 'Vision-Language-Action (VLA)',
      items: [
        'vla/overview',
        'vla/vla-overview',
        'vla/openvla-setup',
        'vla/inference-node',
        'vla/sim-manipulation',
        'vla/prompt-engineering',
        'vla/llm-planning',
        'vla/voice-to-action',
        'vla/fine-tuning',
      ],
    },
    {
      type: 'category',
      label: 'Humanoid Robotics',
      items: [
        'humanoids/manipulation-overview',
        'humanoids/humanoid-kinematics',
        'humanoids/balance-zmp',
        'humanoids/bipedal-locomotion',
        'humanoids/locomotion',
        'humanoids/torque-control',
        'humanoids/wbc-control',
        'humanoids/manipulation',
        'humanoids/ik-arm-control',
        'humanoids/grasping-hand-control',
        'humanoids/force-impedance-control',
        'humanoids/simulation-integration',
        'humanoids/hri',
      ],
    },
    'hackathon-demo',
    'capstone',
  ],
};

export default sidebars;
