#!/usr/bin/env python3

"""
ROS 2 Service Example

This example demonstrates how to create and use ROS 2 services.
A service provides a request-response communication pattern.
"""

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class ServiceServer(Node):
    """
    A service server that adds two integers.
    """

    def __init__(self):
        super().__init__('add_two_ints_server')
        self.srv = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.add_two_ints_callback
        )
        self.get_logger().info('Service server started')

    def add_two_ints_callback(self, request, response):
        """
        Callback function for the service.
        """
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response


class ServiceClient(Node):
    """
    A service client that calls the add_two_ints service.
    """

    def __init__(self):
        super().__init__('add_two_ints_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        """
        Send a request to the service.
        """
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        return self.future


def server_main(args=None):
    """
    Main function for the service server.
    """
    rclpy.init(args=args)

    service_server = ServiceServer()

    try:
        rclpy.spin(service_server)
    except KeyboardInterrupt:
        service_server.get_logger().info('Shutting down service server...')
    finally:
        service_server.destroy_node()
        rclpy.shutdown()


def client_main(args=None):
    """
    Main function for the service client.
    """
    rclpy.init(args=args)

    service_client = ServiceClient()

    # Send a request
    future = service_client.send_request(2, 3)

    try:
        rclpy.spin_until_future_complete(service_client, future)
        response = future.result()
        if response is not None:
            service_client.get_logger().info(f'Result: {response.sum}')
        else:
            service_client.get_logger().error('Service call failed')
    except KeyboardInterrupt:
        service_client.get_logger().info('Shutting down service client...')
    finally:
        service_client.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'client':
        client_main()
    else:
        server_main()