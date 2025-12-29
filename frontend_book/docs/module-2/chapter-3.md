# Chapter 3: Simulated Sensors for Perception

## Introduction to Sensor Simulation in Digital Twins

Sensor simulation is a critical component of digital twin environments, providing realistic data streams that mirror physical sensor capabilities. This chapter covers LiDAR, depth cameras, and IMUs, along with sensor data pipelines and preparation for AI perception model training.

## LiDAR Sensor Simulation

### Understanding LiDAR in Simulation

LiDAR (Light Detection and Ranging) sensors provide 3D point cloud data essential for navigation, mapping, and obstacle detection. In simulation, LiDAR sensors generate realistic point clouds that match real hardware characteristics:

- **Range**: Detection distance capabilities
- **Resolution**: Angular resolution and point density
- **Field of View**: Horizontal and vertical coverage
- **Update Rate**: Measurement frequency

### Configuring LiDAR Sensors in Gazebo

```xml
<sensor name="lidar_sensor" type="ray">
  <ray>
    <scan>
      <horizontal>
        <samples>640</samples>
        <resolution>1</resolution>
        <min_angle>-1.570796</min_angle> <!-- -90 degrees -->
        <max_angle>1.570796</max_angle>   <!-- 90 degrees -->
      </horizontal>
      <vertical>
        <samples>16</samples>
        <resolution>1</resolution>
        <min_angle>-0.349066</min_angle> <!-- -20 degrees -->
        <max_angle>0.349066</max_angle>   <!-- 20 degrees -->
      </vertical>
    </scan>
    <range>
      <min>0.1</min>
      <max>30.0</max>
      <resolution>0.01</resolution>
    </range>
  </ray>
  <plugin name="lidar_controller" filename="libRayPlugin.so">
    <alwaysOn>true</alwaysOn>
    <updateRate>10</updateRate>
    <topic>laser_scan</topic>
    <frameName>lidar_frame</frameName>
  </plugin>
</sensor>
```

### Processing LiDAR Data

LiDAR data requires specific processing for AI applications:

```python
import numpy as np
import sensor_msgs.point_cloud2 as pc2
from sensor_msgs.msg import PointCloud2
import rospy

class LiDARProcessor:
    def __init__(self):
        self.lidar_sub = rospy.Subscriber('/lidar_scan', PointCloud2, self.lidar_callback)
        self.point_cloud = None

    def lidar_callback(self, data):
        # Convert PointCloud2 to numpy array
        points = []
        for point in pc2.read_points(data, field_names=("x", "y", "z"), skip_nans=True):
            points.append([point[0], point[1], point[2]])

        self.point_cloud = np.array(points)

    def get_occupancy_grid(self, resolution=0.1):
        """Convert point cloud to 2D occupancy grid for navigation"""
        if self.point_cloud is None:
            return None

        # Calculate grid dimensions
        min_x, min_y = np.min(self.point_cloud[:, :2], axis=0)
        max_x, max_y = np.max(self.point_cloud[:, :2], axis=0)

        grid_width = int((max_x - min_x) / resolution)
        grid_height = int((max_y - min_y) / resolution)

        occupancy_grid = np.zeros((grid_height, grid_width))

        # Fill grid with obstacles
        for point in self.point_cloud:
            x_idx = int((point[0] - min_x) / resolution)
            y_idx = int((point[1] - min_y) / resolution)

            if 0 <= x_idx < grid_width and 0 <= y_idx < grid_height:
                occupancy_grid[y_idx, x_idx] = 1  # Mark as occupied

        return occupancy_grid
```

## Depth Camera Simulation

### Depth Camera Configuration

Depth cameras provide RGB-D data crucial for 3D perception tasks. Configure depth cameras with appropriate parameters:

