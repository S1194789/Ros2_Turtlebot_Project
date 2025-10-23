from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Turtlesim Node 실행
        Node(
            package='turtlesim',
            namespace='square_namespace',
            executable='turtlesim_node',
            name='square_sim'
        ),
        # Action Server Node 실행
        Node(
            package='p_action_example',
            namespace='square_namespace',
            executable='p_action_server',
            name='action_server'
        ),
        # Action Client Node 실행
        Node(
            package='p_action_example',
            namespace='square_namespace',
            executable='p_action_client',
            name='action_client'
        ),
    ])
