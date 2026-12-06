# CareerCompass AI

A rule-based career recommendation system for school students (Class 12 CS/AI project).

## Run
```
pip install -r requirements.txt
streamlit run app.py
```

## Files
| File | Purpose |
|---|---|
| app.py | Streamlit interface: Home, Assessment, Results, Report, History |
| careers.py | Answer options and 14 predefined career profiles |
| engine.py | Weighted rule-based scoring, ranking and explanations |
| validation.py | Form input checks with clear error messages |
| charts.py | Plotly bar, stacked and radar charts |
| database.py | Optional SQLite history (assessments.db) |

## Scoring
Score = sum over categories of weight x (matched items / items in career profile).
Weights: Subjects 25, Interests 25, Skills 20, Environment 10, Strengths 20 (total 100).
This is a transparent expert-rule system; no machine-learning model is used.
