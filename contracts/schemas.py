from typing import TypedDict


class Landmark(TypedDict):
    x: float
    y: float
    z: float
    visibility: float


class FramePose(TypedDict):
    frame_index: int
    timestamp_ms: float
    landmarks: list[Landmark]


class FeatureFrame(TypedDict):
    frame_index: int
    timestamp_ms: float
    left_knee_angle_deg: float | None
    right_knee_angle_deg: float | None
