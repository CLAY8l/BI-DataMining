
from pathlib import Path
from datetime import date, timedelta

import pandas as pd

from utils.calculations import load_holidays, is_working_day, count_working_days


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def validate_dataset():

    print("======================================")
    print(" VALIDATION DU DATASET")
    print("======================================")

    # Charger les fichiers
    cities = pd.read_csv(DATA_DIR / "villes.csv")
    categories = pd.read_csv(DATA_DIR / "categories.csv")
    employees = pd.read_csv(DATA_DIR / "employees.csv")
    profiles = pd.read_csv(DATA_DIR / "profils_employes.csv")
    requests = pd.read_csv(DATA_DIR / "demandes_absence.csv")
    assignments = pd.read_csv(DATA_DIR / "affectations_absence.csv")
    details = pd.read_csv(DATA_DIR / "details_absence.csv")

    holidays = load_holidays()

    errors = []

    def check(condition, message):
        if condition:
            print(f"[OK] {message}")
        else:
            print(f"[ERREUR] {message}")
            errors.append(message)

    # 1. Nombre d'enregistrements
    print("\n--- 1. Nombre d'enregistrements ---")

    check(len(cities) == 12, "12 villes")
    check(len(categories) == 6, "6 catégories")
    check(len(employees) == 550, "550 employés")
    check(len(requests) == 10000, "10 000 demandes")
    check(len(assignments) == 10000, "10 000 affectations")
    check(len(details) == 10000, "10 000 détails")

    # 2. Identifiants uniques
    print("\n--- 2. Identifiants ---")

    check(cities["id_ville"].is_unique, "Identifiants des villes uniques")
    check(categories["id_categorie"].is_unique, "Identifiants des catégories uniques")
    check(employees["code_emp"].is_unique, "Identifiants des employés uniques")
    check(requests["num_dem"].is_unique, "Identifiants des demandes uniques")
    check(details["num_demande"].is_unique, "Une seule ligne détail par demande")

    # 3. Clés étrangères
    print("\n--- 3. Relations entre les tables ---")

    check(
        employees["id_ville"].isin(cities["id_ville"]).all(),
        "Chaque employé possède une ville valide"
    )

    check(
        requests["id_categorie"].isin(categories["id_categorie"]).all(),
        "Chaque demande possède une catégorie valide"
    )

    check(
        assignments["code_employee"].isin(employees["code_emp"]).all(),
        "Chaque affectation référence un employé valide"
    )

    check(
        assignments["num_demande"].isin(requests["num_dem"]).all(),
        "Chaque affectation référence une demande valide"
    )

    check(
        details["num_demande"].isin(requests["num_dem"]).all(),
        "Chaque détail référence une demande valide"
    )

    # 4. Profils des employés
    print("\n--- 4. Profils des employés ---")

    profile_counts = profiles["profil_absence"].value_counts()

    check(profile_counts.get("Faible", 0) == 275, "275 profils Faible")
    check(profile_counts.get("Modéré", 0) == 165, "165 profils Modéré")
    check(profile_counts.get("Élevé", 0) == 110, "110 profils Élevé")

    # 5. Répartition des statuts
    print("\n--- 5. Statuts des demandes ---")

    status_counts = requests["status"].value_counts()

    check(status_counts.get("Acceptée", 0) == 8000, "8 000 demandes acceptées")
    check(status_counts.get("Refusée", 0) == 1200, "1 200 demandes refusées")
    check(status_counts.get("En attente", 0) == 800, "800 demandes en attente")

    # 6. Période des demandes
    print("\n--- 6. Période des demandes ---")

    requests["date_debut"] = pd.to_datetime(requests["date_debut"]).dt.date
    requests["date_fin"] = pd.to_datetime(requests["date_fin"]).dt.date

    check(
        requests["date_debut"].between(
            date(2023, 1, 1), date(2025, 12, 31)
        ).all(),
        "Toutes les dates de début sont dans 2023-2025"
    )

    check(
        requests["date_fin"].between(
            date(2023, 1, 1), date(2025, 12, 31)
        ).all(),
        "Toutes les dates de fin sont dans 2023-2025"
    )

    check(
        (requests["date_fin"] >= requests["date_debut"]).all(),
        "Toutes les dates de fin sont après les dates de début"
    )

    # 7. Catégorie maternité
    print("\n--- 7. Congés maternité ---")

    maternity = requests[requests["id_categorie"] == 3].merge(
        assignments,
        left_on="num_dem",
        right_on="num_demande"
    ).merge(
        profiles[["code_emp", "sexe"]],
        left_on="code_employee",
        right_on="code_emp"
    )

    check(
        (maternity["sexe"] == "Féminin").all(),
        "Tous les congés maternité concernent des femmes"
    )

    check(
        (
            maternity.apply(
                lambda row: (
                    row["date_fin"] - row["date_debut"]
                ).days == 97,
                axis=1
            )
        ).all(),
        "Tous les congés maternité durent 98 jours calendaires"
    )

    # 8. Jours ouvrables et jours fériés
    print("\n--- 8. Calendrier marocain ---")

    ordinary = requests[requests["id_categorie"] != 3]

    check(
        all(
            is_working_day(day, holidays)
            for day in ordinary["date_debut"]
        ),
        "Les absences ordinaires commencent un jour ouvrable"
    )

    # 9. Nombre de jours dans les détails
    print("\n--- 9. Détails des absences ---")

    merged = requests.merge(
        assignments,
        left_on="num_dem",
        right_on="num_demande"
    ).merge(
        details,
        left_on="num_dem",
        right_on="num_demande",
        suffixes=("_request", "_detail")
    )

    expected_days = merged.apply(
        lambda row: count_working_days(
            row["date_debut"],
            row["date_fin"],
            holidays
        ),
        axis=1
    )

    check(
        (expected_days.to_numpy() == merged["nb_jour"].to_numpy()).all(),
        "Les jours d'absence correspondent au calendrier marocain"
    )

    # 10. Absences sans chevauchement
    print("\n--- 10. Chevauchements ---")

    intervals = requests.merge(
        assignments,
        left_on="num_dem",
        right_on="num_demande"
    )

    overlap_found = False

    for employee_id, group in intervals.groupby("code_employee"):

        group = group.sort_values("date_debut")
        previous_end = None

        for _, row in group.iterrows():

            if previous_end is not None and row["date_debut"] <= previous_end:
                overlap_found = True
                break

            previous_end = row["date_fin"]

        if overlap_found:
            break

    check(
        not overlap_found,
        "Aucun chevauchement entre les demandes d'un même employé"
    )

    # Résultat final
    print("\n======================================")

    if errors:
        print(f"VALIDATION ÉCHOUÉE : {len(errors)} erreur(s)")
        for error in errors:
            print("-", error)
    else:
        print("VALIDATION RÉUSSIE !")
        print("Tous les contrôles sont passés.")

    print("======================================")


if __name__ == "__main__":
    validate_dataset()
