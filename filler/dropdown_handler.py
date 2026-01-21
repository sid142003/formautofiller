import time

def fill_dropdown(page, element, value):
    tag = element.evaluate("el => el.tagName.toLowerCase()")

    # 1️⃣ Native <select>
    if tag == "select":
        try:
            element.select_option(label=value)
            return True
        except:
            try:
                element.select_option(value=value)
                return True
            except:
                pass

    # 2️⃣ React / ARIA dropdown
    try:
        element.click(force=True)
        time.sleep(0.3)

        # Try clicking option by visible text
        option = page.query_selector(f'role=option[name="{value}"]')
        if option:
            option.click()
            return True
    except:
        pass

    # 3️⃣ Keyboard-based fallback
    try:
        element.click(force=True)
        time.sleep(0.2)
        page.keyboard.type(value, delay=50)
        time.sleep(0.2)
        page.keyboard.press("Enter")
        return True
    except:
        pass

    return False
