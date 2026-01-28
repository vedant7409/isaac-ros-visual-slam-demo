#!/bin/bash

# Isaac ROS Visual SLAM Demo Runner
# This script demonstrates Visual SLAM capabilities

set -e

echo "========================================="
echo "  Isaac ROS Visual SLAM Demo"
echo "========================================="
echo ""

# Source workspace
source /workspaces/isaac_ros-dev/install/setup.bash

echo "Project Structure:"
tree -L 2 -I '__pycache__|build|install|log' /workspaces/isaac_ros-dev/isaac_ros_visual_slam_demo/

echo ""
echo "========================================="
echo "Available Demo Modes:"
echo "========================================="
echo "1. Simulation Mode (Coming soon)"
echo "2. RealSense Camera Mode"  
echo "3. Rosbag Playback Mode"
echo ""
echo "For this demo, we'll show the project structure"
echo "and configuration."
echo ""

# Show key configuration
echo "Key Parameters (config/visual_slam_params.yaml):"
echo "----------------------------------------"
cat config/visual_slam_params.yaml | grep -v "^#" | grep -v "^$"

echo ""
echo "========================================="
echo "Next Steps:"
echo "========================================="
echo "1. Connect a RealSense camera, or"
echo "2. Set up simulation environment, or"
echo "3. Use proper ROS2 stereo rosbag"
echo ""
echo "Launch command:"
echo "  ros2 launch isaac_ros_visual_slam_demo visual_slam_with_rviz.launch.py"
echo ""

