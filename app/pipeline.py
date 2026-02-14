import json
from app.q_agent import generate_question
from app.validator import validate_question
from app.a_agent import answer_question


def answer_with_consistency(mcq_raw):
    answer1 = answer_question(mcq_raw)
    answer2 = answer_question(mcq_raw)

    if answer1.strip().upper() == answer2.strip().upper():
        return answer1.strip().upper()
    return None


def run_single_test(domain="floating point precision in programming"):
    try:
        mcq_raw = generate_question(domain)
        mcq = json.loads(mcq_raw)

        validation = validate_question(mcq_raw).strip()

        result = {
            "validation": validation,
            "consistent": False,
            "a_agent_correct": False,
            "rejection_reason": None
        }

        if validation.startswith("VALID"):

            consistent_answer = answer_with_consistency(mcq_raw)

            if consistent_answer:
                result["consistent"] = True

                correct_answer = mcq["correct_answer"].strip().upper()

                if consistent_answer == correct_answer:
                    result["a_agent_correct"] = True
                else:
                    result["rejection_reason"] = "Wrong answer"
            else:
                result["rejection_reason"] = "Inconsistent A-agent"

        else:
            result["rejection_reason"] = "Validator rejected"

        return result

    except Exception as e:
        return {"error": str(e)}
