# TheraBuddy CV — Local Prototype

This is a **local engineering prototype**, not a clinically validated system. It processes a therapist-provided video, estimates one person's pose with MediaPipe Pose, draws a skeleton overlay, and exports timestamped landmarks plus basic joint-angle features.

## Scope of this first milestone

1. Read a local video with OpenCV.
2. Estimate 33 body landmarks per frame using MediaPipe Pose.
3. Save an annotated MP4.
4. Save landmark coordinates/confidence and joint angles to CSV.
5. Keep the CV code modular so the pose estimator can later be replaced with the team's selected RTMPose/RTMO model.

**No AWS, cloud service, Gemini API, or external API key is needed for this milestone.** MediaPipe runs locally. Do not upload identifiable child videos to public services. Use consented, approved test videos and follow your team's data-handling rules.

## Requirements

- Python 3.10 or 3.11 (recommended; this project intentionally avoids Python 3.12+ until dependency compatibility is confirmed)
- Windows, macOS, or Linux
- A local MP4/AVI video

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If `py -3.11` is unavailable, install Python 3.11 first. Do not install packages into a different Python interpreter accidentally.

## Run

Put a test video at `data/input/sample.mp4`, then:

```powershell
python -m app.main --input data/input/sample.mp4 --output-dir data/output
```

Or use another video:

```powershell
python -m app.main --input "C:\path\to\your_video.mp4" --output-dir data/output
```

Outputs:
- `data/output/annotated_video.mp4`
- `data/output/landmarks.csv`
- `data/output/features.csv`
- `data/output/run_summary.json`

## Important design notes

- The starter uses MediaPipe Pose as an easy local baseline. It is **not** the final server architecture if your team has selected RTMPose/RTMO.
- MediaPipe's landmark IDs are documented in `contracts/landmark_names.py`. Do not mix this schema with COCO-17 or another model's keypoint order.
- Coordinates `x` and `y` are normalized to image width/height; `z` is MediaPipe's relative depth estimate, not calibrated physical depth.
- Angles from a single camera view are 2D image-plane estimates. They are engineering features, not validated clinical range-of-motion measurements.
- The simple EMA smoother and angle calculations are starter implementations. Validate them against annotated clips before relying on them.
- The current prototype assumes one primary person in frame. Multi-person detection and identity tracking are not implemented yet.
- The `tracking/` and `detection/` folders contain explicit extension points, not fake implementations.

## Suggested next steps

1. Run on a short, consented demonstration video.
2. Check the overlay manually: are joints placed correctly and consistently?
3. Compare CSV timestamps to the source video's duration/FPS.
4. Ask the CV lead which final pose model and landmark schema the team has selected.
5. Only after stable landmarks: add tracking, exercise-specific segmentation, and rep/hold candidate logic.
6. Keep therapist review/approval outside this CV prototype; CV must not prescribe exercises or make clinical decisions.

## Folder map

```text
heftin-therabuddy-ai/
├── app/
│   └── main.py
├── workers/
│   └── video_worker.py
├── preprocessing/
│   └── video_reader.py
├── detection/
│   └── person_detector.py
├── pose/
│   └── pose_estimator.py
├── tracking/
│   └── tracker.py
├── landmarks/
│   ├── smoother.py
│   └── normalizer.py
├── features/
│   └── angles.py
├── segmentation/
│   └── movement_segments.py
├── visualization/
│   └── draw_pose.py
├── contracts/
│   ├── landmark_names.py
│   └── schemas.py
├── evaluation/
│   └── video_checks.py
├── tests/
│   ├── test_angles.py
│   └── test_normalizer.py
├── data/
│   ├── input/
│   └── output/
├── requirements.txt
├── pyproject.toml
└── README.md
```
