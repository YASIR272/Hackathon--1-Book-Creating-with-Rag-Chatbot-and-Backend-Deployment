#!/usr/bin/env python3
"""
Nav2 navigation stack for humanoid robots
This script demonstrates how to configure and use Nav2 specifically for bipedal robots
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import Path, Odometry
from sensor_msgs.msg import LaserScan, Imu
from tf2_ros import TransformListener, Buffer
from visualization_msgs.msg import MarkerArray
import numpy as np
import math
from enum import Enum
from typing import List, Tuple, Optional


class GaitType(Enum):
    """Enumeration of gait types for humanoid navigation"""
    STATIC_WALK = "static_walk"
    DYNAMIC_WALK = "dynamic_walk"
    STEPPING = "stepping"
    TURNING = "turning"


class BipedalPathFollower(Node):
    """
    Path follower specifically designed for bipedal robots with gait adaptation
    """

    def __init__(self):
        super().__init__('bipedal_path_follower')

        # Parameters for bipedal navigation
        self.declare_parameters(
            namespace='',
            parameters=[
                ('step_length', 0.3),
                ('step_width', 0.2),
                ('step_height', 0.05),
                ('step_duration', 0.8),
                ('balance_margin', 0.05),
                ('max_linear_speed', 0.5),
                ('max_angular_speed', 0.5),
                ('goal_tolerance', 0.25),
                ('path_tolerance', 0.5),
                ('control_frequency', 20.0)
            ]
        )

        # Get parameters
        self.step_length = self.get_parameter('step_length').value
        self.step_width = self.get_parameter('step_width').value
        self.step_height = self.get_parameter('step_height').value
        self.step_duration = self.get_parameter('step_duration').value
        self.balance_margin = self.get_parameter('balance_margin').value
        self.max_linear_speed = self.get_parameter('max_linear_speed').value
        self.max_angular_speed = self.get_parameter('max_angular_speed').value
        self.goal_tolerance = self.get_parameter('goal_tolerance').value
        self.path_tolerance = self.get_parameter('path_tolerance').value
        self.control_frequency = self.get_parameter('control_frequency').value

        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.path_pub = self.create_publisher(Path, 'current_path', 10)
        self.marker_pub = self.create_publisher(MarkerArray, 'navigation_markers', 10)

        # Subscribers
        self.path_sub = self.create_subscription(
            Path, 'plan', self.path_callback, 10
        )
        self.odom_sub = self.create_subscription(
            Odometry, 'odom', self.odom_callback, 10
        )
        self.imu_sub = self.create_subscription(
            Imu, 'imu/data', self.imu_callback, 10
        )
        self.scan_sub = self.create_subscription(
            LaserScan, 'scan', self.scan_callback, 10
        )

        # Initialize state variables
        self.current_path = []
        self.current_waypoint_idx = 0
        self.current_pose = None
        self.current_twist = None
        self.current_gait = GaitType.STATIC_WALK
        self.balance_state = "stable"
        self.is_navigating = False

        # Initialize TF listener for pose transforms
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # Timer for control loop
        self.control_timer = self.create_timer(
            1.0 / self.control_frequency, self.control_loop
        )

        self.get_logger().info('Bipedal Path Follower initialized')

    def path_callback(self, msg: Path):
        """Handle new path from global planner"""
        self.current_path = msg.poses
        self.current_waypoint_idx = 0
        self.is_navigating = True

        # Analyze path to determine appropriate gait
        self.current_gait = self.analyze_path_for_gait(msg.poses)

        self.get_logger().info(
            f'Received new path with {len(msg.poses)} waypoints, '
            f'using {self.current_gait.value} gait'
        )

    def odom_callback(self, msg: Odometry):
        """Handle odometry updates"""
        self.current_pose = msg.pose.pose
        self.current_twist = msg.twist.twist

    def imu_callback(self, msg: Imu):
        """Handle IMU updates for balance monitoring"""
        # Extract angular velocity and linear acceleration
        angular_vel = np.array([
            msg.angular_velocity.x,
            msg.angular_velocity.y,
            msg.angular_velocity.z
        ])

        linear_acc = np.array([
            msg.linear_acceleration.x,
            msg.linear_acceleration.y,
            msg.linear_acceleration.z
        ])

        # Calculate balance metrics
        self.balance_state = self.calculate_balance_state(angular_vel, linear_acc)

    def scan_callback(self, msg: LaserScan):
        """Handle laser scan updates for obstacle detection"""
        # Check for obstacles in path
        if self.is_navigating:
            obstacles = self.detect_obstacles_in_path(msg)
            if obstacles:
                self.handle_obstacles(obstacles)

    def calculate_balance_state(self, angular_vel: np.ndarray, linear_acc: np.ndarray) -> str:
        """Calculate current balance state based on IMU data"""
        # Calculate angular velocity magnitude
        ang_vel_mag = np.linalg.norm(angular_vel)

        # Calculate linear acceleration magnitude
        lin_acc_mag = np.linalg.norm(linear_acc)

        # Define thresholds for balance state
        if ang_vel_mag > 0.5 or lin_acc_mag > 10.0:
            return "unstable"
        elif ang_vel_mag > 0.2 or lin_acc_mag > 5.0:
            return "caution"
        else:
            return "stable"

    def analyze_path_for_gait(self, poses: List[PoseStamped]) -> GaitType:
        """Analyze path to determine appropriate gait type"""
        if len(poses) < 2:
            return GaitType.STATIC_WALK

        # Calculate path characteristics
        total_distance = 0.0
        max_curvature = 0.0

        for i in range(1, len(poses)):
            # Calculate distance between consecutive poses
            dx = poses[i].pose.position.x - poses[i-1].pose.position.x
            dy = poses[i].pose.position.y - poses[i-1].pose.position.y
            dist = math.sqrt(dx*dx + dy*dy)
            total_distance += dist

            # Calculate curvature (simplified)
            if i > 1:
                prev_dx = poses[i-1].pose.position.x - poses[i-2].pose.position.x
                prev_dy = poses[i-1].pose.position.y - poses[i-2].pose.position.y

                # Calculate angle change
                angle1 = math.atan2(prev_dy, prev_dx)
                angle2 = math.atan2(dy, dx)
                angle_diff = abs(angle2 - angle1)

                curvature = angle_diff / max(dist, 0.1)  # Avoid division by zero
                max_curvature = max(max_curvature, curvature)

        # Determine gait based on path characteristics
        if max_curvature > 0.5:  # High curvature path
            return GaitType.STEPPING
        elif total_distance > 5.0:  # Long path, can use dynamic walk
            return GaitType.DYNAMIC_WALK
        else:  # Short path, use static walk for precision
            return GaitType.STATIC_WALK

    def detect_obstacles_in_path(self, scan_msg: LaserScan) -> List[Tuple[float, float]]:
        """Detect obstacles in the current path"""
        obstacles = []

        # Convert scan ranges to polar coordinates
        angle_min = scan_msg.angle_min
        angle_increment = scan_msg.angle_increment

        for i, range_val in enumerate(scan_msg.ranges):
            if not (scan_msg.range_min <= range_val <= scan_msg.range_max):
                continue  # Invalid range

            angle = angle_min + i * angle_increment

            # Convert to Cartesian coordinates (relative to robot)
            x = range_val * math.cos(angle)
            y = range_val * math.sin(angle)

            # Check if obstacle is in path corridor
            path_corridor_width = self.step_width * 2  # Twice step width
            if abs(y) < path_corridor_width / 2 and 0 < x < 2.0:
                obstacles.append((x, y))

        return obstacles

    def handle_obstacles(self, obstacles: List[Tuple[float, float]]):
        """Handle detected obstacles in path"""
        # For now, just log the obstacles
        self.get_logger().warn(f'Detected {len(obstacles)} obstacles in path')

        # In a real implementation, this would replan or adjust gait
        if self.balance_state == "stable":
            # Slow down to be more cautious
            self.adjust_speed_factor(0.5)

    def adjust_speed_factor(self, factor: float):
        """Adjust navigation speed by factor"""
        # This would affect the step timing and speed parameters
        adjusted_step_duration = self.step_duration / factor
        self.get_logger().info(f'Adjusting speed: factor={factor}, new duration={adjusted_step_duration}')

    def control_loop(self):
        """Main control loop for path following"""
        if not self.is_navigating or not self.current_path or not self.current_pose:
            return

        # Get current target waypoint
        if self.current_waypoint_idx >= len(self.current_path):
            # Reached end of path
            self.stop_navigation()
            return

        target_pose = self.current_path[self.current_waypoint_idx].pose

        # Calculate distance to target
        dx = target_pose.position.x - self.current_pose.position.x
        dy = target_pose.position.y - self.current_pose.position.y
        distance_to_target = math.sqrt(dx*dx + dy*dy)

        # Check if reached current waypoint
        if distance_to_target < self.goal_tolerance:
            self.current_waypoint_idx += 1
            if self.current_waypoint_idx >= len(self.current_path):
                self.get_logger().info('Reached final goal')
                self.stop_navigation()
                return
            else:
                # Update target to next waypoint
                target_pose = self.current_path[self.current_waypoint_idx].pose
                dx = target_pose.position.x - self.current_pose.position.x
                dy = target_pose.position.y - self.current_pose.position.y
                distance_to_target = math.sqrt(dx*dx + dy*dy)

        # Calculate required velocity based on gait and balance state
        cmd_vel = self.calculate_velocity_command(dx, dy, distance_to_target)

        # Publish velocity command
        self.cmd_vel_pub.publish(cmd_vel)

        # Check if off-path (requires replanning)
        cross_track_error = self.calculate_cross_track_error()
        if cross_track_error > self.path_tolerance:
            self.request_path_replan()

    def calculate_velocity_command(self, dx: float, dy: float, distance: float) -> Twist:
        """Calculate velocity command based on current state"""
        cmd = Twist()

        # Calculate desired direction
        angle_to_target = math.atan2(dy, dx)

        # Get current robot orientation (simplified - in real implementation, get from pose)
        current_yaw = 0.0  # This would come from current pose orientation

        # Calculate angular error
        angle_error = angle_to_target - current_yaw
        # Normalize angle to [-pi, pi]
        while angle_error > math.pi:
            angle_error -= 2 * math.pi
        while angle_error < -math.pi:
            angle_error += 2 * math.pi

        # PID-like control for angular velocity
        angular_kp = 1.0
        cmd.angular.z = max(-self.max_angular_speed,
                           min(self.max_angular_speed,
                               angular_kp * angle_error))

        # Calculate linear velocity based on distance and gait
        if distance < 0.5:  # Close to target, slow down
            linear_vel = max(0.1, min(self.max_linear_speed * 0.3, distance * 0.5))
        else:
            linear_vel = self.max_linear_speed * 0.7  # Use 70% of max for safety

        # Adjust for balance state
        if self.balance_state == "unstable":
            linear_vel *= 0.3  # Slow down significantly
        elif self.balance_state == "caution":
            linear_vel *= 0.6  # Moderate slowdown

        cmd.linear.x = linear_vel

        return cmd

    def calculate_cross_track_error(self) -> float:
        """Calculate cross-track error from current position to path"""
        if not self.current_path or not self.current_pose or len(self.current_path) < 2:
            return 0.0

        # Simplified: calculate distance to closest segment in path
        min_distance = float('inf')

        for i in range(len(self.current_path) - 1):
            seg_start = self.current_path[i].pose.position
            seg_end = self.current_path[i+1].pose.position

            # Calculate distance from current position to line segment
            distance = self.point_to_segment_distance(
                self.current_pose.position,
                seg_start,
                seg_end
            )
            min_distance = min(min_distance, distance)

        return min_distance if min_distance != float('inf') else 0.0

    def point_to_segment_distance(self, point, seg_start, seg_end) -> float:
        """Calculate distance from point to line segment"""
        # Vector from segment start to point
        px = point.x - seg_start.x
        py = point.y - seg_start.y

        # Vector for segment
        dx = seg_end.x - seg_start.x
        dy = seg_end.y - seg_start.y

        # Length squared of segment
        length_sq = dx*dx + dy*dy

        if length_sq == 0:
            # Segment is a point
            return math.sqrt(px*px + py*py)

        # Parameter for closest point on infinite line
        t = max(0.0, min(1.0, (px*dx + py*dy) / length_sq))

        # Closest point on segment
        closest_x = seg_start.x + t * dx
        closest_y = seg_start.y + t * dy

        # Distance to closest point
        dist_x = point.x - closest_x
        dist_y = point.y - closest_y

        return math.sqrt(dist_x*dist_x + dist_y*dist_y)

    def request_path_replan(self):
        """Request path replanning due to navigation issues"""
        self.get_logger().info('Requesting path replan due to navigation error')

    def stop_navigation(self):
        """Stop navigation and reset state"""
        # Publish zero velocity
        stop_cmd = Twist()
        self.cmd_vel_pub.publish(stop_cmd)

        self.is_navigating = False
        self.current_path = []
        self.current_waypoint_idx = 0

        self.get_logger().info('Navigation stopped')


def main():
    """Main function to run the bipedal navigation stack"""
    rclpy.init()

    try:
        path_follower = BipedalPathFollower()

        # Spin the node
        rclpy.spin(path_follower)
    except KeyboardInterrupt:
        pass
    finally:
        path_follower.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()