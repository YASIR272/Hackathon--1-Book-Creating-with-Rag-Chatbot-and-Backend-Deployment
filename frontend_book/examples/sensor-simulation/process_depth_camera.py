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