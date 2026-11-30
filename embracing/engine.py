"""Transparent, deterministic matching baseline for synthetic collaboration profiles."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Profile:
    id: str
    name: str
    skills: tuple[str, ...]
    goals: tuple[str, ...]
    interests: tuple[str, ...]


def tokens(values):
    return {v.strip().casefold() for v in values if v.strip()}


def overlap(a, b):
    a, b = tokens(a), tokens(b)
    return len(a & b) / len(a | b) if a | b else 0.0


def match(a: Profile, b: Profile):
    components = {"goals": overlap(a.goals, b.goals),
                  "interests": overlap(a.interests, b.interests),
                  "skills": overlap(a.skills, b.skills)}
    score = 0.5 * components['goals'] + 0.3 * components['interests'] + 0.2 * components['skills']
    return {"id": b.id, "name": b.name, "score": round(score, 4),
            "components": components,
            "shared_goals": sorted(tokens(a.goals) & tokens(b.goals)),
            "shared_interests": sorted(tokens(a.interests) & tokens(b.interests))}


def rank(subject, candidates):
    return sorted((match(subject, p) for p in candidates if p.id != subject.id),
                  key=lambda r: (-r['score'], r['id']))
