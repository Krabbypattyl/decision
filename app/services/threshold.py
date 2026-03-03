def apply_threshold(ethics_score: int, probabilities: list):
    result = {
        "override_required": False,
        "failure_warning": False
    }

    if ethics_score > 75:
        result["override_required"] = True

    if any(p < 0.4 for p in probabilities):
        result["failure_warning"] = True

    return result