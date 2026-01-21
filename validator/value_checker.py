def verify_value(element, expected):
    try:
        value = element.input_value()
        return value.strip() == str(expected).strip()
    except:
        return False
