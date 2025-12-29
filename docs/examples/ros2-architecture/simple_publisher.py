#!/usr/bin/env python3

"""
Simple ROS 2 Publisher Example

This example demonstrates the basic structure of a ROS 2 publisher node.
It publishes a simple message to a topic at regular intervals.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimplePublisher(Node):
    """
    A simple ROS 2 publisher node that publishes messages to a topic.
    """

    def __init__(self):
        # Initialize the node with a name
        super().__init__('simple_publisher')

        # Create a publisher with a topic name and message type
        self.publisher_ = self.create_publisher(String, 'topic', 10)

        # Create a timer to publish messages at regular intervals (0.5 seconds)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Counter to keep track of published messages
        self.i = 0

    def timer_callback(self):
        """
        Callback function that is called by the timer at regular intervals.
        """
        # Create a message
        msg = String()
        msg.data = f'Hello World: {self.i}'

        # Publish the message
        self.publisher_.publish(msg)

        # Log the published message
        self.get_logger().info(f'Publishing: "{msg.data}"')

        # Increment the counter
        self.i += 1


def main(args=None):
    """
    Main function that initializes the ROS 2 communication and starts the node.
    """
    # Initialize ROS 2
    rclpy.init(args=args)

    # Create the publisher node
    simple_publisher = SimplePublisher()

    # Start processing data from the node (blocks until the node is shutdown)
    rclpy.spin(simple_publisher)

    # Destroy the node explicitly (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    simple_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()