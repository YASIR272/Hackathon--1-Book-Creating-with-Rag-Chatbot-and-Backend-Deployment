# Chapter 1: Physics Simulation with Gazebo

## Introduction to Gazebo for Digital Twins

Gazebo is a powerful physics-based simulation environment that serves as the foundational layer for digital twin implementations in robotics. This chapter will guide you through creating realistic physics simulations for humanoid robots, covering world building, gravity and collision modeling, and humanoid motion simulation.

## Setting Up Your First Gazebo World

### Basic World Structure

A Gazebo world file (`.world`) defines the environment where your robot will operate. It includes:

- World properties (gravity, atmosphere)
- Static and dynamic objects
- Lighting and visual effects
- Physics engine parameters

```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <world name="digital_twin_world">
    <!-- World properties -->
    <gravity>0 0 -9.8</gravity>
    <physics type="ode">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1.0</real_time_factor>
      <real_time_update_rate>1000</real_time_update_rate>
    </physics>

    <!-- Include models -->
    <include>
      <uri>model://ground_plane</uri>
    </include>
    <include>
      <uri>model://sun</uri>
    </include>
  </world>
</sdf>
```

### Creating Custom World Environments

For digital twin applications, you'll often need to create custom environments that mirror real-world settings. This involves:

1. **Modeling Real-World Geometry**: Importing CAD models or creating simplified representations
2. **Material Properties**: Setting friction, restitution, and other physical properties
3. **Environmental Conditions**: Configuring lighting, atmospheric effects, and weather conditions

## Gravity and Collision Detection

### Understanding Gravity in Simulation

Gravity in Gazebo is defined as a 3D vector in the world frame. The default Earth gravity is approximately (0, 0, -9.8) m/s². For digital twin applications, you may need to adjust gravity to simulate different environments:

```xml
<!-- Earth gravity -->
<gravity>0 0 -9.8</gravity>

<!-- Moon gravity (1/6th of Earth) -->
<gravity>0 0 -1.63</gravity>

<!-- Zero gravity environment -->
<gravity>0 0 0</gravity>
```

### Collision Detection Fundamentals

Collision detection in Gazebo involves two main components:

1. **Collision Geometry**: Defines the shape used for collision detection (spheres, boxes, cylinders, meshes)
2. **Visual Geometry**: Defines how the object appears (may be different from collision geometry)

```xml
<model name="simple_box">
  <pose>0 0 0.5 0 0 0</pose>
  <link name="link">
    <collision name="collision">
      <geometry>
        <box>
          <size>1 1 1</size>
        </box>
      </geometry>
      <surface>
        <friction>
          <ode>
            <mu>1.0</mu>
            <mu2>1.0</mu2>
          </ode>
        </friction>
        <bounce>
          <restitution_coefficient>0.5</restitution_coefficient>
        </bounce>
      </surface>
    </collision>
    <visual name="visual">
      <geometry>
        <box>
          <size>1 1 1</size>
        </box>
      </geometry>
    </visual>
  </link>
</model>
```

## Simulating Humanoid Motion

### Humanoid Robot Models in Gazebo

Humanoid robots in Gazebo are typically represented using URDF (Unified Robot Description Format) or SDF (Simulation Description Format). These models define:

- Kinematic structure (links and joints)
- Physical properties (mass, inertia)
- Visual appearance
- Actuator properties

### Joint Control and Actuation

Humanoid robots require sophisticated joint control to achieve realistic motion. Gazebo supports various joint types:

- **Revolute**: Rotational joints (like human joints)
- **Prismatic**: Linear actuation
- **Fixed**: Rigid connections
- **Continuous**: Rotational joints without limits

```xml
<joint name="hip_joint" type="revolute">
  <parent>torso</parent>
  <child>thigh</child>
  <axis>
    <xyz>0 0 1</xyz>
    <limit>
      <lower>-1.57</lower>
      <upper>1.57</upper>
      <effort>100</effort>
      <velocity>1</velocity>
    </limit>
  </axis>
</joint>
```

### Implementing Motion Controllers

For realistic humanoid motion, you'll typically implement controllers using ROS 2 and Gazebo's plugin system:

1. **Position Controllers**: Move joints to specific positions
2. **Velocity Controllers**: Control joint velocities
3. **Effort Controllers**: Apply specific forces/torques
4. **Impedance Controllers**: Simulate compliant behavior

## Sensor Simulation Basics

### Gazebo Sensor Types

Gazebo provides various sensor simulation capabilities essential for digital twin applications:

- **Camera Sensors**: RGB, depth, and stereo cameras
- **LiDAR Sensors**: 2D and 3D laser range finders
- **IMU Sensors**: Inertial measurement units
- **Force/Torque Sensors**: Joint and link force measurements
- **GPS Sensors**: Position and velocity in world coordinates

### Adding Sensors to Your Robot

Sensors are added to robot models using the `<sensor>` tag in URDF/SDF:

```xml
<link name="sensor_link">
  <sensor name="camera_sensor" type="camera">
    <camera>
      <horizontal_fov>1.047</horizontal_fov>
      <image>
        <width>640</width>
        <height>480</height>
        <format>R8G8B8</format>
      </image>
      <clip>
        <near>0.1</near>
        <far>10</far>
      </clip>
    </camera>
  </sensor>
</link>
```

## Best Practices for Digital Twin Simulation

### Performance Optimization

1. **Physics Parameters**: Balance accuracy with performance
2. **Model Simplification**: Use simplified collision geometry where possible
3. **Update Rates**: Optimize real-time factors and update rates
4. **Level of Detail**: Adjust complexity based on simulation requirements

### Validation and Calibration

1. **Real-World Comparison**: Validate simulation behavior against physical robots
2. **Parameter Tuning**: Calibrate physical properties to match reality
3. **Sensor Accuracy**: Ensure simulated sensors match real hardware characteristics

## Summary

This chapter has introduced you to the fundamentals of physics simulation with Gazebo for digital twin applications. You've learned how to create realistic world environments, configure gravity and collision detection, simulate humanoid motion, and implement basic sensor simulation. These foundational skills form the core of your digital twin simulation capabilities.

In the next chapter, we'll explore how to create high-fidelity visual representations using Unity and synchronize them with your Gazebo physics simulation.