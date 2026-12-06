"""database.py - Optional SQLite storage for assessment history."""
import json
import sqlite3
from datetime import datetime
import pandas as pd

DB_FILE = "assessments.db"


def connect():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""CREATE TABLE IF NOT EXISTS assessments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT, name TEXT, grade INTEGER,
        answers TEXT, top_career TEXT, top_score REAL)""")
    return conn


def save_assessment(name, grade, answers, results):
    with connect() as conn:
        conn.execute(
            "INSERT INTO assessments (created_at, name, grade, answers, top_career, top_score)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M"), name, grade,
             json.dumps(answers), results.iloc[0]["Career"], float(results.iloc[0]["Score"])))


def load_history():
    with connect() as conn:
        return pd.read_sql_query(
            "SELECT id, created_at AS Date, name AS Name, grade AS Class, "
            "top_career AS 'Top Career', top_score AS Score "
            "FROM assessments ORDER BY id DESC", conn)


def clear_history():
    with connect() as conn:
        conn.execute("DELETE FROM assessments")
