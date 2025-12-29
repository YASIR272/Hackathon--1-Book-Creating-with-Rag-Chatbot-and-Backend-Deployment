# Chapter 3: Navigation with Nav2

## Introduction to Navigation with Nav2 for Humanoids

Navigation with Nav2 provides the foundation for autonomous movement in robotics applications. This chapter focuses specifically on implementing navigation systems for humanoid robots, covering path planning fundamentals, navigation stacks for humanoids, and preparing bipedal movement workflows.

## Path Planning Fundamentals

### Understanding Path Planning

Path planning is the process of finding a collision-free path from a start location to a goal location. For humanoid robots, path planning must account for:

- **Bipedal Kinematics**: The unique movement constraints of two-legged locomotion
- **Stability Requirements**: Maintaining balance during navigation
- **Footstep Planning**: Specific requirements for stepping patterns
- **Dynamic Obstacles**: Moving objects in the environment

### Path Planning Algorithms

Nav2 implements several path planning algorithms optimized for different scenarios:

1. **Global Planners**: Generate optimal paths over the entire map
   - A* (A-star): Best-first search algorithm
   - Dijkstra: Uniform cost search
   - NavFn: Potential field-based approach

2. **Local Planners**: Handle immediate obstacle avoidance and path following
   - DWA (Dynamic Window Approach): Velocity-based planning
   - TEB (Timed Elastic Band): Time-optimized trajectories
   - MPC (Model Predictive Control): Control-theoretic approach

```xml
<!-- Example Nav2 configuration for humanoid navigation -->
<launch>
  <!-- Navigation stack configuration -->
  <node pkg="nav2_planner" exec="planner_server" name="planner_server">
    <param name="planner_frequency" value="1.0"/>
    <param name="default_nav_planner" value="GridBased"/>
    <param name="use_rclcpp" value="true"/>
    <param name="goal_checker.reset_tolerance" value="0.25"/>
  </node>

  <!-- Local costmap configuration for humanoid -->
  <node pkg="nav2_costmap_2d" exec="costmap_2d_node" name="local_costmap">
    <param name="update_frequency" value="5.0"/>
    <param name="publish_frequency" value="2.0"/>
    <param name="global_frame" value="odom"/>
    <param name="robot_base_frame" value="base_link"/>
    <param name="use_maximum" value="false"/>
    <!-- Humanoid-specific parameters -->
    <param name="footprint" value="[[0.3, 0.2], [0.3, -0.2], [-0.3, -0.2], [-0.3, 0.2]]"/>
    <param name="footprint_padding" value="0.05"/>
  </node>
</launch>
```

### Humanoid-Specific Path Planning Considerations

Humanoid robots require special considerations in path planning:

- **Step Size Constraints**: Maximum distance between consecutive foot placements
- **Turning Radius**: Limited ability to rotate in place
- **Stability Envelope**: Safe operational area for maintaining balance
- **Gait Patterns**: Different walking patterns for different speeds/terrains

## Navigation Stacks for Humanoids

### Adapting Nav2 for Humanoid Robots

The standard Nav2 stack needs modifications for humanoid applications:

1. **Footstep Planning**: Generate appropriate footstep sequences
2. **Stability Checks**: Verify balance during navigation
3. **Gait Adaptation**: Adjust walking patterns based on terrain
4. **Dynamic Filtering**: Account for humanoid-specific dynamics

### Humanoid Navigation Configuration

