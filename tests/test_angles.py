from features.angles import calculate_angle


def test_right_angle():
    a = {"x": 1.0, "y": 0.0}
    b = {"x": 0.0, "y": 0.0}
    c = {"x": 0.0, "y": 1.0}
    assert calculate_angle(a, b, c) == 90.0
