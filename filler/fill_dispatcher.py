from filler.locator import locate_element
from filler.input_filler import fill_text
from filler.select_filler import fill_native_select
from filler.custom_dropdown_filler import fill_custom_dropdown
from filler.file_filler import upload_file

def fill_field(page, field, ai_result, profile):
    element = locate_element(page, field)
    if not element:
        return False

    value = ai_result["answer"]

    if field["input_type"] in ["text", "email", "tel", "number"]:
        return fill_text(element, value)

    if field["tag"] == "textarea":
        return fill_text(element, value)

    if field["input_type"] == "dropdown":
        if field["tag"] == "select":
            fill_native_select(element, value)
        else:
            fill_custom_dropdown(page, element, value)

    if field["input_type"] == "file":
        upload_file(element, profile["resume_path"])

    return True
