from time import monotonic

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import LaserScan

from .read_lidar import front_distance


class StopAtBox(Node):
    def __init__(self):
        super().__init__('stop_at_box')
        self.declare_parameter('stop_distance', 0.45)
        self.distance = None
        self.last_scan = float('-inf')
        self.state = ''
        self.publisher = self.create_publisher(Twist, '/basic/cmd_vel', 10)
        self.create_subscription(LaserScan, '/basic/scan', self.on_scan, qos_profile_sensor_data)
        self.create_timer(0.1, self.send_command)

    def on_scan(self, msg):
        self.distance = front_distance(msg)
        self.last_scan = monotonic()

    def send_command(self):
        cmd = Twist()
        limit = max(0.30, self.get_parameter('stop_distance').value)
        if self.distance is None or monotonic() - self.last_scan > 0.45:
            state = 'Berhenti: menunggu scan yang sah'
        elif self.distance <= limit:
            state = f'Berhenti: kotak dalam jarak {limit:.2f} m'
        else:
            cmd.linear.x = 0.15
            state = 'Maju: laluan depan lapang'
        self.publisher.publish(cmd)
        if state != self.state:
            self.state = state
            self.get_logger().info(state)


def main(args=None):
    rclpy.init(args=args, signal_handler_options=SignalHandlerOptions.NO)
    node = StopAtBox()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.publisher.publish(Twist())
        node.destroy_node()
        rclpy.try_shutdown()
