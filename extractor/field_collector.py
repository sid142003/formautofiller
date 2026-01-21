from extractor.dom_parser import extract_native_fields
from extractor.custom_dropdowns import extract_custom_dropdowns

def collect_all_fields(page):
    fields = []
    fields.extend(extract_native_fields(page))
    fields.extend(extract_custom_dropdowns(page))
    return fields
