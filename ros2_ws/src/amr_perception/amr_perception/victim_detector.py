import rclpy
import numpy as np

from rclpy.node import Node
from std_msgs.msg import Bool, Float32
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray
from cv_bridge import CvBridge


class VictimDetector(Node):

    def __init__(self):
        super().__init__('victim_detector')

        self.declare_parameter('min_score', 0.30)

        self.min_score = self.get_parameter('min_score').value
        self.human_classes = {'Person', 'Man', 'Woman'}

        self.bridge = CvBridge()
        self.latest_depth = None

        self.victim_publisher = self.create_publisher(
            Bool, '/victim_detected', 10
        )

        self.distance_publisher = self.create_publisher(
            Float32, '/victim_distance', 10
        )

        self.detection_subscription = self.create_subscription(
            Detection2DArray,
            '/detections',
            self.detection_callback,
            10
        )

        self.depth_subscription = self.create_subscription(
            Image,
            '/camera/depth/image_raw',
            self.depth_callback,
            10
        )

        self.get_logger().info(
            'RGB-D victim detector started. Waiting for camera data...'
        )

    def depth_callback(self, msg):
        try:
            self.latest_depth = self.bridge.imgmsg_to_cv2(
                msg, desired_encoding='32FC1'
            )
        except Exception as error:
            self.get_logger().error(f'Depth conversion failed: {error}')

    def estimate_distance(self, detection):

        if self.latest_depth is None:
            return None

        depth = self.latest_depth

        center_x = detection.bbox.center.position.x
        center_y = detection.bbox.center.position.y

        width = detection.bbox.size_x
        height = detection.bbox.size_y

        image_height, image_width = depth.shape

        # Use the central 60% of the bounding box to reduce
        # background pixels near the person's edges.
        x1 = max(0, int(center_x - width * 0.30))
        x2 = min(image_width, int(center_x + width * 0.30))

        y1 = max(0, int(center_y - height * 0.30))
        y2 = min(image_height, int(center_y + height * 0.30))

        if x1 >= x2 or y1 >= y2:
            return None

        region = depth[y1:y2, x1:x2]

        valid = region[
            np.isfinite(region) & (region > 0)
        ]

        if valid.size < 10:
            return None

        return float(np.median(valid))

    def detection_callback(self, msg):

        victims = []

        for detection in msg.detections:
            for result in detection.results:

                class_name = result.hypothesis.class_id
                confidence = result.hypothesis.score

                if (
                    class_name in self.human_classes
                    and confidence >= self.min_score
                ):
                    distance = self.estimate_distance(detection)

                    victims.append(
                        (class_name, confidence, distance)
                    )

        detected = len(victims) > 0

        self.victim_publisher.publish(
            Bool(data=detected)
        )

        for class_name, confidence, distance in victims:

            if distance is not None:
                self.distance_publisher.publish(
                    Float32(data=distance)
                )

                self.get_logger().info(
                    f'Potential victim: {class_name} | '
                    f'Confidence: {confidence:.2f} | '
                    f'Distance: {distance:.2f} m'
                )
            else:
                self.get_logger().info(
                    f'Potential victim: {class_name} | '
                    f'Confidence: {confidence:.2f} | '
                    'Distance unavailable'
                )


def main(args=None):

    rclpy.init(args=args)
    node = VictimDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
