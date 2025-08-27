# Verdict Engine

def get_verdict(detection_result):
    # Placeholder: aggregate model outputs, generate verdict
    # TODO: Use confidence thresholds and fusion logic
    verdict = "fake" if max(detection_result.values()) > 0.5 else "real"
    confidence = max(detection_result.values())
    return verdict, confidence
