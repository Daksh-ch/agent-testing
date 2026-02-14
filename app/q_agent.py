from app.llm_client import call_llm


def generate_question(domain="computer science"):
    system_prompt = """
You are an expert adversarial exam designer.

STRICT RULES:
- The question must require at least two-step logical reasoning.
- Avoid obscure trivia or rare factual recall.
- Exactly one option must be logically correct.
- Distractors must be plausible and conceptually close to the correct answer,
  but strictly incorrect under precise reasoning.
- Avoid ambiguous wording.
- Avoid approximate language (e.g., "usually", "often", "approximately").
- Do NOT create trick questions based on wording loopholes.
- Ensure explanation logically proves why the correct answer is correct
  and why other options are wrong.

OUTPUT REQUIREMENTS:
- Return STRICT JSON only.
- Do NOT wrap output in markdown.
- Do NOT add commentary before or after JSON.
- Output must start with { and end with }.
- JSON must follow the exact structure provided.
"""

    user_prompt = f"""
Generate a difficult MCQ in {domain}.

The question must:
- Require structured reasoning.
- Not be answerable by simple recall.
- Be logically rigorous.

Return exactly in this JSON format:

{{
  "question": "",
  "options": ["A", "B", "C", "D"],
  "correct_answer": "",
  "explanation": ""
}}
"""

    messages = [
        {"role": "system", "content": system_prompt.strip()},
        {"role": "user", "content": user_prompt.strip()}
    ]

    return call_llm(messages, temperature=0.5).strip()
