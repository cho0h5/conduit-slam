from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    enable_imu_tf = LaunchConfiguration('enable_imu_tf')

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false'),
        DeclareLaunchArgument(
            'enable_imu_tf', default_value='false'),

        # Compressed RGB → raw (bgr8)
        Node(
            package='image_transport',
            executable='republish',
            name='image_decompressor',
            arguments=['compressed', 'raw'],
            parameters=[
                {'use_sim_time': use_sim_time},
                {'in_transport': 'compressed'},
                {'out_transport': 'raw'},
            ],
            remappings=[
                ('in/compressed', '/conduit/camera/wide/image_raw/compressed'),
                ('out', '/conduit/camera/wide/image_raw'),
            ],
        ),

        # IMU orientation → odom->conduit_base_link TF (테스트용)
        Node(
            package='conduit_slam',
            executable='imu_tf_publisher',
            name='imu_tf_publisher',
            parameters=[{'use_sim_time': use_sim_time}],
            condition=IfCondition(enable_imu_tf),
        ),

        # Image 회전 보정 (90° CW)
        Node(
            package='conduit_slam',
            executable='image_rotator',
            name='image_rotator',
            parameters=[{'use_sim_time': use_sim_time}],
        ),

        # Pointcloud 회전 보정 (90° CW around Z)
        Node(
            package='conduit_slam',
            executable='pointcloud_rotator',
            name='pointcloud_rotator',
            parameters=[{'use_sim_time': use_sim_time}],
        ),
    ])
