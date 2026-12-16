from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = Path(get_package_share_directory('basic_sim')) / 'rviz/basic_robot.rviz'
    return LaunchDescription([
        Node(
            package='rviz2', executable='rviz2', output='screen',
            arguments=['-d', str(config)], parameters=[{'use_sim_time': True}],
        ),
    ])
