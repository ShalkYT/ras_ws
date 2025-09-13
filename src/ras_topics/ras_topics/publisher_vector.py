import rclpy
from geometry_msgs.msg import Vector3
import time
import random

def main():
    rclpy.init()
    node = rclpy.create_node("Simple_vector_publisher")
    pub = node.create_publisher(Vector3,'vector_chat',10)
    
    i = 0
    while rclpy.ok():
        msg = Vector3()
        msg.x = random.random()
        msg.y = random.random()
        msg.z = random.random()
        
        pub.publish(msg)
        node.get_logger().info(f'Publicado {i} vector')
        time.sleep(1)
        i += 1
    
    node.destroy_node
    rclpy.shutdown