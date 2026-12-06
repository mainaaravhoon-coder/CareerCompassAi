"""validation.py - Checks the assessment form before scoring."""
import re

MIN_PICKS = {"subjects": 1, "interests": 1, "skills": 1,
             "environments": 1, "strengths": 1}


def validate(name, grade, answers):
    """Return a list of error messages. An empty list means the input is valid."""
    errors = []
    name = name.strip()
    if not name:
        errors.append("Please enter your name.")
    elif len(name) > 50:
        errors.append("Name must be 50 characters or fewer.")
    elif not re.fullmatch(r"[A-Za-z .'-]+", name):
        errors.append("Name may contain only letters, spaces, dots, hyphens and apostrophes.")
    if grade not in (9, 10, 11, 12):
        errors.append("Class must be 9, 10, 11 or 12.")
    for category, minimum in MIN_PICKS.items():
        if len(answers.get(category, [])) < minimum:
            errors.append(f"Select at least {minimum} option in '{category.title()}'.")
    return errors
