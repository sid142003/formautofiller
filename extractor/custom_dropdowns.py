def extract_custom_dropdowns(page):
    return page.evaluate("""
    () => {
        const dropdowns = [];

        const candidates = Array.from(
            document.querySelectorAll(
                "[role='combobox'], [role='listbox'], div"
            )
        );

        candidates.forEach(el => {
            const hasPopup =
                el.getAttribute("aria-haspopup") ||
                el.getAttribute("aria-expanded") !== null;

            if (!hasPopup) return;

            const label =
                el.getAttribute("aria-label") ||
                el.innerText.split("\\n")[0];

            dropdowns.push({
                tag: "custom",
                input_type: "dropdown",
                label: label,
                options: [],
                source: "custom",
            });
        });

        return dropdowns;
    }
    """)
