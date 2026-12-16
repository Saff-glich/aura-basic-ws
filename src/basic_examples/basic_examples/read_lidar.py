from math import inf, isfinite, radians

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


def front_distance(scan):
    """Return the nearest usable range within 20 degrees of straight ahead."""
    ranges = []
    for index, distance in enumerate(scan.ranges):
        angle = scan.angle_min + index * scan.angle_increment
        if abs(angle) > radians(20):
            continue
        if distance == -inf:
            ranges.append(scan.range_min)
        elif distance == inf:
            ranges.append(inf)
        elif isfinite(distance) and scan.range_min <= distance <= scan.range_max:
            ranges.append(distance)
    return min(ranges) if ranges else None


class ReadLidar(Node):
    def __init__(self):
        super().__init__('read_lidar')
        self.create_subscription(LaserScan, '/basic/scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, msg):
        distance = front_distance(msg)
        if distance is None:
            text = 'Tiada bacaan depan yang sah'
        elif distance == inf:
            text = 'Lapang dalam julat LiDAR'
        else:
            text = f'Halangan depan: {distance:.2f} m'
        self.get_logger().info(text, throttle_duration_sec=1.0)


def main(args=None):
    rclpy.init(args=args)
    node = ReadLidar()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
