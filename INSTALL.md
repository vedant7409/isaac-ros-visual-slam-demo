# Installation Guide

## Prerequisites

- Ubuntu 24.04 (or compatible)
- NVIDIA GPU with CUDA support
- Docker installed
- ROS 2 Jazzy

## Quick Start with Isaac ROS Container

### 1. Clone Isaac ROS Common
```bash
cd ~/workspaces
git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_common.git
```

### 2. Set up Isaac ROS Development Environment
```bash
cd ~/workspaces
git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_visual_slam.git
```

### 3. Start Isaac ROS Container
```bash
cd ~/workspaces
isaac-ros activate
```

### 4. Clone This Project
```bash
cd /workspaces/isaac_ros-dev
git clone https://github.com/YOUR_USERNAME/isaac-ros-visual-slam-demo.git isaac_ros_visual_slam_demo
```

### 5. Install Dependencies
```bash
cd /workspaces/isaac_ros-dev
rosdep install -i --from-paths isaac_ros_visual_slam_demo --rosdistro jazzy -y
```

### 6. Build
```bash
cd /workspaces/isaac_ros-dev
colcon build --packages-select isaac_ros_visual_slam_demo
source install/setup.bash
```

## Verification
```bash
cd /workspaces/isaac_ros-dev/isaac_ros_visual_slam_demo
./run_demo.sh
```

You should see the project structure and configuration displayed.

## Troubleshooting

### Build Failures
- Ensure all dependencies are installed
- Check CUDA installation
- Verify GPU drivers

### Runtime Issues
- Confirm camera is connected (if using hardware)
- Check topic names match configuration
- Verify TF frames are published

