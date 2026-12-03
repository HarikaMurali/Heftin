class PersonTracker:
    """Extension point for ByteTrack or another approved tracker.

    The current MediaPipe baseline tracks one pose internally and does not expose
    multi-person track IDs. Implement this only after the detector/model choice
    and person-selection rules are agreed with the CV lead.
    """

    def update(self, detections):
        raise NotImplementedError("Multi-person tracking is not implemented in this baseline.")
