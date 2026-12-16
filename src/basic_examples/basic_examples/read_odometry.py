from nav_msgs.msg import Odometry
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data


class ReadOdometry(Node):
    def __init__(self):
        super().__init__('read_odometry')
        self.create_subscription(
            Odometry, '/basic/odom', self.on_odometry, qos_profile_sensor_data,
        )

    def on_odometry(self, msg):
        position = msg.pose.pose.position
        speed = msg.twist.twist.linear.x
        self.get_logger().info(
            f'x={position.x:.2f} m, y={position.y:.2f} m, laju={speed:.2f} m/s',
            throttle_duration_sec=1.0,
        )


def main(args=None):
    rclpy.init(args=args)
    node = ReadOdometry()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