```xml
<sensor name="depth_camera" type="depth">
  <camera>
    <horizontal_fov>1.047</horizontal_fov> <!-- 60 degrees -->
    <image>
      <width>640</width>
      <height>480</height>
      <format>R8G8B8</format>
    </image>
    <clip>
      <near>0.1</near>
      <far>10.0</far>
    </clip>
  </camera>
  <plugin name="camera_controller" filename="libDepthCameraPlugin.so">
    <alwaysOn>true</alwaysOn>
    <updateRate>30</updateRate>
    <topic>depth_image</topic>
    <frameName>depth_camera_frame</frameName>
  </plugin>
</sensor>
```

### Processing Depth Camera Data

Depth camera data includes both RGB and depth information:

```python
import cv2
import numpy as np
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import rospy

class DepthCameraProcessor:
    def __init__(self):
        self.bridge = CvBridge()
        self.rgb_sub = rospy.Subscriber('/camera/rgb/image_raw', Image, self.rgb_callback)
        self.depth_sub = rospy.Subscriber('/camera/depth/image_raw', Image, self.depth_callback)

        self.rgb_image = None
        self.depth_image = None

    def rgb_callback(self, data):
        try:
            self.rgb_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
        except CvBridgeError as e:
            print(e)

    def depth_callback(self, data):
        try:
            # Depth image is usually in 16UC1 or 32FC1 format
            self.depth_image = self.bridge.imgmsg_to_cv2(data, "32FC1")
        except CvBridgeError as e:
            print(e)

    def get_point_cloud_from_depth(self, camera_info):
        """Generate 3D point cloud from depth image"""
        if self.rgb_image is None or self.depth_image is None:
            return None

        # Camera intrinsic parameters
        fx = camera_info.K[0]  # Focal length x
        fy = camera_info.K[4]  # Focal length y
        cx = camera_info.K[2]  # Principal point x
        cy = camera_info.K[5]  # Principal point y

        height, width = self.depth_image.shape
        points = []

        for v in range(height):
            for u in range(width):
                depth = self.depth_image[v, u]

                if depth > 0:  # Valid depth
                    # Convert pixel coordinates to 3D world coordinates
                    x = (u - cx) * depth / fx
                    y = (v - cy) * depth / fy
                    z = depth

                    # Get RGB color for the point
                    if u < self.rgb_image.shape[1] and v < self.rgb_image.shape[0]:
                        color = self.rgb_image[v, u]
                        points.append([x, y, z, color[0], color[1], color[2]])

        return np.array(points)
```

## IMU Sensor Simulation

### IMU Configuration and Data

Inertial Measurement Units (IMUs) provide crucial information about robot orientation, acceleration, and angular velocity:

```xml
<sensor name="imu_sensor" type="imu">
  <imu>
    <angular_velocity>
      <x>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.001</stddev>
        </noise>
      </x>
      <y>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.001</stddev>
        </noise>
      </y>
      <z>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.001</stddev>
        </noise>
      </z>
    </angular_velocity>
    <linear_acceleration>
      <x>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.017</stddev>
        </noise>
      </x>
      <y>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.017</stddev>
        </noise>
      </y>
      <z>
        <noise type="gaussian">
          <mean>0.0</mean>
          <stddev>0.017</stddev>
        </noise>
      </z>
    </linear_acceleration>
  </imu>
  <plugin name="imu_controller" filename="libImuPlugin.so">
    <alwaysOn>true</alwaysOn>
    <updateRate>100</updateRate>
    <topic>imu_data</topic>
  </plugin>
</sensor>
```

### Processing IMU Data for Robot State Estimation

IMU data is essential for robot state estimation and control:

```python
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
```

## Sensor Data Pipelines

### Creating Robust Data Pipelines

Sensor data pipelines ensure reliable data flow from simulation to AI applications:

