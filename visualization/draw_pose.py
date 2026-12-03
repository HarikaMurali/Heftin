import cv2

# MediaPipe Pose connections, imported from the installed package.
import mediapipe as mp


def draw_pose(frame, landmarks, min_visibility: float = 0.50):
    output = frame.copy()
    height, width = output.shape[:2]
    connections = mp.solutions.pose.POSE_CONNECTIONS

    for start, end in connections:
        p1, p2 = landmarks[start], landmarks[end]
        if p1["visibility"] < min_visibility or p2["visibility"] < min_visibility:
            continue
        x1, y1 = int(p1["x"] * width), int(p1["y"] * height)
        x2, y2 = int(p2["x"] * width), int(p2["y"] * height)
        cv2.line(output, (x1, y1), (x2, y2), (0, 220, 0), 2)

    for point in landmarks:
        if point["visibility"] < min_visibility:
            continue
        x, y = int(point["x"] * width), int(point["y"] * height)
        cv2.circle(output, (x, y), 3, (0, 0, 255), -1)

    return output
