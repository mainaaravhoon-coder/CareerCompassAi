"""engine.py - Rule-based recommendation engine (no machine learning).

How the score works:
  For each category we count how many of the career's items the student
  selected, divide by the number of items the career lists, and multiply
  by the category weight. The weights add up to 100, so the final
  compatibility score is a percentage from 0 to 100.
"""
import pandas as pd
from careers import CAREERS

WEIGHTS = {"subjects": 25, "interests": 25, "skills": 20,
           "environments": 10, "strengths": 20}

LABELS = {"subjects": "subjects", "interests": "interests", "skills": "skills",
          "environments": "work environment", "strengths": "strengths"}


def score_career(career, answers):
    """Return (total score, score per category, matched items) for one career."""
    breakdown, matches, total = {}, {}, 0.0
    for category, weight in WEIGHTS.items():
        wanted = set(career[category])
        chosen = set(answers.get(category, []))
        matched = sorted(wanted & chosen)
        points = weight * len(matched) / len(wanted) if wanted else 0
        breakdown[category] = round(points, 1)
        matches[category] = matched
        total += points
    return round(total, 1), breakdown, matches


def explain(matches):
    """Build a plain-English reason from the matched items."""
    parts = [f"your {LABELS[c]} ({', '.join(items)})"
             for c, items in matches.items() if items]
    if not parts:
        return "This career had only a weak match with your answers."
    return "Recommended because it matches " + "; ".join(parts) + "."


def recommend(answers, top_n=5):
    """Score every career and return the top N as a Pandas DataFrame."""
    rows = []
    for career in CAREERS:
        total, breakdown, matches = score_career(career, answers)
        rows.append({"Career": career["name"], "Score": total,
                     **{c.title(): breakdown[c] for c in WEIGHTS},
                     "Reason": explain(matches),
                     "Description": career["description"],
                     "Key Skills": ", ".join(career["skills"]),
                     "Learning Path": career["path"]})
    df = pd.DataFrame(rows).sort_values("Score", ascending=False)
    return df.head(top_n).reset_index(drop=True)
