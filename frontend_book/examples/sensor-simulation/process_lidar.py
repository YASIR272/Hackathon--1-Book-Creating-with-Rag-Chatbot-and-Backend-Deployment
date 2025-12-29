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