class PersonDetector:
    """Extension point for the team's selected person detector.

    RTMPose top-down pipelines normally need person boxes before pose inference.
    Do not treat this placeholder as a working detector.
    """

    def detect(self, frame):
        raise NotImplementedError(
            "Choose and integrate the detector approved by your CV lead."
        )
