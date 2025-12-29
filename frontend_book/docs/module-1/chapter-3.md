---
sidebar_position: 4
---

# Chapter 3: Humanoid URDF Basics

## Introduction to URDF

URDF (Unified Robot Description Format) is an XML-based format used to describe robot models in ROS. It defines the physical and visual properties of a robot, including its links, joints, and frames.

### Why URDF?

- **Standard Format**: Provides a consistent way to describe robots
- **Simulation**: Used by Gazebo and other simulators
- **Visualization**: Used by RViz for robot visualization
- **Kinematics**: Used by MoveIt! and other motion planning libraries
- **Robot State Publishing**: Used by robot_state_publisher to publish transforms

## Links, Joints, and Frames

### Links

A link represents a rigid body in the robot. Each link has:

- **Visual**: How the link looks in simulation/visualization
- **Collision**: How the link interacts with other objects for collision detection
- **Inertial**: Physical properties for physics simulation

Example of a link definition:
```xml
<link name="base_link">
  <visual>
    <geometry>
      <cylinder length="0.6" radius="0.2"/>
    </geometry>
    <material name="blue">
      <color rgba="0 0 0.8 1"/>
    </material>
  </visual>
  <collision>
    <geometry>
      <cylinder length="0.6" radius="0.2"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="10"/>
    <inertia ixx="1.0" ixy="0.0" ixz="0.0" iyy="1.0" iyz="0.0" izz="1.0"/>
  </inertial>
</link>
```

### Joints

A joint connects two links. Common joint types include:

- **Fixed**: No movement between links
- **Revolute**: Rotational movement around an axis
- **Prismatic**: Linear movement along an axis
- **Continuous**: Continuous rotation around an axis
- **Planar**: Movement in a plane
- **Floating**: 6-DOF movement

Example of a joint definition:
```xml
<joint name="base_to_wheel" type="continuous">
  <parent link="base_link"/>
  <child link="wheel_link"/>
  <origin xyz="0.1 0 0" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
</joint>
```

### Frames

Each link has its own coordinate frame. The relationship between frames is defined by the joints. TF (Transform) trees are automatically generated from the URDF.

## Visual vs Collision Models

### Visual Models

- Used for visualization in RViz
- Can include colors, textures, and materials
- May be more detailed for appearance
- Does not affect physics simulation

### Collision Models

- Used for collision detection and physics simulation
- Should be simpler for better performance
- Must accurately represent physical properties
- May be simplified compared to visual models

Example showing both visual and collision:
```xml
<link name="arm_link">
  <visual>
    <!-- Detailed visual model with colors -->
    <geometry>
      <mesh filename="package://my_robot/meshes/arm.dae"/>
    </geometry>
    <material name="gray">
      <color rgba="0.5 0.5 0.5 1"/>
    </material>
  </visual>
  <collision>
    <!-- Simplified collision model -->
    <geometry>
      <cylinder length="0.3" radius="0.05"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="2"/>
    <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.1" iyz="0.0" izz="0.1"/>
  </inertial>
</link>
```

## Practical Example: Simple Humanoid Robot

Here's a complete example of a simple humanoid robot URDF:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- Base link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.3 0.2 0.1"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.3 0.2 0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="5"/>
      <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.1" iyz="0.0" izz="0.1"/>
    </inertial>
  </link>

  <!-- Head -->
  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="skin">
        <color rgba="0.8 0.6 0.4 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.004" ixy="0.0" ixz="0.0" iyy="0.004" iyz="0.0" izz="0.004"/>
    </inertial>
  </link>

  <joint name="neck_joint" type="fixed">
    <parent link="base_link"/>
    <child link="head"/>
    <origin xyz="0 0 0.15"/>
  </joint>

  <!-- Left Arm -->
  <link name="left_upper_arm">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.0005"/>
    </inertial>
  </link>

  <joint name="left_shoulder_joint" type="revolute">
    <parent link="base_link"/>
    <child link="left_upper_arm"/>
    <origin xyz="0.15 0 0" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>

  <!-- Right Arm -->
  <link name="right_upper_arm">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.0005"/>
    </inertial>
  </link>

  <joint name="right_shoulder_joint" type="revolute">
    <parent link="base_link"/>
    <child link="right_upper_arm"/>
    <origin xyz="-0.15 0 0" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>

  <!-- Left Leg -->
  <link name="left_upper_leg">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.06"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.3" radius="0.06"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.5"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.0006"/>
    </inertial>
  </link>

  <joint name="left_hip_joint" type="revolute">
    <parent link="base_link"/>
    <child link="left_upper_leg"/>
    <origin xyz="0.05 -0.1 -0.15"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>

  <!-- Right Leg -->
  <link name="right_upper_leg">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.06"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.3" radius="0.06"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.5"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.0006"/>
    </inertial>
  </link>

  <joint name="right_hip_joint" type="revolute">
    <parent link="base_link"/>
    <child link="right_upper_leg"/>
    <origin xyz="0.05 0.1 -0.15"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>
</robot>
```

## URDF Tools and Utilities

### Parsing URDF in Python

You can work with URDF files in Python using the `urdf_parser_py` library:

```python
#!/usr/bin/env python3

"""
URDF Parsing Example

This example demonstrates how to parse and work with URDF files in Python.
"""

from urdf_parser_py.urdf import URDF
import rospy

def parse_urdf_example():
    """
    Example of parsing a URDF file.
    """
    # Load URDF from file
    robot = URDF.from_xml_file('path/to/robot.urdf')

    print(f'Robot name: {robot.name}')

    # Print all links
    print('Links:')
    for link in robot.links:
        print(f'  - {link.name}')

    # Print all joints
    print('Joints:')
    for joint in robot.joints:
        print(f'  - {joint.name} ({joint.type}): {joint.parent} -> {joint.child}')

def main():
    """
    Main function for URDF parsing example.
    """
    try:
        parse_urdf_example()
    except Exception as e:
        print(f'Error parsing URDF: {e}')

if __name__ == '__main__':
    main()
```

### URDF Visualization

To visualize your URDF in RViz:

1. Launch your robot state publisher:
   ```bash
   ros2 run robot_state_publisher robot_state_publisher --ros-args -p robot_description:='$(cat your_robot.urdf)'
   ```

2. Launch RViz:
   ```bash
   ros2 run rviz2 rviz2
   ```

3. Add a RobotModel display and set the description topic to `/robot_description`

## Best Practices for URDF

1. **Use Proper Inertias**: Calculate and include realistic inertial properties
2. **Collision vs Visual**: Use simplified collision models for performance
3. **Consistent Units**: Use meters for distances and radians for angles
4. **Joint Limits**: Define appropriate joint limits for safety
5. **Origin Conventions**: Use consistent coordinate frame conventions (typically right-handed)
6. **File Organization**: Keep URDF files and meshes organized in packages

## Troubleshooting Common URDF Issues

1. **Invalid XML**: Check for proper XML syntax and matching tags
2. **Missing Dependencies**: Ensure all mesh files and materials are accessible
3. **Transform Issues**: Verify joint origins and parent-child relationships
4. **Inertia Problems**: Check that inertia matrices are physically valid
5. **Joint Direction**: Verify that joint axes are correctly defined

## Summary

This chapter covered:

- The purpose and structure of URDF files
- Links, joints, and frames in robot descriptions
- The difference between visual and collision models
- A practical example of a humanoid robot URDF
- Tools for working with URDF files
- Best practices and troubleshooting tips

With this knowledge, you can now create and work with robot models in ROS 2 for humanoid robots and other applications.