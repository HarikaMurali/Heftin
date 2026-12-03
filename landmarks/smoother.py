class LandmarkEmaSmoother:
    """Simple exponential moving average over normalized landmark values."""

    def __init__(self, alpha: float = 0.35):
        if not 0.0 < alpha <= 1.0:
            raise ValueError("alpha must be in the interval (0, 1].")
        self.alpha = alpha
        self.previous = None

    def update(self, landmarks: list[dict]) -> list[dict]:
        if self.previous is None or len(self.previous) != len(landmarks):
            self.previous = [p.copy() for p in landmarks]
            return [p.copy() for p in landmarks]

        output = []
        for old, new in zip(self.previous, landmarks):
            current = {}
            for key in ("x", "y", "z"):
                current[key] = self.alpha * new[key] + (1.0 - self.alpha) * old[key]
            # Visibility is a confidence/quality value; don't smooth it as a coordinate.
            current["visibility"] = new["visibility"]
            output.append(current)

        self.previous = [p.copy() for p in output]
        return output
