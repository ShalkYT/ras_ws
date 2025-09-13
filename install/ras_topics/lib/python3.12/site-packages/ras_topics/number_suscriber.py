import rclpy
from std_msgs.msg import Int32

def callback(msg):
    if(msg.data % 2 == 0):
        print(f'Recibi el numero: {msg.data}. Numero par')
    else:
        print(f'Recibi el numero: {msg.data}. Numero inpar')
    

def main():
    rclpy.init()
    node = rclpy.create_node("simple_int_suscriber")
    sub = node.create_subscription(Int32, 'odd_even', callback,10)
    
    rclpy.spin(node)
    
    node.destroy_node()
    rclpy.shutdown()