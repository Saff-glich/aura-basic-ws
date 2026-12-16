#!/usr/bin/env python3
"""Forward fresh, bounded velocity commands to the Gazebo drive plugin."""

from math import isfinite
from time import monotonic

from geometry_msgs.msg import Twist
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class DriveWatchdog(Node):
    def __init__(self):
        super().__init__('basic_drive_watchdog')
        self.command = Twist()
        self.last_command = float('-inf')
        self.output = self.create_publisher(Twist, '/basic/drive_cmd', 10)
        self.create_subscription(Twist, '/basic/cmd_vel', self.on_command, 10)
        self.create_timer(0.05, self.on_timer)

    def on_command(self, msg):
        linear, angular = msg.linear.x, msg.angular.z
        self.command = Twist()
        if isfinite(linear) and isfinite(angular):
            self.command.linear.x = max(-0.30, min(0.30, linear))
            self.command.angular.z = max(-1.20, min(1.20, angular))
        self.last_command = monotonic()

    def on_timer(self):
        fresh = monotonic() - self.last_command <= 0.5
        self.output.publish(self.command if fresh else Twist())


def main():
    rclpy.init()
    node = DriveWatchdog()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
