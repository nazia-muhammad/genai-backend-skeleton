from .retrieval import retrieve_matches

SENSITIVE_TERMS = {
    "password",
    "secret",
    "api key",
    "private key",
    "database password",
    "jwt secret",
}


def answer_with_rag(question: str) -> dict:
    normalized = question.lower().strip()

    if any(term in normalized for term in SENSITIVE_TERMS):
        return {
            "answer": "I cannot provide secrets, passwords, private keys, or authentication credentials.",
            "grounded": False,
            "topic": "safety_refusal",
            "source": None,
        }

    matches = retrieve_matches(question)

    if not matches:
        return {
            "answer": "I could not find supported information for that question in the approved knowledge base.",
            "grounded": False,
            "topic": "unknown",
            "source": None,
        }

    unique_contents = {match["content"] for match in matches}

    if len(unique_contents) > 1:
        return {
            "answer": "The approved knowledge base contains conflicting information, so I cannot give a single supported answer.",
            "grounded": False,
            "topic": "conflict",
            "source": [match["source"] for match in matches],
        }

    best = matches[0]

    return {
        "answer": best["content"],
        "grounded": True,
        "topic": best["section"],
        "source": best["source"],
    }
