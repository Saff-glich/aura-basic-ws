import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class SimplePublisher(Node):
    def __init__(self):
        super().__init__('simple_publisher')
        self.publisher = self.create_publisher(String, '/chatter', 10)
        self.declare_parameter('message', 'Hello AURA')
        period = self.declare_parameter('period', 1.0).value
        self.count = 0
        self.create_timer(period, self.send_message)

    def send_message(self):
        text = self.get_parameter('message').value
        self.count += 1
        msg = String(data=f'{text} {self.count}')
        self.publisher.publish(msg)
        self.get_logger().info(f'Hantar: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = SimplePublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
