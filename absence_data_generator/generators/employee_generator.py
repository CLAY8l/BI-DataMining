
from pathlib import Path
import random
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

SEED = 42

rng = random.Random(SEED)

PRENOMS_MASCULINS = [
    "Youssef", "Hamza", "Mehdi", "Amine", "Othmane",
    "Ayoub", "Anas", "Khalid", "Mohamed", "Rachid",
    "Omar", "Reda", "Zakaria", "Bilal", "Adil",
    "Soufiane", "Ilyas", "Hicham", "Karim", "Yassine"
]

PRENOMS_FEMININS = [
    "Salma", "Imane", "Sara", "Fatima", "Nadia",
    "Khadija", "Meryem", "Amina", "Hajar", "Sanae",
    "Zineb", "Ghita", "Houda", "Samira", "Laila",
    "Asmaa", "Ikram", "Chaimae", "Siham", "Hanane"
]

NOMS_MAROCAINS = [
    "El Amrani", "Benali", "Alaoui", "Berrada",
    "Tazi", "Chraibi", "Bennani", "Idrissi",
    "Lahlou", "El Fassi", "Bouzid", "Tahiri",
    "Mansouri", "Belkadi", "Ouazzani", "Filali",
    "Amrani", "Naciri", "Rami", "Kadiri"
]

SERVICES = [
    "Ressources Humaines",
    "Informatique",
    "Finance",
    "Marketing",
    "Commercial",
    "Logistique"
]


def generate_employees(n=550):

    cities = pd.read_csv(DATA_DIR / "villes.csv")

    city_ids = cities["id_ville"].tolist()

    service_assignments = [
        SERVICES[i % len(SERVICES)] for i in range(n)
    ]
    rng.shuffle(service_assignments)

    profiles = (
        ["Faible"] * int(n * 0.50)
        + ["Modéré"] * int(n * 0.30)
        + ["Élevé"] * (n - int(n * 0.50) - int(n * 0.30))
    )

    rng.shuffle(profiles)

    employees = []
    employee_profiles = []

    for i in range(n):

        sexe = rng.choice(["Masculin", "Féminin"])

        prenom = (
            rng.choice(PRENOMS_MASCULINS)
            if sexe == "Masculin"
            else rng.choice(PRENOMS_FEMININS)
        )

        employee = {
            "code_emp": 1001 + i,
            "nom": rng.choice(NOMS_MAROCAINS),
            "prenom": prenom,
            "service": service_assignments[i],
            "id_ville": rng.choice(city_ids)
        }

        employees.append(employee)

        employee_profiles.append({
            "code_emp": 1001 + i,
            "profil_absence": profiles[i],
            "sexe": sexe,
        })

    employees_df = pd.DataFrame(employees)
    profiles_df = pd.DataFrame(employee_profiles)

    employees_df.to_csv(
        DATA_DIR / "employees.csv",
        index=False,
        encoding="utf-8-sig"
    )

    profiles_df.to_csv(
        DATA_DIR / "profils_employes.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print(f"{n} employés marocains générés.")

    print("\nRépartition des services:")
    print(employees_df["service"].value_counts())

    print("\nRépartition des profils:")
    print(profiles_df["profil_absence"].value_counts())

    print("\nAperçu:")
    print(employees_df.head())

    return employees_df, profiles_df


if __name__ == "__main__":
    generate_employees()
