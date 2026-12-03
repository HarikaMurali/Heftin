def detect_low_motion_candidates(angle_series, timestamps_ms, max_change_deg_per_sec=8.0,
                                 min_duration_ms=1000):
    """Find candidate low-motion intervals from one angle series.

    This is a generic signal-processing helper, not an exercise-specific hold detector.
    It needs validation and exercise-specific thresholds before any product use.
    """
    if len(angle_series) != len(timestamps_ms):
        raise ValueError("angle_series and timestamps_ms must have equal length.")

    candidates = []
    start = None
    for i in range(1, len(angle_series)):
        a0, a1 = angle_series[i - 1], angle_series[i]
        t0, t1 = timestamps_ms[i - 1], timestamps_ms[i]
        if a0 is None or a1 is None or t1 <= t0:
            if start is not None:
                if t0 - start >= min_duration_ms:
                    candidates.append((start, t0))
                start = None
            continue

        velocity = abs(a1 - a0) / ((t1 - t0) / 1000.0)
        if velocity <= max_change_deg_per_sec:
            if start is None:
                start = t0
        elif start is not None:
            if t0 - start >= min_duration_ms:
                candidates.append((start, t0))
            start = None

    if start is not None and timestamps_ms[-1] - start >= min_duration_ms:
        candidates.append((start, timestamps_ms[-1]))
    return candidates
