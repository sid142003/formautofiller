def should_retry(attempts, max_attempts=2):
    return attempts < max_attempts
