
import pandas as pd


def generate_categories():

    categories = [
        {
            "id_categorie": 1,
            "nom_cat": "Congé maladie",
            "description": "Absence justifiée pour raison médicale."
        },
        {
            "id_categorie": 2,
            "nom_cat": "Congé annuel",
            "description": "Congé payé accordé annuellement au salarié."
        },
        {
            "id_categorie": 3,
            "nom_cat": "Congé maternité",
            "description": "Congé accordé à une employée à l'occasion d'une naissance."
        },
        {
            "id_categorie": 4,
            "nom_cat": "Formation",
            "description": "Absence liée à une formation professionnelle."
        },
        {
            "id_categorie": 5,
            "nom_cat": "Absence exceptionnelle",
            "description": "Absence autorisée pour un événement exceptionnel."
        },
        {
            "id_categorie": 6,
            "nom_cat": "Congé sans solde",
            "description": "Congé accordé sans rémunération."
        }
    ]

    df = pd.DataFrame(categories)

    df.to_csv(
        "data/categories.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Fichier categories.csv généré avec succès.")
    print(df)


if __name__ == "__main__":
    generate_categories()
