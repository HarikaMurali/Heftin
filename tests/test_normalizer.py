from landmarks.normalizer import hip_centered_points


def test_hip_center_is_zero():
    pts = [{"x": 0.0, "y": 0.0, "z": 0.0, "visibility": 1.0} for _ in range(33)]
    pts[23]["x"], pts[23]["y"] = 0.4, 0.6
    pts[24]["x"], pts[24]["y"] = 0.6, 0.6
    out = hip_centered_points(pts)
    assert abs((out[23]["x"] + out[24]["x"]) / 2) < 1e-9
    assert abs((out[23]["y"] + out[24]["y"]) / 2) < 1e-9
