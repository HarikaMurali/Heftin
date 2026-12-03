import argparse
import json
from pathlib import Path

from workers.video_worker import process_video


def parse_args():
    parser = argparse.ArgumentParser(description="Run the local TheraBuddy CV prototype.")
    parser.add_argument("--input", required=True, help="Path to an input video.")
    parser.add_argument("--output-dir", default="data/output", help="Directory for generated files.")
    parser.add_argument("--min-visibility", type=float, default=0.50,
                        help="Minimum landmark visibility required for feature calculation.")
    return parser.parse_args()


def main():
    args = parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    summary = process_video(
        input_path=Path(args.input),
        output_dir=output_dir,
        min_visibility=args.min_visibility,
    )
    summary_path = output_dir / "run_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
