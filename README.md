# Laufwetter für Konsole

**Morgenlauf-Wetter für Berlin-Friedrichshain**

kleines Python-Konsolen-Tool, das prüft, ob die Temperaturen der nächsten 5 Tage morgens über 5 °C liegen und kein Regen vorhergesagt ist.  

## Features
- Zeigt 5-Tages-Vorhersage (5–8 Uhr morgens)  
- Ausgabe mit **deutschem Datum** und **Wochentag**  
- Bewertung: „Perfekte Werte für einen Morgenlauf“ oder „Heute besser Fitnessstudio/Schwimmbad“  
- Standard-PLZ: **10243 Berlin-Friedrichshain**  
- Keine API-Keys notwendig (nutzt Open-Meteo)

## Installation
1. Klonen oder herunterladen:  
   ```bash
   git clone https://github.com/sozialwelten/Laufwetter-fuer-Konsole
   ```
2. In dein Projektverzeichnis wechseln und virtuelle Umgebung aktivieren:
   ```bash
   cd Laufwetter
   source .venv/bin/activate
   ```
3. Abhängigkeiten installieren:
   ```bash
   pip install requests pytz
   ```
## Nutzung
   ```bash
   # Standardmäßig Berlin-Friedrichshain
   python laufwetter.py
   ```
## Anpassung auf andere PLZ
Die Funktion get_coords_for_zip(zip_code) im Skript enthält die Zuordnung PLZ → Koordinaten. Neue PLZ hinzufügen:
   ```   
   def get_coords_for_zip(zip_code):
    if zip_code == "10243":
        return 52.52, 13.41
    elif zip_code == "XXXXX":
        return LAT, LON  # mit den gewünschten Koordinaten ersetzen
    raise ValueError("Unbekannte PLZ")
   ```
Alternativ kann man eine Geocoding-API nutzen, um PLZ automatisch in Koordinaten zu konvertieren.

## Lizenz

Dieses Projekt ist unter der GPL-3.0 lizenziert.

## Autor 

Michael Karbacher