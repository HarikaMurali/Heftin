from dataclasses import dataclass
import cv2
import mediapipe as mp

from contracts.landmark_names import LANDMARK_NAMES


@dataclass
class PoseResult:
    landmarks: list[dict] | None


class PoseEstimator:
    """Local single-person baseline using MediaPipe Pose.

    Replace this adapter if the team standardises on RTMPose/RTMO.
    """

    def __init__(self, model_complexity: int = 1, min_detection_confidence: float = 0.5,
                 min_tracking_confidence: float = 0.5):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=model_complexity,
            smooth_landmarks=True,
            enable_segmentation=False,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def process(self, bgr_frame) -> PoseResult:
        rgb = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False
        result = self.pose.process(rgb)

        if not result.pose_landmarks:
            return PoseResult(landmarks=None)

        points = []
        for lm in result.pose_landmarks.landmark:
            points.append({
                "x": float(lm.x),
                "y": float(lm.y),
                "z": float(lm.z),
                "visibility": float(lm.visibility),
            })

        if len(points) != len(LANDMARK_NAMES):
            raise RuntimeError(
                f"Expected {len(LANDMARK_NAMES)} landmarks, got {len(points)}."
            )
        return PoseResult(landmarks=points)

    def close(self):
        self.pose.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
