import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2


class PointCloudRotator(Node):
    def __init__(self):
        super().__init__('pointcloud_rotator')
        self.sub = self.create_subscription(
            PointCloud2, '/conduit/points', self.cb, 10)
        self.pub = self.create_publisher(
            PointCloud2, '/conduit/points_rotated', 10)

    def cb(self, msg: PointCloud2):
        x_offset = next(f.offset for f in msg.fields if f.name == 'x')
        y_offset = next(f.offset for f in msg.fields if f.name == 'y')

        n_points = msg.height * msg.width
        # (N, point_step) uint8 array — copy so we can modify in place
        data = np.frombuffer(msg.data, dtype=np.uint8).reshape(n_points, msg.point_step).copy()

        # Read x and y columns as contiguous float32 arrays
        x = np.ascontiguousarray(data[:, x_offset:x_offset + 4]).view(np.float32).reshape(-1)
        y = np.ascontiguousarray(data[:, y_offset:y_offset + 4]).view(np.float32).reshape(-1)

        # 90° right (CW around Z): x' = y, y' = -x
        data[:, x_offset:x_offset + 4] = y.view(np.uint8).reshape(-1, 4)
        data[:, y_offset:y_offset + 4] = (-x).view(np.uint8).reshape(-1, 4)

        out = PointCloud2()
        out.header = msg.header
        out.height = msg.height
        out.width = msg.width
        out.fields = msg.fields
        out.is_bigendian = msg.is_bigendian
        out.point_step = msg.point_step
        out.row_step = msg.row_step
        out.data = data.tobytes()
        out.is_dense = msg.is_dense
        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(PointCloudRotator())
    rclpy.shutdown()


if __name__ == '__main__':
    main()
