import rclpy
from geometry_msgs.msg import Vector3
import math

def callback(msg):
    Magnitude = math.sqrt(math.pow(msg.x,2) + math.pow(msg.y,2) + math.pow(msg.z,2))
    print(f'Magnitud del vector: {Magnitud}')

def main():
    rclpy.init()
    node = rclpy.create_node("simple_magnitude_calculator")
    sub = node.create_subscription(Vector3, 'vector_chat', callback, 10)
    
    rclpy.spin(node)
    
    node.destroy_node()
    rclpy.shutdown()