from app.pipeline import run_single_test

def run_batch_tests(n=15):
    valid_count = 0
    correct_count = 0
    total_runs = n

    for i in range(n):
        print(f"\nRunning Test {i+1}...")

        result = run_single_test()

        if "error" in result:
            print("Error:", result["error"])
            continue

        if "VALID" in result["validation"]:
            valid_count += 1

            if result["a_agent_correct"]:
                correct_count += 1

    print("\n===== RESULTS =====")
    print(f"Total Runs: {total_runs}")
    print(f"Valid Questions: {valid_count}")
    print(f"A-Agent Correct: {correct_count}")

    if valid_count > 0:
        accuracy = (correct_count / valid_count) * 100
        print(f"A-Agent Accuracy on Valid Questions: {accuracy:.2f}%")

if __name__ == "__main__":
    run_batch_tests(15)
