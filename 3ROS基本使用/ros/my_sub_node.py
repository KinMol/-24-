import rclpy
from rclpy.node import Node
from example_interfaces.msg import String


class SubNode(Node):
    def __init__(self, node):
        super().__init__(node)
        self.subscription = self.create_subscription(String, 'topic', self.listen_callback, 10)



    def listen_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)




def main():
    rclpy.init()
    node = SubNode('subnode')
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
     