```yaml
# humanoid_navigation_params.yaml
amcl:
  ros__parameters:
    use_sim_time: false
    alpha1: 0.2
    alpha2: 0.2
    alpha3: 0.2
    alpha4: 0.2
    alpha5: 0.2
    base_frame_id: "base_link"
    beam_skip_distance: 0.5
    beam_skip_error_threshold: 0.9
    beam_skip_threshold: 0.3
    do_beamskip: false
    global_frame_id: "map"
    lambda_short: 0.1
    laser_likelihood_max_dist: 2.0
    laser_max_range: 100.0
    laser_min_range: -1.0
    laser_model_type: "likelihood_field"
    max_beams: 60
    max_particles: 2000
    min_particles: 500
    odom_frame_id: "odom"
    pf_err: 0.05
    pf_z: 0.99
    recovery_alpha_fast: 0.0
    recovery_alpha_slow: 0.0
    resample_interval: 1
    robot_model_type: "nav2_amcl::DifferentialMotionModel"
    save_pose_rate: 0.5
    set_initial_pose: false
    sigma_hit: 0.2
    tf_broadcast: true
    transform_tolerance: 1.0
    update_min_a: 0.2
    update_min_d: 0.25
    z_hit: 0.5
    z_max: 0.05
    z_rand: 0.5
    z_short: 0.05

bt_navigator:
  ros__parameters:
    use_sim_time: false
    global_frame: "map"
    robot_base_frame: "base_link"
    odom_topic: "odom"
    bt_loop_duration: 10
    default_server_timeout: 20
    # Humanoid-specific parameters
    enable_gait_adaptation: true
    stability_margin: 0.1
    max_step_length: 0.3
    min_step_length: 0.1

controller_server:
  ros__parameters:
    use_sim_time: false
    controller_frequency: 20.0
    min_x_velocity_threshold: 0.001
    min_y_velocity_threshold: 0.5
    min_theta_velocity_threshold: 0.001
    # Humanoid-specific controller parameters
    max_linear_speed: 0.5
    max_angular_speed: 0.5
    max_linear_accel: 0.25
    max_angular_accel: 0.3
    # Stability-focused parameters
    balance_margin: 0.05
    step_timing: 0.8

    # Controller plugins
    FollowPath:
      plugin: "nav2_mppi_controller::MppiController"
      time_steps: 10
      control_freq: 20.0
      discr_time: 0.05
      cmd_timeout: 1.0
      reference_smoothing_order: 1
      reference_smoothing_b: 0.1
      reference_smoothing_a: 0.1
      qp:
        max_iter: 100
        eps_abs: 1.0e-4
        eps_rel: 1.0e-4
        primal_infeasibility_tolerance: 1.0e-4
        dual_infeasibility_tolerance: 1.0e-4
        polish: true
        terminate: 100
      goal_checker:
        plugin: "nav2_controller::SimpleGoalChecker"
        xy_goal_tolerance: 0.25
        yaw_goal_tolerance: 0.25
        stateful: true
      speed_limiter:
        speed_limit_scale: 0.95

local_costmap:
  ros__parameters:
    use_sim_time: false
    global_frame: "odom"
    robot_base_frame: "base_link"
    update_frequency: 5.0
    publish_frequency: 2.0
    static_map: false
    rolling_window: true
    width: 6
    height: 6
    resolution: 0.05
    # Humanoid-specific parameters
    footprint: "[ [0.3, 0.2], [0.3, -0.2], [-0.3, -0.2], [-0.3, 0.2] ]"
    footprint_padding: 0.05
    inflation_radius: 0.55
    cost_scaling_factor: 3.0
    map_topic: "map"
    always_send_full_costmap: true
    observation_sources: scan
    scan:
      topic: "/scan"
      max_obstacle_height: 2.0
      clearing: true
      marking: true
      data_type: "LaserScan"
      raytrace_max_range: 3.0
      raytrace_min_range: 0.0
      obstacle_max_range: 2.5
      obstacle_min_range: 0.0

global_costmap:
  ros__parameters:
    use_sim_time: false
    global_frame: "map"
    robot_base_frame: "base_link"
    update_frequency: 1.0
    publish_frequency: 1.0
    static_map: true
    rolling_window: false
    # Humanoid-specific parameters
    footprint: "[ [0.3, 0.2], [0.3, -0.2], [-0.3, -0.2], [-0.3, 0.2] ]"
    footprint_padding: 0.05
    inflation_radius: 0.55
    cost_scaling_factor: 3.0
    map_topic: "map"
    always_send_full_costmap: true
    observation_sources: scan
    scan:
      topic: "/scan"
      max_obstacle_height: 2.0
      clearing: true
      marking: true
      data_type: "LaserScan"
      raytrace_max_range: 3.0
      raytrace_min_range: 0.0
      obstacle_max_range: 2.5
      obstacle_min_range: 0.0

planner_server:
  ros__parameters:
    expected_planner_frequency: 20.0
    planner_plugins: ["GridBased"]
    GridBased:
      plugin: "nav2_navfn_planner::NavfnPlanner"
      tolerance: 0.5
      use_astar: false
      allow_unknown: true
      # Humanoid-specific parameters
      step_size: 0.025
      min_distance_from_robot: 0.15

behavior_server:
  ros__parameters:
    costmap_topic: "local_costmap/costmap_raw"
    footprint_topic: "local_costmap/published_footprint"
    cycle_frequency: 10.0
    behavior_plugins: ["spin", "backup", "drive_on_heading", "wait"]
    spin:
      plugin: "nav2_behaviors::Spin"
      # Humanoid-specific parameters
      spin_dist: 1.57
      linear_steps: 10
      linear_step_size: 0.1
    backup:
      plugin: "nav2_behaviors::BackUp"
      backup_dist: -0.15
      backup_speed: 0.05
      sim_time: 2.0
      linear_acceleration: 0.1
      threshold_dist: 0.01
    drive_on_heading:
      plugin: "nav2_behaviors::DriveOnHeading"
      sim_time: 5.0
      linear_velocity: 0.1
      linear_acceleration: 0.1
      heading_threshold: 0.1
      forward_sampling_distance: 0.1
      backward_sampling_distance: 0.1
    wait:
      plugin: "nav2_behaviors::Wait"
      wait_duration: 1s

waypoint_follower:
  ros__parameters:
    loop_rate: 20
    stop_on_failure: false
    waypoint_task_executor_plugin: "wait_at_waypoint"
    wait_at_waypoint:
      plugin: "nav2_waypoint_follower::WaitAtWaypoint"
      enabled: true
      waypoint_pause_duration: 200

## Preparing Bipedal Movement Workflows

### Understanding Bipedal Locomotion

Bipedal movement requires special considerations for navigation:

1. **Gait Planning**: Sequencing of steps for stable walking
2. **Balance Control**: Maintaining stability during movement
3. **Footstep Planning**: Placement of feet for safe navigation
4. **Dynamic Stability**: Adjusting to terrain and obstacles

### Gait Patterns for Navigation

Different gait patterns are used for different navigation scenarios:

- **Static Walk**: Slow, stable walking with continuous support
- **Dynamic Walk**: Faster walking with controlled falling
- **Stepping**: Careful placement for challenging terrain
- **Turning Gaits**: Specialized patterns for rotation

```python
# Example bipedal navigation controller
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from nav_msgs.msg import Path
from sensor_msgs.msg import JointState
import numpy as np
from scipy.spatial.transform import Rotation as R


