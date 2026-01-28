# Quick Start Guide

## 5-Minute Setup

### 1. Prerequisites Check
```bash
# Verify you're in Isaac ROS container
echo $ROS_DISTRO  # Should show: jazzy
nvidia-smi        # Should show GPU info
```

### 2. Clone & Build
```bash
cd /workspaces/isaac_ros-dev
git clone <YOUR_REPO_URL> isaac_ros_visual_slam_demo
colcon build --packages-select isaac_ros_visual_slam_demo
source install/setup.bash
```

### 3. Run Demo
```bash
cd isaac_ros_visual_slam_demo
./run_demo.sh
```

## Next Steps

- Review [INSTALL.md](INSTALL.md) for detailed setup
- Check [ARCHITECTURE.md](docs/ARCHITECTURE.md) for system design
- See [README.md](README.md) for full documentation

## Common Commands
```bash
# List available launch files
ros2 launch isaac_ros_visual_slam_demo <TAB><TAB>

# Check installed packages
ros2 pkg list | grep isaac_ros

# View topics
ros2 topic list

# Inspect Visual SLAM node
ros2 node info /visual_slam_node
```

## Troubleshooting

**Build fails**: Run `rosdep install` first
**GPU not detected**: Check `nvidia-smi` output
**Launch fails**: Verify all dependencies installed

