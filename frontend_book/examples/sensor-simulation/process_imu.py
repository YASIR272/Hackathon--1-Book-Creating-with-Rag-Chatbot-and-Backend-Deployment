import numpy as np
from sensor_msgs.msg import Imu
from tf.transformations import euler_from_quaternion
import rospy

class IMUProcessor:
    def __init__(self):
        self.imu_sub = rospy.Subscriber('/imu_data', Imu, self.imu_callback)
        self.orientation = None
        self.angular_velocity = None
        self.linear_acceleration = None
        self.orientation_euler = None

    def imu_callback(self, data):
        # Extract orientation (quaternion)
        self.orientation = [
            data.orientation.x,
            data.orientation.y,
            data.orientation.z,
            data.orientation.w
        ]

        # Extract angular velocity
        self.angular_velocity = [
            data.angular_velocity.x,
            data.angular_velocity.y,
            data.angular_velocity.z
        ]

        # Extract linear acceleration
        self.linear_acceleration = [
            data.linear_acceleration.x,
            data.linear_acceleration.y,
            data.linear_acceleration.z
        ]

        # Convert quaternion to Euler angles
        if self.orientation:
            self.orientation_euler = euler_from_quaternion(self.orientation)

    def get_robot_pose(self):
        """Get robot pose from IMU data (relative to initial position)"""
        if self.orientation_euler:
            roll, pitch, yaw = self.orientation_euler
            return {
                'roll': roll,
                'pitch': pitch,
                'yaw': yaw
            }
        return None

    def integrate_angular_velocity(self, dt):
        """Integrate angular velocity to estimate orientation change"""
        if self.angular_velocity:
            delta_orientation = np.array(self.angular_velocity) * dt
            return delta_orientation
        return np.zeros(3)