```python
import rospy
import threading
from queue import Queue
from sensor_msgs.msg import PointCloud2, Image, Imu
from std_msgs.msg import Header

class SensorDataPipeline:
    def __init__(self):
        # Initialize queues for different sensor types
        self.lidar_queue = Queue(maxsize=10)
        self.camera_queue = Queue(maxsize=10)
        self.imu_queue = Queue(maxsize=10)

        # Initialize subscribers
        self.lidar_sub = rospy.Subscriber('/lidar_scan', PointCloud2, self.lidar_callback)
        self.rgb_sub = rospy.Subscriber('/camera/rgb/image_raw', Image, self.rgb_callback)
        self.imu_sub = rospy.Subscriber('/imu_data', Imu, self.imu_callback)

        # Start processing threads
        self.lidar_thread = threading.Thread(target=self.process_lidar_data)
        self.camera_thread = threading.Thread(target=self.process_camera_data)
        self.imu_thread = threading.Thread(target=self.process_imu_data)

        self.running = True

    def lidar_callback(self, data):
        try:
            self.lidar_queue.put(data, block=False)
        except:
            # Queue full, drop oldest data
            try:
                self.lidar_queue.get_nowait()
                self.lidar_queue.put(data, block=False)
            except:
                pass  # Still full, drop data

    def rgb_callback(self, data):
        try:
            self.camera_queue.put(data, block=False)
        except:
            # Queue full, drop oldest data
            try:
                self.camera_queue.get_nowait()
                self.camera_queue.put(data, block=False)
            except:
                pass  # Still full, drop data

    def imu_callback(self, data):
        try:
            self.imu_queue.put(data, block=False)
        except:
            # Queue full, drop oldest data
            try:
                self.imu_queue.get_nowait()
                self.imu_queue.put(data, block=False)
            except:
                pass  # Still full, drop data

    def process_lidar_data(self):
        while self.running:
            if not self.lidar_queue.empty():
                data = self.lidar_queue.get()
                # Process lidar data for AI perception
                processed_data = self.process_point_cloud(data)
                # Publish processed data to AI models
                self.publish_for_ai(processed_data, 'lidar')

    def process_camera_data(self):
        while self.running:
            if not self.camera_queue.empty():
                data = self.camera_queue.get()
                # Process camera data for AI perception
                processed_data = self.process_camera_frame(data)
                # Publish processed data to AI models
                self.publish_for_ai(processed_data, 'camera')

    def process_imu_data(self):
        while self.running:
            if not self.imu_queue.empty():
                data = self.imu_queue.get()
                # Process IMU data for AI perception
                processed_data = self.process_imu_frame(data)
                # Publish processed data to AI models
                self.publish_for_ai(processed_data, 'imu')

    def process_point_cloud(self, point_cloud_msg):
        # Convert and process point cloud data
        # Implementation depends on specific requirements
        return point_cloud_msg

    def process_camera_frame(self, image_msg):
        # Convert and process camera frame
        # Implementation depends on specific requirements
        return image_msg

    def process_imu_frame(self, imu_msg):
        # Convert and process IMU data
        # Implementation depends on specific requirements
        return imu_msg

    def publish_for_ai(self, data, sensor_type):
        # Publish processed data to topics consumed by AI models
        pub = rospy.Publisher(f'/ai_input/{sensor_type}', type(data), queue_size=1)
        pub.publish(data)

    def stop(self):
        self.running = False
```

### Data Synchronization and Timestamping

Proper synchronization is crucial for multi-sensor AI applications:

