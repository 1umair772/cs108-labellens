import re
import sqlite3
from thefuzz import process
from db_manager import DB_NAME

def normalize_token(token):
    """Fixes common OCR typos like E62I -> E621 and E47O -> E470 before fuzzy matching."""
    token = token.strip().upper()
    # Fix 'I' or 'L' misread as '1' and 'O' misread as '0' inside E-numbers
    token = re.sub(r'\bE(\d{2,3})[IL]\b', r'E\g<1>1', token)
    token = re.sub(r'\bE(\d{2,3})O\b', r'E\g<1>0', token)
    return token

def analyze_ingredients(raw_text, prefs):
    """
    Tokenizes raw ingredient text, fuzzy-matches against the SQLite additives table,
    and returns color-coded risk assessments based on active dietary preferences.
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT code_or_name, common_name, category, explanation FROM additives")
    db_rows = cursor.fetchall()
    conn.close()

    db_dict = {row[0]: row for row in db_rows}
    db_keys = list(db_dict.keys())

    # Split ingredients by commas, semicolons, parentheses, or newlines
    tokens = [t.strip() for t in re.split(r'[,;\(\)\n]+', raw_text) if len(t.strip()) > 1]

    analysis_results = []

    for raw_token in tokens:
        cleaned = normalize_token(raw_token)
        best_match, score = process.extractOne(cleaned, db_keys)

        if score >= 80:
            code, common_name, category, explanation = db_dict[best_match]

            tag_color = "green"
            status_label = "Safe / Acceptable"

            if category == "halal_haram" and prefs["halal"]:
                tag_color = "red"
                status_label = "Avoid (Haram / Non-Halal)"
            elif category == "doubtful" and prefs["halal"]:
                tag_color = "yellow"
                status_label = "Doubtful (Mushbooh - Verify Source)"
            elif category == "sugar" and prefs["diabetes"]:
                tag_color = "red"
                status_label = "Warning (Hidden Sugar / High GI)"
            elif category == "allergen" and prefs["allergies"]:
                tag_color = "red"
                status_label = "Warning (Common Allergen)"
            elif category in ("doubtful", "sugar", "allergen"):
                tag_color = "yellow"
                status_label = "Notice (Flagged Additive)"

            analysis_results.append({
                "input": raw_token,
                "matched": f"{common_name} ({code})",
                "score": score,
                "color": tag_color,
                "status": status_label,
                "explanation": explanation
            })
        else:
            analysis_results.append({
                "input": raw_token,
                "matched": "Unrecognized / General Ingredient",
                "score": score,
                "color": "yellow",
                "status": "Unverified",
                "explanation": "Not flagged in the additive/allergen database. Likely a standard base ingredient."
            })

    return analysis_results