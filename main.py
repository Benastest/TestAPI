from database import create_database
from weather_api import get_weather

def main():

    create_database()

    get_weather()


if __name__ == "__main__":
    main()
    print("Datenbank und Wetterdaten wurden erfolgreich erstellt und abgerufen.")