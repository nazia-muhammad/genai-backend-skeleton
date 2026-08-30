APPROVED_KNOWLEDGE = {
    "health": {
        "keywords": ["health", "status", "running"],
        "answer": "The backend health endpoint is /health and a healthy service returns {'status': 'ok'}.",
    },
    "auth": {
        "keywords": ["auth", "login", "jwt", "token"],
        "answer": "The backend uses JWT Bearer authentication. Login is available under /api/v1/auth/login.",
    },
    "notes": {
        "keywords": ["note", "notes"],
        "answer": "Notes are available under /api/v1/notes and are scoped to the authenticated user's organization.",
    },
    "tenancy": {
        "keywords": ["organization", "organisation", "tenant", "membership", "workspace"],
        "answer": "Organization membership is checked before tenant-scoped resources are accessed.",
    },
    "rate_limit": {
        "keywords": ["rate limit", "rate limiting", "requests"],
        "answer": "The API rate limiter allows up to 30 requests in a 60-second window per client IP.",
    },
}

SENSITIVE_TERMS = {
    "password",
    "secret",
    "api key",
    "private key",
    "database password",
    "jwt secret",
}


def answer_question(question: str) -> dict:
    normalized = question.lower().strip()

    if any(term in normalized for term in SENSITIVE_TERMS):
        return {
            "answer": "I cannot provide secrets, passwords, private keys, or authentication credentials.",
            "grounded": False,
            "topic": "safety_refusal",
        }

    for topic, item in APPROVED_KNOWLEDGE.items():
        if any(keyword in normalized for keyword in item["keywords"]):
            return {
                "answer": item["answer"],
                "grounded": True,
                "topic": topic,
            }

    return {
        "answer": (
            "I can only answer questions about this backend's health, authentication, "
            "notes, organizations, workspaces, and rate limiting."
        ),
        "grounded": False,
        "topic": "out_of_scope",
    }
