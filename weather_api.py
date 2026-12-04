import requests

from database import save_weather

def get_weather():

    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        "?latitude=52.2799"
        "&longitude=8.0472"
        "&start_date=2026-09-01"
        "&end_date=2026-12-04"
        "&daily=temperature_2m_max,temperature_2m_min"
        "&timezone=Europe/Berlin"
    )

    response = requests.get(url)
    daten = response.json()
    print(daten)        # Zum testen

    tage = daten["daily"]["time"]
    max_temperatur = daten["daily"]["temperature_2m_max"]
    min_temperatur = daten["daily"]["temperature_2m_min"]

    for i in range(len(tage)):

        save_weather(
            tage[i],
            max_temperatur[i],
            min_temperatur[i]
        )



    print(f"{len(tage)} Datensätze gespeichert.")


    # temperatur = daten["current"]["temperature_2m"]

    print(f"Aktuelles Datum: {tage}")
    print(f"Maximale Temperatur in Osnabrück: {max_temperatur}°C")
    print(f"Minimale Temperatur in Osnabrück: {min_temperatur}°C")

    # Testweise zu prüfen

    print(daten["daily"]["time"])