
from generators.city_generator import generate_cities
from generators.category_generator import generate_categories
from generators.employee_generator import generate_employees
from generators.request_generator import generate_requests
from generators.detail_generator import generate_details


def main():

    print("====================================")
    print("     GENERATEUR DE DONNEES RH")
    print("====================================\n")

    generate_cities()

    generate_categories()

    generate_employees()

    generate_requests()

    generate_details()

    print("\n====================================")
    print("   GENERATION TERMINEE AVEC SUCCES")
    print("====================================")


if __name__ == "__main__":
    main()
