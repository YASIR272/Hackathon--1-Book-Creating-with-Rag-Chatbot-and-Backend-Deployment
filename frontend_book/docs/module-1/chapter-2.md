---
sidebar_position: 3
---

# Chapter 2: Python Control with rclpy

## Introduction to rclpy

rclpy is the Python client library for ROS 2. It provides Python APIs that are conceptually similar to rcl (the common client library layer) and the ROS 2 graph.

### Why rclpy?

- **Python Integration**: Allows Python developers to work with ROS 2
- **Simplicity**: Python's syntax makes it easier to prototype and develop
- **Ecosystem**: Access to Python's rich ecosystem of libraries
- **AI/ML Integration**: Seamless integration with AI and machine learning frameworks

## Creating ROS 2 Nodes in Python

A ROS 2 node in Python is created by inheriting from the `Node` class and initializing it with a name.

### Basic Node Structure

```python
import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__('node_name')
        # Node initialization code goes here

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Publishing and Subscribing to Control Topics

### Publishers

A publisher sends messages to a topic. Here's how to create one:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher = self.create_publisher(String, 'control_topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Control command: {self.i}'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1
```

### Subscribers

A subscriber receives messages from a topic:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(
            String,
            'control_topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'Received control command: "{msg.data}"')
```

## Practical Example: Robot Control Node

Here's a more complete example of a robot control node that both publishes and subscribes:

```python
#!/usr/bin/env python3

"""
Robot Control Node Example

This example demonstrates a ROS 2 node that both publishes control commands
and subscribes to sensor feedback to implement closed-loop control.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
from geometry_msgs.msg import Twist

class RobotController(Node):
    """
    A robot controller that sends movement commands and receives sensor feedback.
    """

    def __init__(self):
        super().__init__('robot_controller')

        # Publisher for velocity commands
        self.cmd_vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)

        # Publisher for status updates
        self.status_publisher = self.create_publisher(String, 'robot_status', 10)

        # Subscriber for sensor feedback
        self.feedback_subscription = self.create_subscription(
            Float32,
            'sensor_feedback',
            self.feedback_callback,
            10
        )

        # Timer for control loop
        self.control_timer = self.create_timer(0.1, self.control_loop)

        # Variables for control logic
        self.target_position = 10.0  # Target position
        self.current_position = 0.0  # Current position from feedback
        self.moving = False

        self.get_logger().info('Robot controller initialized')

    def feedback_callback(self, msg):
        """
        Callback to handle sensor feedback.
        """
        self.current_position = msg.data
        self.get_logger().info(f'Received sensor feedback: {self.current_position}')

    def control_loop(self):
        """
        Main control loop that sends commands based on feedback.
        """
        cmd_msg = Twist()

        # Simple proportional controller
        error = self.target_position - self.current_position
        linear_velocity = min(0.5, max(-0.5, error * 0.1))  # Limit velocity

        cmd_msg.linear.x = linear_velocity
        cmd_msg.angular.z = 0.0  # No rotation for this example

        # Publish the command
        self.cmd_vel_publisher.publish(cmd_msg)

        # Publish status
        status_msg = String()
        status_msg.data = f'Position: {self.current_position:.2f}, Target: {self.target_position:.2f}, Velocity: {linear_velocity:.2f}'
        self.status_publisher.publish(status_msg)

        # Check if we've reached the target
        if abs(error) < 0.1 and not self.moving:
            self.get_logger().info(f'Reached target position: {self.target_position}')
            self.moving = True


def main(args=None):
    """
    Main function that initializes the ROS 2 communication and starts the controller.
    """
    rclpy.init(args=args)

    robot_controller = RobotController()

    try:
        rclpy.spin(robot_controller)
    except KeyboardInterrupt:
        robot_controller.get_logger().info('Shutting down robot controller...')
    finally:
        robot_controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## Bridging AI Agents to ROS Controllers

One of the key applications of ROS 2 is connecting AI agents to robot controllers. Here's an example of how an AI decision-making component might interact with ROS controllers:

```python
#!/usr/bin/env python3

"""
AI Agent Bridge Example

This example shows how an AI agent can interface with ROS controllers.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import random  # In a real AI system, this would be replaced with actual AI logic

class AIAgentBridge(Node):
    """
    Bridges an AI agent to ROS controllers for decision making.
    """

    def __init__(self):
        super().__init__('ai_agent_bridge')

        # Publishers for sending commands to robot
        self.cmd_vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)

        # Subscriber for sensor data
        self.scan_subscription = self.create_subscription(
            LaserScan,
            'scan',
            self.scan_callback,
            10
        )

        # Timer for AI decision making
        self.ai_timer = self.create_timer(1.0, self.ai_decision_loop)

        # Store sensor data
        self.laser_scan_data = None
        self.get_logger().info('AI Agent Bridge initialized')

    def scan_callback(self, msg):
        """
        Callback to handle laser scan data.
        """
        self.laser_scan_data = msg
        self.get_logger().info(f'Received laser scan with {len(msg.ranges)} ranges')

    def ai_decision_loop(self):
        """
        Simulate AI decision making based on sensor data.
        """
        if self.laser_scan_data is None:
            self.get_logger().info('Waiting for sensor data...')
            return

        # Simple AI logic (in a real system, this would be more sophisticated)
        # Check if there's an obstacle in front
        front_ranges = self.laser_scan_data.ranges[:10] + self.laser_scan_data.ranges[-10:]
        min_distance = min([r for r in front_ranges if r != float('inf')], default=float('inf'))

        cmd_msg = Twist()

        if min_distance < 1.0:  # Obstacle too close
            # Turn right to avoid obstacle
            cmd_msg.linear.x = 0.2
            cmd_msg.angular.z = -0.5
            self.get_logger().info('AI: Obstacle detected, turning right')
        else:
            # Move forward
            cmd_msg.linear.x = 0.5
            cmd_msg.angular.z = 0.0
            self.get_logger().info('AI: Clear path, moving forward')

        # Publish the command
        self.cmd_vel_publisher.publish(cmd_msg)

def main(args=None):
    """
    Main function that initializes the ROS 2 communication and starts the AI bridge.
    """
    rclpy.init(args=args)

    ai_bridge = AIAgentBridge()

    try:
        rclpy.spin(ai_bridge)
    except KeyboardInterrupt:
        ai_bridge.get_logger().info('Shutting down AI bridge...')
    finally:
        ai_bridge.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Best Practices for Python ROS 2 Development

1. **Error Handling**: Always include proper error handling in your nodes
2. **Resource Management**: Properly clean up resources in the destroy_node method
3. **Logging**: Use appropriate log levels (info, warn, error, debug)
4. **Parameter Management**: Use ROS 2 parameters for configurable values
5. **Testing**: Write unit tests for your node logic

## Summary

This chapter covered:

- Creating ROS 2 nodes using rclpy
- Implementing publishers and subscribers for control topics
- Practical examples of robot control nodes
- Bridging AI agents to ROS controllers
- Best practices for Python ROS 2 development

In the next chapter, we'll explore URDF (Unified Robot Description Format) for describing robot models.