def find_next_button(page):
    keywords = [
        "next",
        "continue",
        "save and continue",
        "proceed",
        "review"
    ]

    buttons = page.query_selector_all("button, input[type='button']")

    for btn in buttons:
        text = (btn.inner_text() or "").lower()
        if any(k in text for k in keywords):
            if btn.is_enabled():
                return btn

    return None
