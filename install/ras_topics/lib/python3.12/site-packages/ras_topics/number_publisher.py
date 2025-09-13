import rclpy
from std_msgs.msg import Int32
import  time

def main():
    rclpy.init()
    node = rclpy.create_node("simple_string_publisher")
    pub = node.create_publisher(Int32, 'odd_even', 10) 

    i = 1
    while i <= 100:
        msg = Int32()
        msg.data = i
        pub.publish(msg)
        node.get_logger().info(f'Published: "{msg.data}"')
        time.sleep(0.5)
        i += 1

    node.destroy_node()
    rclpy.shutdown()