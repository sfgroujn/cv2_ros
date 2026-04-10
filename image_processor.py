#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class EdgeDetector(Node):
    def __init__(self):
        super().__init__('edge_detector')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.callback, 10)
        self.pub = self.create_publisher(Image, '/edges', 10)
        self.get_logger().info('Edge Detector запущен!')

    def callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
            blurred = cv2.GaussianBlur(gray, (5, 5), 1.5)
            edges = cv2.Canny(blurred, 50, 150)
            cv2.imshow("Original", cv_image)
            cv2.imshow("Edges", edges)
            cv2.waitKey(1)
            self.pub.publish(self.bridge.cv2_to_imgmsg(edges, "mono8"))
        except Exception as e:
            self.get_logger().error(f'Ошибка: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = EdgeDetector()
    rclpy.spin(node)

if __name__ == '__main__':
    main()