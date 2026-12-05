
from pathlib import Path
from datetime import date

import pandas as pd

from utils.calculations import (
    load_holidays,
    count_working_days,
    theoretical_working_days
)


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def generate_details():

    # Charger les jours fériés officiels
    holidays = load_holidays()

    print(f"{len(holidays)} jours fériés officiels chargés.")

    # Charger les demandes d'absence
    requests = pd.read_csv(
        DATA_DIR / "demandes_absence.csv"
    )

    # Charger les relations demande-employé
    assignments = pd.read_csv(
        DATA_DIR / "affectations_absence.csv"
    )

    # Vérifier les colonnes sources
    if not {"num_dem", "date_debut", "date_fin"}.issubset(requests.columns):
        raise ValueError(
            "Colonnes manquantes dans demandes_absence.csv"
        )

    if not {"num_demande", "code_employee"}.issubset(assignments.columns):
        raise ValueError(
            "Colonnes manquantes dans affectations_absence.csv"
        )

    # Associer chaque demande à son employé
    details = requests.merge(
        assignments,
        left_on="num_dem",
        right_on="num_demande",
        how="inner",
        validate="one_to_one"
    )

    if len(details) != len(requests):
        raise ValueError(
            "Certaines demandes ne possèdent pas d'affectation employé."
        )

    details_list = []

    # Pré-calculer les jours ouvrables théoriques de chaque année
    theoretical_days_by_year = {
        year: theoretical_working_days(year, holidays)
        for year in range(2023, 2026)
    }

    for _, row in details.iterrows():

        start_date = date.fromisoformat(row["date_debut"])
        end_date = date.fromisoformat(row["date_fin"])

        if end_date < start_date:
            raise ValueError(
                f"Date invalide pour la demande {row['num_dem']}"
            )

        # Calculer les jours d'absence réels
        # en excluant les weekends et les jours fériés
        nb_jour = count_working_days(
            start_date,
            end_date,
            holidays
        )

        # Jours ouvrables théoriques de l'année de début
        theoretical_days = theoretical_days_by_year.get(
            start_date.year
        )

        if theoretical_days is None or theoretical_days == 0:
            raise ValueError(
                f"Année invalide pour la demande {row['num_dem']}"
            )

        # Calculer le taux d'absentéisme
        taux = (nb_jour / theoretical_days) * 100

        details_list.append({
            "num_demande": int(row["num_dem"]),
            "code_employee": int(row["code_employee"]),
            "nb_jour": nb_jour,
            "taux_absenteisme": round(taux, 2)
        })

    # Créer le DataFrame
    df = pd.DataFrame(details_list)

    # Vérifier les détails générés
    if len(df) != len(requests):
        raise ValueError(
            "Le nombre de détails est incorrect."
        )

    if df["num_demande"].duplicated().any():
        raise ValueError(
            "Une demande possède plusieurs détails."
        )

    if df["code_employee"].isna().any():
        raise ValueError(
            "Certains employés ne sont pas identifiés."
        )

    if (df["nb_jour"] < 0).any():
        raise ValueError(
            "Un nombre de jours d'absence négatif a été détecté."
        )

    # Exporter le CSV
    df.to_csv(
        DATA_DIR / "details_absence.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\n=== Génération des détails d'absence ===")

    print(f"Nombre de détails : {len(df)}")

    print("\nAperçu des détails :")
    print(df.head(10))

    print("\nStatistiques des jours d'absence :")
    print(df["nb_jour"].describe())

    print("\nStatistiques du taux d'absentéisme :")
    print(df["taux_absenteisme"].describe())

    print("\nFichier details_absence.csv généré avec succès !")

    return df


if __name__ == "__main__":
    generate_details()
