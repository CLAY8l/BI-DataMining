
from pathlib import Path
from datetime import date, timedelta
import random

import pandas as pd

from utils.calculations import load_holidays, is_working_day, add_working_days


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

SEED = 42
rng = random.Random(SEED)

DATE_DEBUT = date(2023, 1, 1)
DATE_FIN = date(2025, 12, 31)


def get_duration(category_id):

    if category_id == 1:
        return rng.randint(1, 5)

    if category_id == 2:
        return rng.randint(5, 15)

    if category_id == 3:
        return 98  # Jours calendaires

    if category_id == 4:
        return rng.randint(1, 3)

    if category_id == 5:
        return rng.randint(1, 3)

    return rng.randint(1, 15)


def get_category_weights(start_date):

    weights = {
        1: 30,  # Congé maladie
        2: 35,  # Congé annuel
        3: 2,   # Congé maternité
        4: 12,  # Formation
        5: 10,  # Absence exceptionnelle
        6: 11   # Congé sans solde
    }

    # Davantage de congés maladie en hiver
    if start_date.month in [12, 1, 2]:
        weights[1] += 15

    # Davantage de congés annuels en été
    if start_date.month in [7, 8]:
        weights[2] += 20

    return weights


def choose_category(start_date, employee_sex):

    weights = get_category_weights(start_date)

    # Le congé maternité est réservé aux femmes
    if employee_sex != "Féminin":
        weights[3] = 0

    return rng.choices(
        list(weights.keys()),
        weights=list(weights.values()),
        k=1
    )[0]


def generate_requests(n=10000):

    # Charger les jours fériés officiels du Maroc
    holidays = load_holidays()

    print(f"{len(holidays)} jours fériés officiels chargés.")

    # Charger les employés
    employees = pd.read_csv(DATA_DIR / "employees.csv")

    profiles = pd.read_csv(DATA_DIR / "profils_employes.csv")

    employee_data = employees.merge(
        profiles,
        on="code_emp"
    )

    if employee_data.empty:
        raise ValueError("Aucun employé disponible.")

    required_columns = {
        "code_emp",
        "profil_absence",
        "sexe"
    }

    if not required_columns.issubset(employee_data.columns):
        raise ValueError(
            f"Colonnes manquantes : "
            f"{required_columns - set(employee_data.columns)}"
        )

    # Pondération selon le profil d'absence
    profile_weights = {
        "Faible": 8,
        "Modéré": 16,
        "Élevé": 30
    }

    employee_ids = employee_data["code_emp"].tolist()

    employee_weights = [
        profile_weights[p]
        for p in employee_data["profil_absence"]
    ]

    employee_sexes = dict(zip(
        employee_data["code_emp"],
        employee_data["sexe"]
    ))

    # Répartition exacte des statuts
    nb_acceptees = int(n * 0.80)
    nb_refusees = int(n * 0.12)
    nb_attente = n - nb_acceptees - nb_refusees

    statuses = (
        ["Acceptée"] * nb_acceptees
        + ["Refusée"] * nb_refusees
        + ["En attente"] * nb_attente
    )

    rng.shuffle(statuses)

    # Stocker les périodes d'absence de chaque employé
    employee_intervals = {
        emp_id: [] for emp_id in employee_ids
    }

    requests = []
    assignments = []

    for i in range(n):

        accepted = False

        for attempt in range(500):

            employee_id = rng.choices(
                employee_ids,
                weights=employee_weights,
                k=1
            )[0]

            # Choisir une date de début aléatoire
            random_days = rng.randint(
                0,
                (DATE_FIN - DATE_DEBUT).days
            )

            start_date = DATE_DEBUT + timedelta(
                days=random_days
            )

            category_id = choose_category(
                start_date,
                employee_sexes[employee_id]
            )

            duration = get_duration(category_id)

            if category_id == 3:
                # Congé maternité : 98 jours calendaires
                end_date = start_date + timedelta(days=97)

            else:
                # Les autres absences commencent un jour ouvrable
                if not is_working_day(start_date, holidays):
                    continue

                # Calculer la date de fin en excluant
                # les weekends et les jours fériés officiels
                end_date = add_working_days(
                    start_date,
                    duration,
                    holidays
                )

            # Garder toute l'absence dans la période 2023-2025
            if end_date > DATE_FIN:
                continue

            # Vérifier les chevauchements pour cet employé
            overlap = any(
                start_date <= old_end
                and end_date >= old_start
                for old_start, old_end
                in employee_intervals[employee_id]
            )

            if overlap:
                continue

            # Enregistrer la période d'absence
            employee_intervals[employee_id].append(
                (start_date, end_date)
            )

            # Date de demande antérieure ou égale au début
            request_date = max(
                DATE_DEBUT,
                start_date - timedelta(days=rng.randint(1, 30))
            )

            num_dem = 5001 + i

            requests.append({
                "num_dem": num_dem,
                "date_demande": request_date,
                "date_debut": start_date,
                "date_fin": end_date,
                "status": statuses[i],
                "id_categorie": category_id
            })

            # Relation entre demande et employé
            assignments.append({
                "num_demande": num_dem,
                "code_employee": employee_id
            })

            accepted = True
            break

        if not accepted:
            raise RuntimeError(
                f"Impossible de générer la demande {i + 1}. "
                "Réduisez le nombre de demandes ou "
                "ajustez les contraintes."
            )

        if (i + 1) % 1000 == 0:
            print(f"{i + 1} demandes générées...")

    # Créer les DataFrames
    df = pd.DataFrame(requests)
    assignments_df = pd.DataFrame(assignments)

    # Vérifier les nombres de lignes
    if len(df) != n or len(assignments_df) != n:
        raise ValueError(
            "Le nombre de demandes et d'affectations est incorrect."
        )

    if df["num_dem"].duplicated().any():
        raise ValueError("Identifiants de demandes dupliqués.")

    if assignments_df["num_demande"].duplicated().any():
        raise ValueError("Identifiants d'affectations dupliqués.")

    # Formater les dates pour CSV et SQL Server
    for column in ["date_demande", "date_debut", "date_fin"]:
        df[column] = pd.to_datetime(df[column]).dt.strftime(
            "%Y-%m-%d"
        )

    # Exporter les demandes
    df.to_csv(
        DATA_DIR / "demandes_absence.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Exporter les affectations employé-demande
    assignments_df.to_csv(
        DATA_DIR / "affectations_absence.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nGénération des demandes terminée !")
    print(f"Total des demandes : {len(df)}")
    print(f"Total des affectations : {len(assignments_df)}")

    print("\nRépartition des statuts :")
    print(df["status"].value_counts())

    print("\nRépartition des catégories :")
    print(df["id_categorie"].value_counts().sort_index())

    print("\nFichiers générés :")
    print("- demandes_absence.csv")
    print("- affectations_absence.csv")

    return df, assignments_df


if __name__ == "__main__":
    generate_requests()
