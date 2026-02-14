from app.llm_client import call_llm


def answer_question(mcq_json):
    system_prompt = """
You are a highly precise logical reasoning engine.

STRICT INSTRUCTIONS:
- Carefully analyze the question.
- Evaluate each option independently.
- Eliminate incorrect options using strict logical reasoning.
- Verify that the final selected option fully satisfies the question constraints.
- Think step-by-step internally, but DO NOT reveal your reasoning.
- Do NOT assume unstated facts.
- Do NOT guess.
- If uncertain, still choose the most logically defensible option.

OUTPUT RULES:
- Output ONLY a single capital letter: A, B, C, or D.
- No explanation.
- No punctuation.
- No extra words.
- No whitespace before or after.
"""

    user_prompt = f"""
Solve the following MCQ strictly according to logical reasoning:

{mcq_json}

Remember:
Output only ONE capital letter (A/B/C/D).
"""

    messages = [
        {"role": "system", "content": system_prompt.strip()},
        {"role": "user", "content": user_prompt.strip()}
    ]

    response = call_llm(messages, temperature=0.0).strip()

    # Safety normalization
    response = response.upper().strip()

    # Defensive filtering: extract only valid letter
    if response in ["A", "B", "C", "D"]:
        return response

    # Fallback: attempt to extract letter if model misbehaves
    for char in response:
        if char in ["A", "B", "C", "D"]:
            return char

    return None
