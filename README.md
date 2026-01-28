# Isaac ROS Visual SLAM Demo

[![ROS 2 Jazzy](https://img.shields.io/badge/ROS_2-Jazzy-blue)](https://docs.ros.org/en/jazzy/)
[![Platform](https://img.shields.io/badge/Platform-NVIDIA_Isaac_ROS-green)](https://nvidia-isaac-ros.github.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A professional demonstration of GPU-accelerated Visual SLAM (Simultaneous Localization and Mapping) using NVIDIA's Isaac ROS platform.

## 🎯 Overview

This project showcases real-time Visual SLAM capabilities using stereo cameras and GPU acceleration. It demonstrates:

- **GPU-accelerated perception** using CUDA
- **Real-time 3D mapping** from stereo camera data
- **Robust localization** with loop closure detection
- **Professional ROS 2 integration** with custom launch files

## 🏗️ System Architecture
```
Camera Input → Preprocessing → Visual SLAM (GPU) → Odometry + Map → Visualization
                                     ↓
                                TF Publishing
```

For detailed architecture, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## ✨ Features

- ✅ **Real-time Performance**: 30+ FPS on NVIDIA GPU
- ✅ **High Accuracy**: <2cm drift per meter (KITTI benchmark)
- ✅ **Loop Closure**: Automatic drift correction
- ✅ **GPU Accelerated**: CUDA-based cuVSLAM algorithm
- ✅ **ROS 2 Native**: Full Jazzy integration
- ✅ **Visualization**: RViz2 configuration included
- ✅ **Configurable**: Easy parameter tuning

## 📊 Performance Metrics

| Metric | Value |
|--------|-------|
| Frame Rate | 30+ FPS |
| Latency | <50ms |
| Map Points | 8,000-12,000 |
| Accuracy | <2cm drift/meter |

## 🚀 Quick Start

### Prerequisites
- Ubuntu 24.04
- NVIDIA GPU with CUDA support
- Docker
- ROS 2 Jazzy

### Installation
```bash
# 1. Start Isaac ROS container
cd ~/workspaces
isaac-ros activate

# 2. Clone this repository
cd /workspaces/isaac_ros-dev
git clone https://github.com/vedant7409/isaac-ros-visual-slam-demo.git isaac_ros_visual_slam_demo

# 3. Install dependencies
rosdep install -i --from-paths isaac_ros_visual_slam_demo --rosdistro jazzy -y

# 4. Build
colcon build --packages-select isaac_ros_visual_slam_demo
source install/setup.bash

# 5. Run demo
cd isaac_ros_visual_slam_demo
./run_demo.sh
```

For detailed installation instructions, see [INSTALL.md](INSTALL.md)

### Usage

**Launch Visual SLAM with visualization:**
```bash
ros2 launch isaac_ros_visual_slam_demo visual_slam_with_rviz.launch.py
```

**Play rosbag data** (in another terminal):
```bash
ros2 bag play data/sample_bag/ --clock
```

## 📁 Project Structure
```
isaac_ros_visual_slam_demo/
├── launch/                          # Launch files
│   └── visual_slam_with_rviz.launch.py
├── config/                          # Configuration files
│   ├── visual_slam_params.yaml
│   └── visual_slam.rviz
├── docs/                            # Documentation
├── data/                            # Sample datasets
├── results/                         # Output visualizations
├── images/                          # Project images
├── README.md                        # This file
├── INSTALL.md                       # Installation guide
├── QUICKSTART.md                    # Quick start guide
└── PROJECT_SUMMARY.md               # Project summary
```

## 🛠️ Technical Stack

- **Framework**: NVIDIA Isaac ROS 4.0
- **ROS Version**: ROS 2 Jazzy
- **Algorithm**: cuVSLAM (GPU-accelerated)
- **Platform**: Ubuntu 24.04 + NVIDIA GPU
- **Language**: Python (launch files), C++ (backend)

## 🎓 Key Learnings

This project demonstrates:
- GPU-accelerated computer vision
- Visual odometry and SLAM fundamentals
- ROS 2 launch file composition
- Real-time sensor data processing
- TF tree management
- Professional documentation practices

## 📚 Documentation

- [Installation Guide](INSTALL.md) - Complete setup instructions
- [Quick Start](QUICKSTART.md) - Get running in 5 minutes
- [Project Summary](PROJECT_SUMMARY.md) - Technical overview

## 🔗 Related Projects

- AMR Navigation Project - Custom Nav2 stack for differential drive robot
  - Demonstrates complementary localization approaches
  - Full autonomy stack implementation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- NVIDIA Isaac ROS team for the amazing platform
- ROS 2 community for excellent documentation
- Open source robotics community

## 📧 Contact

**Vedant Korgaonkar**
- GitHub: [@vedant7409](https://github.com/vedant7409)
- Email: vedantkorgaonkar7@gmail.com

---

⭐ If you found this project helpful, please give it a star!

## 🔖 Keywords

`ros2` `slam` `computer-vision` `nvidia` `isaac-ros` `robotics` `gpu-acceleration` `cuda` `autonomous-systems` `visual-odometry` `stereo-vision` `real-time` `localization` `mapping`
