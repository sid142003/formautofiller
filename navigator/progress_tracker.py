def get_step_indicator(page):
    el = page.query_selector(
        "[aria-current='step'], .step.active"
    )
    return el.inner_text() if el else None
