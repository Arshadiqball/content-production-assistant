"""Draft channel-sized marketing copy from a brief."""
from __future__ import annotations

LIMITS = {"post": 280, "newsletter": 1200, "script": 800, "article": 5000}

def draft(brief: dict, channel: str) -> dict:
    if channel not in LIMITS:
        raise ValueError("unknown channel")
    topic = brief.get("topic", "").strip()
    audience = brief.get("audience", "").strip()
    if not topic or not audience:
        raise ValueError("topic and audience are required")
    point = brief.get("point", "").strip()
    body = f"{topic} for {audience}."
    if point:
        body = f"{body} {point}"
    limit = LIMITS[channel]
    if len(body) > limit:
        body = body[: limit - 1] + "…"
    return {"channel": channel, "body": body, "calendar": [f"Day 1: {topic}"]}

def main() -> None:
    print(len(draft({"topic": "Parking", "audience": "families", "point": "x" * 400}, "post")["body"]) <= 280)

if __name__ == "__main__":
    main()
