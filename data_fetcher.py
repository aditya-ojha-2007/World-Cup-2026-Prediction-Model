
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def load_project_data():
    teams = pd.read_csv(DATA_DIR / "teams.csv")
    fixtures = pd.read_csv(DATA_DIR / "round_of_32_fixtures.csv").fillna("")
    bracket = pd.read_csv(DATA_DIR / "knockout_bracket.csv")
    return teams, fixtures, bracket

def save_uploaded_teams(uploaded_file):
    df = pd.read_csv(uploaded_file)
    required = {"team", "group", "confederation", "elo", "status"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Uploaded teams file is missing columns: {missing}")
    df.to_csv(DATA_DIR / "teams.csv", index=False)
    return df