```python
from collections import defaultdict
import time

class MultiSensorSynchronizer:
    def __init__(self, max_time_diff=0.01):  # 10ms tolerance
        self.max_time_diff = max_time_diff
        self.sensor_buffers = defaultdict(list)
        self.sync_callback = None

    def add_sensor_data(self, sensor_type, data, timestamp):
        # Add data to buffer
        self.sensor_buffers[sensor_type].append((data, timestamp))

        # Check for synchronization opportunities
        self.check_synchronization()

    def check_synchronization(self):
        # Check if we have data from all required sensors within time tolerance
        if not self.sensor_buffers['lidar'] or not self.sensor_buffers['camera'] or not self.sensor_buffers['imu']:
            return  # Not all sensor types have data yet

        # Find closest timestamps across sensor types
        lidar_data, lidar_time = self.sensor_buffers['lidar'][0]
        camera_data, camera_time = self.sensor_buffers['camera'][0]
        imu_data, imu_time = self.sensor_buffers['imu'][0]

        # Check if timestamps are within tolerance
        if (abs(lidar_time - camera_time) < self.max_time_diff and
            abs(lidar_time - imu_time) < self.max_time_diff and
            abs(camera_time - imu_time) < self.max_time_diff):

            # Remove synchronized data from buffers
            self.sensor_buffers['lidar'].pop(0)
            self.sensor_buffers['camera'].pop(0)
            self.sensor_buffers['imu'].pop(0)

            # Call synchronization callback
            if self.sync_callback:
                self.sync_callback({
                    'lidar': lidar_data,
                    'camera': camera_data,
                    'imu': imu_data
                }, lidar_time)  # Use lidar time as reference
```

## Preparing Data for AI Perception Models

### Data Format Conversion

AI models often require specific data formats. Here's how to prepare sensor data:

```python
import numpy as np
import torch
import cv2

class DataFormatter:
    @staticmethod
    def format_lidar_for_ai(point_cloud, max_points=4096):
        """Format point cloud for AI models"""
        if len(point_cloud) > max_points:
            # Randomly sample points to reduce size
            indices = np.random.choice(len(point_cloud), max_points, replace=False)
            point_cloud = point_cloud[indices]
        elif len(point_cloud) < max_points:
            # Pad with zeros
            padding = np.zeros((max_points - len(point_cloud), point_cloud.shape[1]))
            point_cloud = np.vstack([point_cloud, padding])

        # Normalize point cloud
        mean = np.mean(point_cloud, axis=0)
        std = np.std(point_cloud, axis=0)
        normalized_points = (point_cloud - mean) / (std + 1e-6)

        return torch.tensor(normalized_points, dtype=torch.float32)

    @staticmethod
    def format_camera_for_ai(image, target_size=(224, 224)):
        """Format camera image for AI models"""
        # Resize image
        resized = cv2.resize(image, target_size)

        # Normalize pixel values
        normalized = resized.astype(np.float32) / 255.0

        # Convert to tensor format (C, H, W)
        tensor_image = np.transpose(normalized, (2, 0, 1))

        return torch.tensor(tensor_image, dtype=torch.float32)

    @staticmethod
    def format_imu_for_ai(imu_data):
        """Format IMU data for AI models"""
        # IMU data typically includes orientation, angular velocity, and linear acceleration
        # Concatenate all components
        formatted_data = np.concatenate([
            imu_data['orientation'],      # 4 values (quaternion)
            imu_data['angular_velocity'], # 3 values
            imu_data['linear_acceleration'] # 3 values
        ])

        return torch.tensor(formatted_data, dtype=torch.float32)
```

### Data Augmentation for Training

Simulated data can be augmented to improve AI model robustness:

```python
import numpy as np
import cv2

class DataAugmentation:
    @staticmethod
    def augment_lidar(point_cloud, noise_level=0.01):
        """Add noise to point cloud data"""
        noise = np.random.normal(0, noise_level, point_cloud.shape)
        return point_cloud + noise

    @staticmethod
    def augment_camera(image, brightness_range=0.2, rotation_range=10):
        """Augment camera images"""
        # Adjust brightness
        brightness_factor = 1.0 + np.random.uniform(-brightness_range, brightness_range)
        augmented = np.clip(image * brightness_factor, 0, 1)

        # Random rotation
        rotation_angle = np.random.uniform(-rotation_range, rotation_range)
        # Apply rotation (implementation depends on specific needs)

        return augmented

    @staticmethod
    def augment_imu(imu_data, noise_level=0.05):
        """Add noise to IMU data"""
        augmented_data = {}
        for key, value in imu_data.items():
            noise = np.random.normal(0, noise_level, len(value))
            augmented_data[key] = value + noise

        return augmented_data
```

