import json
from openai import OpenAI
import os
import dotenv
dotenv.load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def reason_field(field, user_profile):
    prompt = f"""
You are an expert job application assistant.

RULES:
- Choose answers ONLY from provided options if options exist.
- NEVER invent values.
- 
- If unsure, return SKIP.
- Output JSON only.

User Profile:
{json.dumps(user_profile, indent=2)}

Field:
{json.dumps(field, indent=2)}

Respond in this  JSON format:
{{
  "intent": "...",
  "answer": "...",
  "confidence": 0.0,
  "reasoning": "..."
}}
"""

    response = client.responses.create(
        model="gpt-4o",
        temperature=0,
        input=[
            {"role": "user", "content": prompt}
        ],
        max_output_tokens=1000
    )
    print(response)
    
    # Extract JSON from markdown code blocks if present
    text = response.output_text.strip()
    if text.startswith("```"):
        # Remove markdown code block markers
        lines = text.split("\n")
        # Remove first line (```json or ```)
        lines = lines[1:]
        # Remove last line (```)
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    
    return json.loads(text)
