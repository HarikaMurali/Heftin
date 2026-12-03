def normalize_point(point: dict, width: int, height: int) -> dict:
    """Convert normalized MediaPipe x/y to pixel coordinates."""
    return {
        "x_px": float(point["x"]) * width,
        "y_px": float(point["y"]) * height,
        "z_relative": float(point["z"]),
        "visibility": float(point["visibility"]),
    }


def hip_centered_points(landmarks: list[dict], left_hip_id: int = 23, right_hip_id: int = 24):
    """Return a copy with x/y translated to the midpoint of the two hips.

    This is a geometric normalization, not a clinical measurement.
    """
    if len(landmarks) <= max(left_hip_id, right_hip_id):
        raise ValueError("Landmark array does not contain the expected hip indices.")

    cx = (landmarks[left_hip_id]["x"] + landmarks[right_hip_id]["x"]) / 2.0
    cy = (landmarks[left_hip_id]["y"] + landmarks[right_hip_id]["y"]) / 2.0
    return [
        {**p, "x": p["x"] - cx, "y": p["y"] - cy}
        for p in landmarks
    ]
