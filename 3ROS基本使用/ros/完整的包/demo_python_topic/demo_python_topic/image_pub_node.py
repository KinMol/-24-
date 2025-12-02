import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
import cv2
from cv_bridge import CvBridge

class NovelPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.cap = cv2.VideoCapture('/home/kin/chapt3/picture/armor.mp4')
        self.publisher = self.create_publisher(Image, 'image_topic', 10)
        timer_period = 0.03
        self.timer = self.create_timer(timer_period, self.timer_callback)
     
        self.bridge = CvBridge()

    def timer_callback(self):
        ret,frame = self.cap.read()
        image_msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        self.publisher.publish(image_msg)
        self.get_logger().info('已发布')
        
          


def main():
    
    rclpy.init()
    node = NovelPubNode('image_pub')
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main() 