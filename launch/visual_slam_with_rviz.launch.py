#!/usr/bin/env python3

"""
Isaac ROS Visual SLAM Demo - Complete Launch File
Launches Visual SLAM with RViz visualization
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node, ComposableNodeContainer
from launch_ros.descriptions import ComposableNode
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    """Generate launch description with Visual SLAM and RViz."""
    
    # Launch arguments
    use_sim_time_arg = DeclareLaunchArgument(
        'use_sim_time',
        default_value='True',
        description='Use simulation time'
    )
    
    enable_rectified_pose_arg = DeclareLaunchArgument(
        'enable_rectified_pose',
        default_value='True',
        description='Enable rectified pose'
    )
    
    # Visual SLAM container
    visual_slam_container = ComposableNodeContainer(
        name='visual_slam_container',
        namespace='',
        package='rclcpp_components',
        executable='component_container_mt',
        composable_node_descriptions=[
            ComposableNode(
                package='isaac_ros_visual_slam',
                plugin='nvidia::isaac_ros::visual_slam::VisualSlamNode',
                name='visual_slam_node',
                parameters=[{
                    'use_sim_time': LaunchConfiguration('use_sim_time'),
                    'enable_rectified_pose': LaunchConfiguration('enable_rectified_pose'),
                    'denoise_input_images': False,
                    'rectified_images': True,
                    'enable_debug_mode': False,
                    'debug_dump_path': '/tmp/visual_slam',
                    'enable_slam_visualization': True,
                    'enable_landmarks_view': True,
                    'enable_observations_view': True,
                    'map_frame': 'map',
                    'odom_frame': 'odom',
                    'base_frame': 'base_link',
                    'input_base_frame': 'camera',
                    'input_left_camera_frame': 'camera_infra1_optical_frame',
                    'input_right_camera_frame': 'camera_infra2_optical_frame',
                }],
                remappings=[
                    ('visual_slam/image_0', 'camera/infra1/image_rect_raw'),
                    ('visual_slam/camera_info_0', 'camera/infra1/camera_info'),
                    ('visual_slam/image_1', 'camera/infra2/image_rect_raw'),
                    ('visual_slam/camera_info_1', 'camera/infra2/camera_info'),
                ]
            )
        ],
        output='screen'
    )
    
    # RViz node
    rviz_config_path = PathJoinSubstitution([
        FindPackageShare('isaac_ros_visual_slam_demo'),
        'config',
        'visual_slam.rviz'
    ])
    
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_path],
        parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
        output='screen'
    )
    
    return LaunchDescription([
        use_sim_time_arg,
        enable_rectified_pose_arg,
        visual_slam_container,
        rviz_node,
    ])
