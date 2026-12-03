import math

# MediaPipe Pose landmark indices
LEFT_SHOULDER, RIGHT_SHOULDER = 11, 12
LEFT_ELBOW, RIGHT_ELBOW = 13, 14
LEFT_WRIST, RIGHT_WRIST = 15, 16
LEFT_HIP, RIGHT_HIP = 23, 24
LEFT_KNEE, RIGHT_KNEE = 25, 26
LEFT_ANKLE, RIGHT_ANKLE = 27, 28


def calculate_angle(a: dict, b: dict, c: dict) -> float | None:
    """Angle ABC in degrees using x/y image coordinates; returns None if degenerate."""
    ba = (a["x"] - b["x"], a["y"] - b["y"])
    bc = (c["x"] - b["x"], c["y"] - b["y"])
    norm_ba = math.hypot(*ba)
    norm_bc = math.hypot(*bc)
    if norm_ba < 1e-8 or norm_bc < 1e-8:
        return None

    cosine = (ba[0] * bc[0] + ba[1] * bc[1]) / (norm_ba * norm_bc)
    cosine = max(-1.0, min(1.0, cosine))
    return round(math.degrees(math.acos(cosine)), 2)


def _visible(points, ids, threshold):
    return all(points[i]["visibility"] >= threshold for i in ids)


def calculate_joint_angles(points: list[dict], min_visibility: float = 0.50) -> dict:
    if len(points) < 33:
        raise ValueError("Expected 33 MediaPipe Pose landmarks.")

    specs = {
        "left_elbow_angle_deg": (LEFT_SHOULDER, LEFT_ELBOW, LEFT_WRIST),
        "right_elbow_angle_deg": (RIGHT_SHOULDER, RIGHT_ELBOW, RIGHT_WRIST),
        "left_shoulder_angle_deg": (LEFT_ELBOW, LEFT_SHOULDER, LEFT_HIP),
        "right_shoulder_angle_deg": (RIGHT_ELBOW, RIGHT_SHOULDER, RIGHT_HIP),
        "left_hip_angle_deg": (LEFT_SHOULDER, LEFT_HIP, LEFT_KNEE),
        "right_hip_angle_deg": (RIGHT_SHOULDER, RIGHT_HIP, RIGHT_KNEE),
        "left_knee_angle_deg": (LEFT_HIP, LEFT_KNEE, LEFT_ANKLE),
        "right_knee_angle_deg": (RIGHT_HIP, RIGHT_KNEE, RIGHT_ANKLE),
    }

    output = {}
    for name, ids in specs.items():
        if _visible(points, ids, min_visibility):
            output[name] = calculate_angle(*(points[i] for i in ids))
        else:
            output[name] = None
    return output
