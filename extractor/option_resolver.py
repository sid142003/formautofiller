def resolve_dropdown_options(page, fields):
    for field in fields:
        if field["input_type"] == "dropdown" and not field["options"]:
            element = page.query_selector(
                f"[aria-label='{field['label']}']"
            )
            if element:
                field["options"] = expand_and_extract_options(
                    page, element
                )
    return fields
