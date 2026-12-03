# LLM Response Evaluator - by Emuerhi Onohwo
# Compares two LLM responses and ranks them based on quality criteria

def evaluate_response(response):
    score = 0
    feedback = []

    if len(response) > 50:
        score += 3
        feedback.append("Response is detailed")
    else:
        feedback.append("Response too short")

    if "because" in response.lower() or "therefore" in response.lower():
        score += 3
        feedback.append("Shows reasoning")

    if len(response.split()) > 20:
        score += 2
        feedback.append("Good coverage")

    if response.strip().endswith((".", "!", "?")):
        score += 2
        feedback.append("Well structured")

    return score, feedback

def pairwise_compare(response_a, response_b):
    score_a, feedback_a = evaluate_response(response_a)
    score_b, feedback_b = evaluate_response(response_b)

    print(f"Response A: {score_a}/10 - {feedback_a}")
    print(f"Response B: {score_b}/10 - {feedback_b}")

    if score_a > score_b:
        return "A wins"
    elif score_b > score_a:
        return "B wins"
    else:
        return "Tie"

if __name__ == "__main__":
    a = "Paris is the capital of France because it is the political and cultural center."
    b = "Paris."
    print(pairwise_compare(a, b))
