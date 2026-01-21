def detect_error_near_field(page, element):
    error = page.evaluate("""
    (el) => {
        const container = el.closest("div");
        if (!container) return null;

        const errorEl = container.querySelector(
            "[role='alert'], .error, .invalid, .Mui-error"
        );

        return errorEl ? errorEl.innerText : null;
    }
    """, element)

    return error
