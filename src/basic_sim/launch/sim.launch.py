from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument, IncludeLaunchDescription, LogInfo, OpaqueFunction,
    RegisterEventHandler, SetEnvironmentVariable, Shutdown,
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
import xacro


def start_simulation(context):
    share = Path(get_package_share_directory('basic_sim'))
    gazebo = Path(get_package_share_directory('gazebo_ros'))
    world = Path(LaunchConfiguration('world').perform(context)).expanduser().resolve()
    if not world.is_file():
        raise RuntimeError(f'Fail world tidak dijumpai: {world}')

    description = xacro.process_file(str(share / 'urdf/basic_robot.urdf.xacro')).toxml()
    spawn = Node(
        package='gazebo_ros', executable='spawn_entity.py', output='screen',
        arguments=[
            '-entity', 'basic_robot', '-topic', '/robot_description', '-timeout', '60',
            '-x', LaunchConfiguration('x'), '-y', LaunchConfiguration('y'),
            '-Y', LaunchConfiguration('yaw'), '-z', '0.02',
        ],
    )

    def after_spawn(event, context):
        if context.is_shutdown:
            return []
        if event.returncode != 0:
            return [Shutdown(reason='Robot latihan gagal spawn. Semak log Gazebo.')]
        return [
            Node(package='basic_sim', executable='drive_watchdog.py', output='screen'),
            LogInfo(msg='Robot latihan sedia. Gunakan /basic/cmd_vel.'),
        ]

    return [
        SetEnvironmentVariable('GAZEBO_MODEL_DATABASE_URI', ''),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(gazebo / 'launch/gazebo.launch.py')),
            launch_arguments={
                'world': str(world), 'gui': LaunchConfiguration('gui'),
                'server_required': 'true',
            }.items(),
        ),
        Node(
            package='robot_state_publisher', executable='robot_state_publisher',
            output='screen', remappings=[('joint_states', '/basic/joint_states')],
            parameters=[{
                'use_sim_time': True,
                'robot_description': ParameterValue(description, value_type=str),
            }],
        ),
        RegisterEventHandler(OnProcessExit(target_action=spawn, on_exit=after_spawn)),
        spawn,
    ]


def generate_launch_description():
    share = Path(get_package_share_directory('basic_sim'))
    return LaunchDescription([
        DeclareLaunchArgument('world', default_value=str(share / 'worlds/kotak.world')),
        DeclareLaunchArgument('x', default_value='0.0'),
        DeclareLaunchArgument('y', default_value='0.0'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        DeclareLaunchArgument('gui', default_value='true', choices=['true', 'false']),
        OpaqueFunction(function=start_simulation),
    ])
