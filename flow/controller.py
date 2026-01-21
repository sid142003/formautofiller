from extractor.field_collector import collect_all_fields
from extractor.option_resolver import resolve_dropdown_options
from ai.field_reasoner import reason_field
from ai.validator import should_fill
from filler.fill_dispatcher import fill_field
from navigator.next_button_finder import find_next_button
from navigator.submit_detector import is_final_submit_button
from navigator.waiter import wait_for_step_change

def run_form_flow(page, profile):
    filled_fields = []
    visited_steps = set()

    while True:
        fields = collect_all_fields(page)
        fields = resolve_dropdown_options(page, fields)

        for field in fields:
            ai_result = reason_field(field, profile)

            if should_fill(ai_result):
                success = fill_field(page, field, ai_result, profile)
                if success:
                    filled_fields.append({
                        "label": field.get("label"),
                        "answer": ai_result["answer"],
                        "confidence": ai_result["confidence"]
                    })

        next_btn = find_next_button(page)
        if not next_btn:
            break

        if is_final_submit_button(next_btn):
            break

        step_id = page.url
        if step_id in visited_steps:
            break

        visited_steps.add(step_id)
        next_btn.click()
        wait_for_step_change(page)

    return filled_fields
