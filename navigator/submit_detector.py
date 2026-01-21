def is_final_submit_button(button):
    text = (button.inner_text() or "").lower()
    submit_keywords = [
        "submit application",
        "submit",
        "apply",
        "finish"
    ]
    return any(k in text for k in submit_keywords)
