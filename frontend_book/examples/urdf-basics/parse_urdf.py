#!/usr/bin/env python3

"""
URDF Parsing Example

This example demonstrates how to parse and work with URDF files in Python.
"""

try:
    from urdf_parser_py.urdf import URDF
    import rospy
except ImportError as e:
    print(f"Required package not found: {e}")
    print("Install with: pip install urdf-parser-py")
    exit(1)


def parse_urdf_example():
    """
    Example of parsing a URDF file.
    """
    # Note: This is a conceptual example
    # In a real ROS 2 environment, you would load your URDF file like this:
    # robot = URDF.from_xml_file('path/to/robot.urdf')

    # For demonstration purposes, we'll show the structure
    print('This example shows how to work with URDF files in Python.')
    print('In a real ROS 2 environment, you would:')
    print('1. Load a URDF file using URDF.from_xml_file()')
    print('2. Access the robot properties like name, links, and joints')
    print('3. Process the robot structure for your application')

    # Example of what you can do with a parsed URDF
    print('\nExample operations with parsed URDF:')
    print('- Get robot name')
    print('- Iterate through all links')
    print('- Access joint properties')
    print('- Get transform information')
    print('- Extract inertial properties')


def main():
    """
    Main function for URDF parsing example.
    """
    print("URDF Parsing Example")
    print("=" * 20)

    try:
        parse_urdf_example()
    except Exception as e:
        print(f'Error in URDF parsing example: {e}')


if __name__ == '__main__':
    main()