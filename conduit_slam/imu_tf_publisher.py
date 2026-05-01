import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class ImuTfPublisher(Node):
    def __init__(self):
        super().__init__('imu_tf_publisher')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.create_subscription(Imu, '/conduit/imu', self._imu_cb, 10)

    def _imu_cb(self, msg: Imu):
        t = TransformStamped()
        t.header.stamp = msg.header.stamp
        t.header.frame_id = 'odom'
        t.child_frame_id = 'conduit_base_link'
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.0
        t.transform.rotation = msg.orientation
        self.tf_broadcaster.sendTransform(t)


def main():
    rclpy.init()
    node = ImuTfPublisher()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
