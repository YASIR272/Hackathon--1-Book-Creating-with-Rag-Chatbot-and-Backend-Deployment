#!/usr/bin/env python3

"""
Simple ROS 2 Subscriber Example

This example demonstrates the basic structure of a ROS 2 subscriber node.
It subscribes to a topic and prints received messages.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimpleSubscriber(Node):
    """
    A simple ROS 2 subscriber node that subscribes to messages from a topic.
    """

    def __init__(self):
        # Initialize the node with a name
        super().__init__('simple_subscriber')

        # Create a subscription to a topic with a message type and callback function
        self.subscription = self.create_subscription(
            String,
            'topic',  # Topic name to subscribe to
            self.listener_callback,  # Callback function to handle messages
            10  # QoS profile depth
        )

        # Make sure the subscription is properly created
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        """
        Callback function that is called when a message is received.
        """
        # Log the received message
        self.get_logger().info(f'I heard: "{msg.data}"')


def main(args=None):
    """
    Main function that initializes the ROS 2 communication and starts the node.
    """
    # Initialize ROS 2
    rclpy.init(args=args)

    # Create the subscriber node
    simple_subscriber = SimpleSubscriber()

    # Start processing data from the node (blocks until the node is shutdown)
    rclpy.spin(simple_subscriber)

    # Destroy the node explicitly (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    simple_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()