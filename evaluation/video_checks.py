from pathlib import Path
import cv2


def validate_video(path: Path) -> dict:
    path = Path(path)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Input video file not found: {path}")
    if path.stat().st_size == 0:
        raise ValueError("Input video is empty.")

    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise ValueError("Video is not readable by OpenCV.")
    info = {
        "fps": float(cap.get(cv2.CAP_PROP_FPS)),
        "width": int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        "height": int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        "frame_count": int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
    }
    cap.release()
    if info["width"] <= 0 or info["height"] <= 0:
        raise ValueError("Video dimensions are invalid.")
    return info
