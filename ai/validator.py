def should_fill(ai_result, threshold=0.6):
    return (
        ai_result["answer"] != "SKIP"
        and ai_result["confidence"] >= threshold
    )
