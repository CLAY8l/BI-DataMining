
from datetime import date, timedelta
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_holidays() -> set[date]:
    """Charge les jours fériés marocains officiels."""
    file_path = DATA_DIR / "jours_feries.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Fichier des jours fériés introuvable : {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {"date", "statut"}
    if not required_columns.issubset(df.columns):
        raise ValueError(
            f"Colonnes manquantes dans jours_feries.csv : "
            f"{required_columns - set(df.columns)}"
        )

    # Pour les calculs historiques, on utilise uniquement
    # les jours fériés confirmés officiellement.
    official = df[
        df["statut"].astype(str).str.strip().str.lower() == "official"
    ]

    return set(pd.to_datetime(official["date"]).dt.date)


def is_working_day(day: date, holidays: set[date]) -> bool:
    """Vérifie si une date est un jour ouvrable."""
    return day.weekday() < 5 and day not in holidays


def count_working_days(
    start_date: date,
    end_date: date,
    holidays: set[date]
) -> int:
    """Compte les jours ouvrables entre deux dates incluses."""
    if end_date < start_date:
        return 0

    total = 0
    current = start_date

    while current <= end_date:
        if is_working_day(current, holidays):
            total += 1

        current += timedelta(days=1)

    return total


def add_working_days(
    start_date: date,
    number_of_days: int,
    holidays: set[date]
) -> date:
    """Calcule la date de fin en comptant les jours ouvrables."""
    if number_of_days < 1:
        raise ValueError("Le nombre de jours doit être supérieur à zéro.")

    current = start_date
    counted_days = 0

    while counted_days < number_of_days:
        if is_working_day(current, holidays):
            counted_days += 1

        if counted_days < number_of_days:
            current += timedelta(days=1)

    return current


def theoretical_working_days(year: int, holidays: set[date]) -> int:
    """Compte les jours ouvrables d'une année complète."""
    return count_working_days(
        date(year, 1, 1),
        date(year, 12, 31),
        holidays
    )
