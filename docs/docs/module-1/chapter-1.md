---
sidebar_position: 2
---

# Chapter 1: ROS 2 Fundamentals

## Introduction to ROS 2 Architecture

ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robot platforms.

### Why ROS 2?

ROS 2 was developed to address the limitations of ROS 1 and to provide a more robust, secure, and scalable framework for robotics development. Key improvements include:

- **Real-time support**: Better support for real-time systems
- **Multi-robot systems**: Improved support for multi-robot systems
- **Security**: Built-in security features
- **Platform support**: Broader platform support including Windows and macOS
- **DDS Integration**: Data Distribution Service (DDS) as the middleware

## Data Distribution Service (DDS) Communication Patterns

DDS (Data Distribution Service) is the middleware that underlies ROS 2. It provides a publish-subscribe communication model that allows for:

- **Decoupled communication**: Publishers and subscribers don't need to know about each other
- **Language independence**: Communication across different programming languages
- **Platform independence**: Communication across different operating systems
- **Quality of Service (QoS)**: Configurable reliability and performance settings

### DDS vs ROS 1 Communication

In ROS 1, communication was handled through the ROS Master using TCPROS/UDPROS. In ROS 2, DDS handles all communication, providing:

- **Peer-to-peer communication**: No central master required
- **Discovery**: Automatic discovery of nodes and topics
- **Reliability**: More robust communication with configurable QoS policies

## Nodes, Topics, Services, and Actions

### Nodes

A node is an executable that uses ROS 2 to communicate with other nodes. You can think of a node as a single process performing a specific task. In ROS 2:

- Nodes are the basic execution units
- Each node can publish to or subscribe to multiple topics
- Nodes can provide or use multiple services
- Nodes can send or execute multiple actions

### Topics

Topics enable asynchronous, many-to-many communication using a publish-subscribe pattern:

- **Publishers**: Send data to a topic
- **Subscribers**: Receive data from a topic
- **Message types**: All data sent via topics must follow a specific message type definition
- **Decoupled**: Publishers and subscribers don't need to know about each other

Example of topic communication:
```
Node A (Publisher) → Topic → Node B (Subscriber)
                   → Node C (Subscriber)
```

### Services

Services enable synchronous, request-response communication:

- **Service server**: Waits for requests and sends responses
- **Service client**: Sends requests and waits for responses
- **Request/Response types**: Defined message types for requests and responses
- **Synchronous**: Client waits for the server to respond

### Actions

Actions are designed for long-running tasks and provide:

- **Goal**: Request to start a long-running task
- **Feedback**: Periodic updates on task progress
- **Result**: Final outcome when the task completes
- **Cancel**: Ability to cancel a running task

## Practical Example: Understanding the Communication Patterns

Let's consider a humanoid robot scenario where we have different communication patterns:

### Topic Example: Sensor Data
- Multiple sensor nodes publish data (e.g., camera, LIDAR, IMU)
- Multiple processing nodes subscribe to sensor data
- Real-time streaming of sensor information

### Service Example: Robot Calibration
- A calibration service provides robot calibration
- A client requests calibration parameters
- Synchronous request-response pattern

### Action Example: Navigation Task
- An action server handles navigation goals
- A client sends a navigation goal (e.g., "go to position X, Y")
- The client receives feedback during navigation
- The client receives the final result when navigation completes

## Code Example: Publisher-Subscriber Pattern

Here's a practical example of the publisher-subscriber pattern in ROS 2 using Python:

### Publisher Code
```python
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
```

### Subscriber Code
```python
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
```

To run these examples:
1. Source your ROS 2 environment: `source /opt/ros/humble/setup.bash`
2. Run the publisher: `python3 simple_publisher.py`
3. In another terminal, run the subscriber: `python3 simple_subscriber.py`

You should see the publisher sending messages and the subscriber receiving them.

## Comparison Between ROS 1 and ROS 2

| Aspect | ROS 1 | ROS 2 |
|--------|--------|--------|
| Communication | Master-based (centralized) | DDS-based (distributed) |
| Platforms | Primarily Linux | Linux, Windows, macOS |
| Real-time Support | Limited | Improved |
| Security | Limited | Built-in security features |
| Multi-robot Support | Challenging | Better support |
| Quality of Service | Limited | Configurable QoS |

## Summary

This chapter introduced the fundamental concepts of ROS 2 architecture:

- The role of DDS as the middleware
- The different communication patterns: topics, services, and actions
- How these patterns are used in robotic applications

In the next chapter, we'll dive into practical Python development with ROS 2 using the rclpy library.