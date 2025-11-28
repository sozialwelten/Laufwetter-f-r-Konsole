#!/usr/bin/env python3
import requests
import argparse
from datetime import datetime, timedelta
import pytz
import locale

# Setze deutsche Lokalisierung für Wochentage
locale.setlocale(locale.LC_TIME, "de_DE.UTF-8")


def get_coords_for_zip(zip_code):
    # Einfachheitshalber: 10243 → Berlin-Friedrichshain
    # Für andere PLZ müsste man eine Geocoding-API nutzen
    if zip_code == "10243":
        return 52.52, 13.41
    raise ValueError("Unbekannte PLZ: Bitte 10243 verwenden")


def get_weather(lat, lon):
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation&timezone=Europe/Berlin"
    )
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.json()


def check_morning_run(weather_data):
    now = datetime.now(pytz.timezone('Europe/Berlin'))
    today = now.date()

    for day_offset in range(0, 5):
        date = today + timedelta(days=day_offset)
        str_date = date.strftime("%d.%m.%Y")  # deutsches Datumsformat
        weekday = date.strftime("%A")  # Wochentag auf Deutsch

        print(f"\n{weekday}, {str_date}")

        ok = True
        for hour in (5, 6, 7, 8):
            key = f"{date.isoformat()}T{hour:02d}:00"
            times = weather_data['hourly']['time']
            temps = weather_data['hourly']['temperature_2m']
            precs = weather_data['hourly']['precipitation']

            try:
                idx = times.index(key)
            except ValueError:
                print(f"  {hour}:00 – Keine Daten")
                ok = False
                continue

            temp = temps[idx]
            rain = precs[idx]
            print(f"  {hour}:00 – {temp}°C, Regen: {rain} mm")

            if temp <= 5 or rain > 0:
                ok = False

        if ok:
            print("Perfekte Werte für einen Morgenlauf in Berlin-Friedrichshain!")
        else:
            print("Heute besser Fitnessstudio oder Schwimmbad.")


def main():
    parser = argparse.ArgumentParser(description="Morgenlauf-Wetter für Berlin-Friedrichshain prüfen")
    parser.add_argument("--PLZ", type=str, default="10243", help="Postleitzahl (Standard: 10243)")
    args = parser.parse_args()

    lat, lon = get_coords_for_zip(args.PLZ)
    data = get_weather(lat, lon)
    check_morning_run(data)


if __name__ == "__main__":
    main()