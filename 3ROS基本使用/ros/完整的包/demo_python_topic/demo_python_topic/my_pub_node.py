import rclpy
from rclpy.node import Node
from example_interfaces.msg import String
from rclpy.parameter import Parameter
from rcl_interfaces.msg import SetParametersResult

class NovelPubNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        self.publisher = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0
        self.declare_parameter('a', 10)
        self.declare_parameter('b', 10)
        self.a = self.get_parameter('a').value
        self.b = self.get_parameter('b').value
        self.add_on_set_parameters_callback(self.param_change_callback)
       
    def param_change_callback(self,params):
        for param in params:
            if param.name == 'a' and param.type_ == Parameter.Type.INTEGER:
                self.a = param.value
                self.get_logger().info(f"got_change:a={self.a}")
            elif param.name == 'b' and param.type_ == Parameter.Type.INTEGER:
                self.b = param.value
                self.get_logger().info(f"got_change:b={self.b}")
        return SetParametersResult(successful=True)        


        


    def timer_callback(self):
        msg = String()
        msg.data = 'I am OK: %d' % self.i
        self.publisher.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1    
        self.get_logger().info(f"now: a={self.a} b={self.b}")


def main():
    rclpy.init()
    node = NovelPubNode('novel_pub')
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main() 