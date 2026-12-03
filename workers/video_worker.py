from pathlib import Path
import csv

import cv2
import pandas as pd

from preprocessing.video_reader import open_video
from pose.pose_estimator import PoseEstimator
from landmarks.smoother import LandmarkEmaSmoother
from features.angles import calculate_joint_angles
from visualization.draw_pose import draw_pose
from contracts.landmark_names import LANDMARK_NAMES
from evaluation.video_checks import validate_video


def _write_csv(path: Path, rows: list[dict]):
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    pd.DataFrame(rows).to_csv(path, index=False)


def process_video(input_path: Path, output_dir: Path, min_visibility: float = 0.50) -> dict:
    input_path = Path(input_path)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    metadata = validate_video(input_path)
    cap, fps, width, height, frame_count = open_video(input_path)
    output_video = output_dir / "annotated_video.mp4"
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(output_video), fourcc, fps, (width, height))

    landmark_rows = []
    feature_rows = []
    smoother = LandmarkEmaSmoother(alpha=0.35)
    processed_frames = 0
    frames_with_pose = 0

    try:
        with PoseEstimator() as estimator:
            while True:
                ok, frame = cap.read()
                if not ok:
                    break

                timestamp_ms = cap.get(cv2.CAP_PROP_POS_MSEC)
                if timestamp_ms <= 0 and fps > 0:
                    timestamp_ms = (processed_frames / fps) * 1000.0

                result = estimator.process(frame)
                landmarks = result.landmarks
                if landmarks:
                    frames_with_pose += 1
                    smoothed = smoother.update(landmarks)
                    annotated = draw_pose(frame, smoothed, min_visibility=min_visibility)

                    row = {
                        "frame_index": processed_frames,
                        "timestamp_ms": round(timestamp_ms, 2),
                    }
                    for name, point in zip(LANDMARK_NAMES, smoothed):
                        row[f"{name}_x"] = point["x"]
                        row[f"{name}_y"] = point["y"]
                        row[f"{name}_z"] = point["z"]
                        row[f"{name}_visibility"] = point["visibility"]
                    landmark_rows.append(row)

                    angles = calculate_joint_angles(smoothed, min_visibility=min_visibility)
                    feature_rows.append({
                        "frame_index": processed_frames,
                        "timestamp_ms": round(timestamp_ms, 2),
                        **angles,
                    })
                else:
                    annotated = frame.copy()

                writer.write(annotated)
                processed_frames += 1
    finally:
        cap.release()
        writer.release()

    _write_csv(output_dir / "landmarks.csv", landmark_rows)
    _write_csv(output_dir / "features.csv", feature_rows)

    return {
        "input_video": str(input_path.resolve()),
        "output_video": str(output_video.resolve()),
        "total_frames_processed": processed_frames,
        "frames_with_pose": frames_with_pose,
        "pose_detection_rate": round(frames_with_pose / processed_frames, 4) if processed_frames else 0.0,
        "fps": fps,
        "width": width,
        "height": height,
        "reported_frame_count": frame_count,
        "duration_seconds": round(processed_frames / fps, 3) if fps > 0 else None,
        "landmark_rows": len(landmark_rows),
        "feature_rows": len(feature_rows),
        "note": "Prototype output only; not clinically validated.",
    }
