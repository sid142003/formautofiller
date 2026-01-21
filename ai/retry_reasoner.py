import json
import openai

def retry_with_feedback(field, user_profile, error_message):
    prompt = f"""
Previous answer failed validation.

Field:
{json.dumps(field, indent=2)}

Error Message:
"{error_message}"

User Profile:
{json.dumps(user_profile, indent=2)}

Task:
- Generate a corrected answer.
- Must obey dropdown options if present.
- If not possible, return SKIP.

Return JSON only.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
    )

    return json.loads(response.choices[0].message.content)
