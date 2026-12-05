from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from pycalendar_api import CalendarApi  


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

YEARS = [2023, 2024, 2025]


def generate_holidays():

    # Load environment variables
    load_dotenv(BASE_DIR / ".env")

    api_key = os.getenv("CALENDAR_API_KEY")

    if not api_key:
        raise ValueError(
            "CALENDAR_API_KEY introuvable dans le fichier .env"
        )

    # Initialize API client
    api = CalendarApi(api_key)

    holidays_data = []

    print("=== Récupération des jours fériés marocains ===\n")

    for year in YEARS:

        print(f"Récupération de l'année {year}...")

        holidays = api.holidays.year(year)

        for holiday in holidays:

            holidays_data.append({
                "date": holiday.date.isoformat(),
                "nom_ferie": holiday.description,
                "type": str(holiday.holiday_type.value),
                "statut": str(holiday.status.value),
                "annee": year,
                "pays": "Maroc"
            })

        print(f"{len(holidays)} jours fériés récupérés.")

    # Create DataFrame
    df = pd.DataFrame(holidays_data)

    if df.empty:
        raise ValueError(
            "Aucun jour férié récupéré depuis l'API."
        )

    # Remove duplicate dates
    df = df.drop_duplicates(subset=["date"])

    # Sort chronologically
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    # Export CSV
    output_path = DATA_DIR / "jours_feries.csv"

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n=== Génération terminée ===")

    print(f"Total des jours fériés : {len(df)}")

    print("\nRépartition par année :")
    print(df.groupby("annee").size())

    print("\nRépartition par type :")
    print(df["type"].value_counts())

    print("\nAperçu :")
    print(df.head(10))

    print(f"\nFichier créé : {output_path}")

    return df


if __name__ == "__main__":
    generate_holidays()
