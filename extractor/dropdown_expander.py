import time

def expand_and_extract_options(page, dropdown):
    options = set()

    try:
        page.evaluate("(el) => el.scrollIntoView()", dropdown)
        dropdown.click()
        time.sleep(0.5)

        option_elements = page.query_selector_all(
            "[role='option'], li, div[aria-selected]"
        )

        for el in option_elements:
            text = el.inner_text().strip()
            if text:
                options.add(text)

        # Handle scroll-based dropdowns
        for _ in range(3):
            page.mouse.wheel(0, 500)
            time.sleep(0.3)
            option_elements = page.query_selector_all(
                "[role='option'], li, div[aria-selected]"
            )
            for el in option_elements:
                text = el.inner_text().strip()
                if text:
                    options.add(text)

        page.keyboard.press("Escape")

    except Exception:
        pass

    return list(options)