## Sensor Fusion for Enhanced Perception

### Combining Multiple Sensor Inputs

Sensor fusion combines data from multiple sensors to improve perception accuracy:

```python
class SensorFusion:
    def __init__(self):
        self.lidar_processor = LiDARProcessor()
        self.camera_processor = DepthCameraProcessor()
        self.imu_processor = IMUProcessor()

    def fuse_sensor_data(self, lidar_data, camera_data, imu_data):
        """Fuse data from multiple sensors"""
        # Process individual sensor data
        lidar_features = self.extract_lidar_features(lidar_data)
        camera_features = self.extract_camera_features(camera_data)
        imu_features = self.extract_imu_features(imu_data)

        # Fuse features based on confidence weights
        fused_data = self.weighted_fusion(
            lidar_features, camera_features, imu_features
        )

        return fused_data

    def extract_lidar_features(self, point_cloud):
        """Extract relevant features from point cloud"""
        # Calculate point cloud statistics
        mean = np.mean(point_cloud, axis=0)
        std = np.std(point_cloud, axis=0)
        density = len(point_cloud) / self.calculate_convex_hull_volume(point_cloud)

        return {
            'mean': mean,
            'std': std,
            'density': density,
            'point_count': len(point_cloud)
        }

    def extract_camera_features(self, image):
        """Extract relevant features from camera image"""
        # Calculate image statistics
        mean_color = np.mean(image, axis=(0, 1))
        std_color = np.std(image, axis=(0, 1))
        edges = cv2.Canny((image * 255).astype(np.uint8), 50, 150)
        edge_density = np.sum(edges > 0) / edges.size

        return {
            'mean_color': mean_color,
            'std_color': std_color,
            'edge_density': edge_density
        }

    def extract_imu_features(self, imu_data):
        """Extract relevant features from IMU data"""
        # Calculate IMU statistics
        angular_velocity_magnitude = np.linalg.norm(imu_data['angular_velocity'])
        linear_acceleration_magnitude = np.linalg.norm(imu_data['linear_acceleration'])

        return {
            'angular_velocity_mag': angular_velocity_magnitude,
            'linear_acceleration_mag': linear_acceleration_magnitude,
            'orientation': imu_data['orientation']
        }

    def weighted_fusion(self, lidar_features, camera_features, imu_features):
        """Perform weighted fusion of sensor features"""
        # Assign weights based on sensor reliability and environmental conditions
        lidar_weight = 0.4  # Adjust based on conditions
        camera_weight = 0.4
        imu_weight = 0.2

        # Combine features (simplified example)
        fused_result = {
            'position_estimate': (
                lidar_weight * lidar_features['mean'][:2] +
                camera_weight * self.camera_to_position(camera_features) +
                imu_weight * self.integrate_imu_position(imu_features)
            ),
            'confidence': self.calculate_confidence(
                lidar_features, camera_features, imu_features
            )
        }

        return fused_result
```

## Summary

This chapter has covered the fundamentals of simulated sensors for perception in digital twin environments. You've learned about LiDAR, depth cameras, and IMUs, including their configuration in simulation environments, data processing techniques, and how to create robust sensor data pipelines. We've also explored how to format and prepare sensor data for AI perception model training, including data augmentation and sensor fusion techniques.

These simulated sensors provide the realistic data streams necessary for training AI models without requiring physical hardware, making digital twin environments invaluable for robotics development and AI research. The combination of realistic physics simulation, high-fidelity visualization, and accurate sensor simulation creates comprehensive digital twin environments that can accelerate robot development and AI training.

## Next Steps

With all three modules completed, you now have a comprehensive understanding of:
1. ROS 2 fundamentals and Python control for humanoid robots
2. Physics-based simulation with Gazebo for digital twins
3. High-fidelity visualization with Unity
4. Simulated sensors for AI perception model training

These skills provide a complete foundation for developing and working with digital twin environments for humanoid robot applications.