class BipedalNavigationController(Node):
    """
    Navigation controller for bipedal robots with gait planning
    """

    def __init__(self):
        super().__init__('bipedal_nav_controller')

        # Publishers and subscribers
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.joint_cmd_pub = self.create_publisher(JointState, 'joint_commands', 10)

        self.goal_sub = self.create_subscription(
            PoseStamped, 'goal_pose', self.goal_callback, 10
        )

        # Bipedal-specific parameters
        self.step_length = 0.3  # meters
        self.step_width = 0.2   # meters (distance between feet)
        self.step_height = 0.05 # meters (foot clearance)
        self.step_duration = 0.8 # seconds

        # State variables
        self.current_gait = "static_walk"
        self.foot_positions = {"left": [0, 0.1, 0], "right": [0, -0.1, 0]}
        self.balance_state = "stable"

        # Initialize gait planner
        self.gait_planner = GaitPlanner()

        self.get_logger().info('Bipedal Navigation Controller initialized')

    def goal_callback(self, msg: PoseStamped):
        """Handle navigation goal"""
        # Plan path to goal
        path = self.plan_path_to_goal(msg.pose)

        # Generate gait sequence for path
        gait_sequence = self.gait_planner.plan_gait_sequence(path)

        # Execute navigation with appropriate gait
        self.execute_navigation(gait_sequence)

    def plan_path_to_goal(self, goal_pose):
        """Plan collision-free path to goal"""
        # This would interface with Nav2 path planner
        # For now, return a simple path
        return [goal_pose]

    def execute_navigation(self, gait_sequence):
        """Execute navigation using planned gait sequence"""
        for step in gait_sequence:
            self.execute_step(step)

    def execute_step(self, step):
        """Execute a single step in the gait sequence"""
        # Calculate required body movement for step
        body_translation = step["body_translation"]
        body_rotation = step["body_rotation"]

        # Calculate foot placement
        foot_placement = step["foot_placement"]

        # Execute coordinated movement
        self.perform_coordinated_step(
            body_translation, body_rotation, foot_placement
        )

    def perform_coordinated_step(self, body_trans, body_rot, foot_placement):
        """Perform coordinated body and foot movement"""
        # Move body to position foot
        self.move_body(body_trans, body_rot)

        # Lift swing foot
        self.lift_foot(foot_placement["swing_foot"], self.step_height)

        # Move swing foot to target position
        self.move_foot(foot_placement["swing_foot"], foot_placement["target_pos"])

        # Place swing foot down
        self.place_foot(foot_placement["swing_foot"])

        # Shift weight to new stance foot
        self.shift_weight(foot_placement["swing_foot"])

    def move_body(self, translation, rotation):
        """Move robot body"""
        cmd = Twist()
        cmd.linear.x = translation[0] / self.step_duration
        cmd.linear.y = translation[1] / self.step_duration
        cmd.linear.z = translation[2] / self.step_duration
        cmd.angular.z = rotation / self.step_duration

        self.cmd_vel_pub.publish(cmd)

    def lift_foot(self, foot_name, height):
        """Lift specified foot to clearance height"""
        # Implementation for lifting foot
        pass

    def move_foot(self, foot_name, target_pos):
        """Move foot to target position"""
        # Implementation for foot movement
        pass

    def place_foot(self, foot_name):
        """Place foot down"""
        # Implementation for foot placement
        pass

    def shift_weight(self, new_stance_foot):
        """Shift weight to new stance foot"""
        # Implementation for weight shifting
        pass


