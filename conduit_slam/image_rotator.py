import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class ImageRotator(Node):
    def __init__(self):
        super().__init__('image_rotator')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(
            Image, '/conduit/camera/wide/image_raw', self.cb, 10)
        self.pub = self.create_publisher(
            Image, '/conduit/camera/wide/image_raw_rotated', 10)

    def cb(self, msg: Image):
        img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='passthrough')
        rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
        out = self.bridge.cv2_to_imgmsg(rotated, encoding=msg.encoding)
        out.header = msg.header
        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(ImageRotator())
    rclpy.shutdown()


if __name__ == '__main__':
    main()
