from dataclasses import dataclass
import re
from typing import Dict, List
import unicodedata

from src.moderation_checker.banned_terms import BANNED_TERMS

LEETSPEAK_MAP = str.maketrans({
    "0": "o",
    "1": "i",
    "3": "e",
    "4": "a",
    "5": "s",
    "7": "t",
    "@": "a",
    "$": "s",
    "!": "i",
})


def normalize(text: str) -> str:
    # Unicode normalize
    text = unicodedata.normalize("NFKD", text)

    # Lowercase
    text = text.lower()

    # Leetspeak replacement
    text = text.translate(LEETSPEAK_MAP)

    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)

    # Collapse spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize(text: str) -> List[str]:
    return text.split()


def decide_action(severity: int) -> str:
    if severity == 0:
        return "allow"
    if severity <= 2:
        return "warn"
    if severity <= 4:
        return "mask"
    return "block"


@dataclass
class ModerationHit:
    term: str
    category: str
    severity: int


def moderate(text: str) -> Dict:
    normalized = normalize(text)
    tokens = tokenize(normalized)

    hits: List[ModerationHit] = []

    for banned in BANNED_TERMS:
        if banned.is_phrase:
            if banned.term in normalized:
                hits.append(
                    ModerationHit(banned.term, banned.category,
                                  banned.severity)
                )
        else:
            if banned.term in tokens:
                hits.append(
                    ModerationHit(banned.term, banned.category,
                                  banned.severity)
                )

    total_severity = sum(hit.severity for hit in hits)

    return {
        "allowed": total_severity == 0,
        "severity": total_severity,
        "hits": hits,
        "normalized": normalized,
        "action": decide_action(total_severity),
    }


def sanitize(text: str) -> str:
    for banned in BANNED_TERMS:
        pattern = re.escape(banned.term)
        if banned.is_phrase:
            text = re.sub(
                pattern,
                "*" * len(banned.term),
                text,
                flags=re.IGNORECASE,
            )
        else:
            text = re.sub(
                rf"\b{pattern}\b",
                "*" * len(banned.term),
                text,
                flags=re.IGNORECASE,
            )

    return text
