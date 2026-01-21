def wait_for_step_change(page):
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(800)
