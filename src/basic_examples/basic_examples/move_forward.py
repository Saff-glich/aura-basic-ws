from time import monotonic

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions


class MoveForward(Node):
    def __init__(self):
        super().__init__('move_forward')
        self.publisher = self.create_publisher(Twist, '/basic/cmd_vel', 10)
        self.started_at = monotonic()
        self.finished = False
        self.create_timer(0.1, self.send_command)

    def send_command(self):
        cmd = Twist()
        if monotonic() - self.started_at < 2.0:
            cmd.linear.x = 0.15
        else:
            self.finished = True
        self.publisher.publish(cmd)


def main(args=None):
    rclpy.init(args=args, signal_handler_options=SignalHandlerOptions.NO)
    node = MoveForward()
    try:
        while rclpy.ok() and not node.finished:
            rclpy.spin_once(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.publisher.publish(Twist())
        node.destroy_node()
        rclpy.try_shutdown()
