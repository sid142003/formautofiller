def locate_element(page, field):
    field_id = field.get("id")
    field_name = field.get("name")
    field_label = field.get("label")

    # 1️⃣ Try ID using attribute selector (SAFE for numbers)
    if field_id:
        el = page.query_selector(f'[id="{field_id}"]')
        if el:
            return el

    # 2️⃣ Try name
    if field_name:
        el = page.query_selector(f'[name="{field_name}"]')
        if el:
            return el

    # 3️⃣ Try label → input mapping
    if field_label:
        label_el = page.query_selector(f'label:has-text("{field_label}")')
        if label_el:
            for_attr = label_el.get_attribute("for")
            if for_attr:
                el = page.query_selector(f'[id="{for_attr}"]')
                if el:
                    return el

    return None
