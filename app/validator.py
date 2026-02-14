from app.llm_client import call_llm

def validate_question(mcq_json):
    system_prompt = """
You are a strict logical verifier.

Reject ONLY if:
1. More than one option is logically correct.
2. The correct_answer contradicts the explanation.
3. The correct_answer is objectively incorrect.
4. JSON structure is invalid.
5. correct_answer is not one of the provided options.

Do NOT reject for minor wording issues.

Respond strictly with:
VALID
or
INVALID: <reason>

Do not include explanations outside the specified format.
Do not add extra text.
"""


    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": mcq_json}
    ]

    return call_llm(messages, temperature=0.0)
