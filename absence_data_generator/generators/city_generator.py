
import pandas as pd


def generate_cities():

    cities = [
        {"id_ville": 1, "nom": "Casablanca", "region": "Casablanca-Settat", "pays": "Maroc"},
        {"id_ville": 2, "nom": "Rabat", "region": "Rabat-Salé-Kénitra", "pays": "Maroc"},
        {"id_ville": 3, "nom": "Agadir", "region": "Souss-Massa", "pays": "Maroc"},
        {"id_ville": 4, "nom": "Marrakech", "region": "Marrakech-Safi", "pays": "Maroc"},
        {"id_ville": 5, "nom": "Tanger", "region": "Tanger-Tétouan-Al Hoceïma", "pays": "Maroc"},
        {"id_ville": 6, "nom": "Fès", "region": "Fès-Meknès", "pays": "Maroc"},
        {"id_ville": 7, "nom": "Meknès", "region": "Fès-Meknès", "pays": "Maroc"},
        {"id_ville": 8, "nom": "Oujda", "region": "Oriental", "pays": "Maroc"},
        {"id_ville": 9, "nom": "Tétouan", "region": "Tanger-Tétouan-Al Hoceïma", "pays": "Maroc"},
        {"id_ville": 10, "nom": "Kénitra", "region": "Rabat-Salé-Kénitra", "pays": "Maroc"},
        {"id_ville": 11, "nom": "Béni Mellal", "region": "Béni Mellal-Khénifra", "pays": "Maroc"},
        {"id_ville": 12, "nom": "Laâyoune", "region": "Laâyoune-Sakia El Hamra", "pays": "Maroc"},
    ]

    df = pd.DataFrame(cities)

    df.to_csv(
        "data/villes.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Fichier villes.csv généré avec succès.")
    print(df.head())


if __name__ == "__main__":
    generate_cities()
