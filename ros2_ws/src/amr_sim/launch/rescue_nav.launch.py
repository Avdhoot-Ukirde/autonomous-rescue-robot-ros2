import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    pkg = get_package_share_directory('amr_sim')
    nav2 = get_package_share_directory('nav2_bringup')

    map_file = LaunchConfiguration('map')
    params_file = os.path.join(pkg, 'config', 'nav2_params.yaml')

    sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg, 'launch', 'sim.launch.py')
        ),
        launch_arguments={
            'rviz_config': os.path.join(pkg, 'rviz', 'nav.rviz'),
            'teleop': 'false',
        }.items(),
    )

    localization = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav2, 'launch', 'localization_launch.py')
        ),
        launch_arguments={
            'map': map_file,
            'params_file': params_file,
            'use_sim_time': 'true',
        }.items(),
    )


    return LaunchDescription([
        DeclareLaunchArgument(
            'map',
            default_value=os.path.expanduser(
                '~/ros2_ws/maps/rescue_world.yaml'
            ),
        ),
        sim,
        localization,
    ])
