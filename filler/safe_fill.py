from validator.value_checker import verify_value
from validator.error_detector import detect_error_near_field
from validator.retry_policy import should_retry

def safe_fill(page, field, ai_result, profile, fill_fn):
    attempts = 0
    element = fill_fn(page, field, ai_result, profile)

    while should_retry(attempts):
        attempts += 1

        if verify_value(element, ai_result["answer"]):
            error = detect_error_near_field(page, element)
            if not error:
                return True

        # retry via AI
        ai_result = retry_with_feedback(
            field, profile, error
        )

        if ai_result["answer"] == "SKIP":
            break

        fill_fn(page, field, ai_result, profile)

    return False
