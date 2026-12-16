import rclpy
from rclpy.node import Node


def main(args=None):
    rclpy.init(args=args)
    node = Node('hello_basic')
    try:
        node.get_logger().info('Hello ROS 2 daripada basic_ws!')
    finally:
        node.destroy_node()
        rclpy.shutdown()