class GaitPlanner:
    """
    Plan gait sequences for bipedal navigation
    """

    def __init__(self):
        self.gait_patterns = {
            "static_walk": self.plan_static_walk,
            "dynamic_walk": self.plan_dynamic_walk,
            "stepping": self.plan_stepping
        }

    def plan_gait_sequence(self, path):
        """Plan gait sequence for given path"""
        # Determine appropriate gait based on terrain and speed requirements
        terrain_analysis = self.analyze_terrain(path)

        if terrain_analysis["roughness"] > 0.5:
            gait_type = "stepping"
        elif terrain_analysis["slope"] > 0.2:
            gait_type = "static_walk"
        else:
            gait_type = "dynamic_walk"

        return self.gait_patterns[gait_type](path, terrain_analysis)

    def plan_static_walk(self, path, terrain_analysis):
        """Plan static walk gait sequence"""
        # Static walk: slow, stable, with continuous support
        steps = []

        for waypoint in path:
            step = {
                "body_translation": self.calculate_body_translation(waypoint),
                "body_rotation": self.calculate_body_rotation(waypoint),
                "foot_placement": self.calculate_foot_placement("static")
            }
            steps.append(step)

        return steps

    def plan_dynamic_walk(self, path, terrain_analysis):
        """Plan dynamic walk gait sequence"""
        # Dynamic walk: faster with controlled falling
        steps = []

        for waypoint in path:
            step = {
                "body_translation": self.calculate_body_translation(waypoint, dynamic=True),
                "body_rotation": self.calculate_body_rotation(waypoint),
                "foot_placement": self.calculate_foot_placement("dynamic")
            }
            steps.append(step)

        return steps

    def plan_stepping(self, path, terrain_analysis):
        """Plan stepping gait sequence for challenging terrain"""
        # Stepping: careful placement for obstacles and uneven terrain
        steps = []

        for waypoint in path:
            step = {
                "body_translation": self.calculate_body_translation(waypoint, careful=True),
                "body_rotation": self.calculate_body_rotation(waypoint),
                "foot_placement": self.calculate_foot_placement("stepping")
            }
            steps.append(step)

        return steps

    def calculate_body_translation(self, waypoint, dynamic=False, careful=False):
        """Calculate required body translation for step"""
        # Implementation for calculating body movement
        return [0.3, 0.0, 0.0]  # Example translation

    def calculate_body_rotation(self, waypoint):
        """Calculate required body rotation for step"""
        # Implementation for calculating body rotation
        return 0.0  # Example rotation

    def calculate_foot_placement(self, gait_type):
        """Calculate foot placement for gait type"""
        # Implementation for calculating foot placement
        return {
            "swing_foot": "left",
            "target_pos": [0.3, 0.1, 0.0]
        }


def main():
    """Main function to run bipedal navigation controller"""
    rclpy.init()

    controller = BipedalNavigationController()

    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## Navigation Safety and Validation

### Safety Considerations for Humanoid Navigation

When implementing navigation for humanoid robots, safety is paramount:

1. **Stability Monitoring**: Continuously check balance margins
2. **Emergency Stop**: Implement immediate stopping when balance is compromised
3. **Terrain Validation**: Verify terrain is suitable for bipedal locomotion
4. **Fallback Behaviors**: Safe stopping procedures when navigation fails

### Validation Strategies

To ensure safe navigation:

1. **Simulation Testing**: Extensive testing in simulation before real-world deployment
2. **Progressive Complexity**: Gradually increase difficulty of navigation tasks
3. **Balance Monitoring**: Real-time assessment of stability margins
4. **Human Oversight**: Maintain ability for human intervention

## Summary

This chapter has covered navigation with Nav2 specifically adapted for humanoid robots. You've learned about path planning fundamentals, how to configure Nav2 for humanoid-specific requirements, and how to prepare bipedal movement workflows. The combination of appropriate path planning algorithms, humanoid-specific parameters, and careful gait planning enables safe and effective navigation for bipedal robots.

The navigation stack provides the final component of the AI-robot brain, completing the perception-action loop that enables autonomous humanoid robot operation.