from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time', default_value='false'),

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
    ])
