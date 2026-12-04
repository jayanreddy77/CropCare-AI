import os
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DB_PATH = Path(
    os.getenv(
        "CROPCARE_DB_PATH",
        str(ROOT / "backend" / "plant_disease.db")
    )
)

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def get_connection():
    return sqlite3.connect(DB_PATH, timeout=30)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diseases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name TEXT UNIQUE,
            crop_name TEXT,
            symptoms TEXT,
            causes TEXT,
            prevention TEXT,
            treatment TEXT,
            fertilizer_recommendation TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(diseases)")
    columns = [column[1] for column in cursor.fetchall()]

    if "fertilizer_recommendation" not in columns:
        cursor.execute("""
            ALTER TABLE diseases
            ADD COLUMN fertilizer_recommendation TEXT
        """)

    conn.commit()
    conn.close()


def add_disease(
    disease_name,
    crop_name,
    symptoms,
    causes,
    prevention,
    treatment,
    fertilizer_recommendation=""
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO diseases (
            disease_name, crop_name, symptoms, causes,
            prevention, treatment, fertilizer_recommendation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        disease_name, crop_name, symptoms, causes,
        prevention, treatment, fertilizer_recommendation
    ))

    conn.commit()
    conn.close()


def get_disease(disease_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT disease_name, crop_name, symptoms, causes,
               prevention, treatment, fertilizer_recommendation
        FROM diseases
        WHERE disease_name = ?
    """, (disease_name,))

    result = cursor.fetchone()
    conn.close()

    if result is None:
        return None

    return {
        "disease_name": result[0],
        "crop_name": result[1],
        "symptoms": result[2],
        "causes": result[3],
        "prevention": result[4],
        "treatment": result[5],
        "fertilizer_recommendation": result[6]
    }


if __name__ == "__main__":
    create_table()
    print("Disease database updated successfully!")
    print("Database location:", DB_PATH)
