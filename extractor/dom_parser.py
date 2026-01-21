def extract_native_fields(page):
    return page.evaluate("""
    () => {
        const fields = [];

        const elements = document.querySelectorAll(
            "input, textarea, select"
        );

        elements.forEach(el => {
            if (el.type === "hidden") return;

            const label =
                el.labels?.[0]?.innerText ||
                el.getAttribute("aria-label") ||
                el.placeholder ||
                "";

            let options = [];
            if (el.tagName === "SELECT") {
                options = Array.from(el.options)
                    .map(o => o.text.trim())
                    .filter(Boolean);
            }

            fields.push({
                tag: el.tagName.toLowerCase(),
                input_type: el.type || "text",
                name: el.name || null,
                id: el.id || null,
                label: label,
                placeholder: el.placeholder || null,
                required: el.required || false,
                options: options,
                source: "native",
                bounding_text: el.closest("label")?.innerText || ""
            });
        });

        return fields;
    }
    """)
