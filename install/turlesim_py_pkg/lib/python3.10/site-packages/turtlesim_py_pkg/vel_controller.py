#!/usr/bin/env python3
import rclpy
import sys
from rclpy.node import Node
from geometry_msgs.msg import Twist

class VelControllerNode(Node) :
    def __init__(self):
        super().__init__("vel_cotroller_node")
        self.get_logger().info("Velcity controller node  has benn started  ")
        self.publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.timer_ = self.create_timer(0.5, self.publisher_vel)


    def publisher_vel(self):
        msg = Twist()
        # w = v / r
        lineer_x = float(sys.argv[1])
        radius = float(sys.argv[2])
        msg.linear.x = lineer_x
        msg.linear.y = 0.0
        msg.angular.z = float(lineer_x / radius)
        self.publisher_.publish(msg)
                                       #self.get_logger().info("Publishing velocity command: linear.x=%.2f, angular.z=%.2f" % (msg.linear.x, msg.angular.z))

def main(args=None):
    rclpy.init(args=args)
    node = VelControllerNode()
    rclpy.spin(node)
    rclpy.shutdown()


 


if __name__ == "__main__":
    main()