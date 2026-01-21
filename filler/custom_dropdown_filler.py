import time

def fill_custom_dropdown(page, element, value):
    element.click()
    time.sleep(0.4)

    option = page.query_selector(
        f"[role='option'] >> text={value}"
    ) or page.query_selector(f"text={value}")

    if option:
        option.click()
        return True

    page.keyboard.press("Escape")
    return False

def fill_radio(page, value):
    radio = page.query_selector(
        f"input[type='radio'][value='{value}']"
    )
    if radio:
        radio.check()
        return True
    return False
def fill_checkbox(element, value=True):
    if value and not element.is_checked():
        element.check()
