from pathlib import Path
import re

KNOWLEDGE_DIR = Path("knowledge_base")

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by",
    "for", "from", "how", "i", "in", "is", "it", "of",
    "on", "or", "the", "to", "what", "when", "where",
    "which", "who", "why",
}


def meaningful_words(text: str) -> set[str]:
    words = set(re.findall(r"[a-z0-9]+", text.lower()))
    return words - STOP_WORDS


def load_sections(path: Path) -> list[dict]:
    text = path.read_text()
    sections = []
    current_title = None
    current_lines = []

    for line in text.splitlines():
        if line.startswith("## "):
            if current_title is not None:
                sections.append({
                    "source": str(path),
                    "title": current_title,
                    "text": " ".join(current_lines).strip(),
                })

            current_title = line[3:].strip()
            current_lines = []

        elif current_title is not None and line.strip():
            current_lines.append(line.strip())

    if current_title is not None:
        sections.append({
            "source": str(path),
            "title": current_title,
            "text": " ".join(current_lines).strip(),
        })

    return sections


def retrieve_matches(question: str) -> list[dict]:
    query_words = meaningful_words(question)
    matches = []

    for path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        for section in load_sections(path):
            searchable = f"{section['title']} {section['text']}"
            score = len(query_words & meaningful_words(searchable))

            if score > 0:
                matches.append({
                    "source": section["source"],
                    "section": section["title"],
                    "content": section["text"],
                    "score": score,
                })

    matches.sort(key=lambda item: item["score"], reverse=True)

    if not matches:
        return []

    best_score = matches[0]["score"]
    return [item for item in matches if item["score"] == best_score]


def retrieve(question: str) -> dict | None:
    matches = retrieve_matches(question)
    return matches[0] if matches else None
