import argparse
from datetime import date
from pathlib import Path
import requests
from ics import Calendar, Event

API_URL = "https://feiertage-api.de/api/"

BUNDESLAENDER = [
    "BW", "BY", "BE", "BB", "HB", "HH", "HE",
    "MV", "NI", "NW", "RP", "SL", "SN", "ST",
    "SH", "TH", "NATIONAL"
]

def abfrage_feiertage(jahr: str, bundesland: str) -> dict:
    """Extrahiert Feiertage für ein bestimmtes Jahr/Bundesland."""

    api_antwort = requests.get(
        API_URL,
        params= {
            "jahr": jahr,
            "nur_land": bundesland # S. Abkürzungen in BUNDESLAENDER
        },
        timeout=10
        )

    api_antwort.raise_for_status()
    return api_antwort.json()

def neuer_kalender() -> Calendar:
    return Calendar()

def neues_ereignis(feiertag: str, datum: date) -> Event:
    """Erstellt einen Eintrag für einen ganzen Tag."""
    
    ereignis = Event()
    ereignis.name = feiertag
    ereignis.begin = datum
    ereignis.end = datum
    ereignis.make_all_day()

    return ereignis

def erstelle_kalender(jahr: int, bundeslaender: list[str]) -> Calendar:
    """Sammelt Feiertage (für beliebig viele Bundesländer) und erstellt einen .ics-Kalender."""

    kalender = neuer_kalender()
    gespeicherte_daten = set()

    for bundesland in bundeslaender:
        feiertage = abfrage_feiertage(jahr, bundesland)

        for feiertag, datum_dict in feiertage.items():
            datum_str = datum_dict["datum"]

            # Vermeidet Verdopplungen
            key = (feiertag, datum_str)

            if key in gespeicherte_daten:
                continue

            gespeicherte_daten.add(key)

            datum = date.fromisoformat(datum_str)
            ereignis = neues_ereignis(feiertag, datum)

            kalender.events.add(ereignis)
            
    return kalender

def speichere_kalender(kalender: Calendar, datei: Path) -> None:
    """Speichert Kalender als .ics."""

    # encoding und newline verhindern Formatierungsfehler beim Import
    with open(datei, "w", encoding="utf-8", newline="") as d:
        d.writelines(kalender.serialize())

def parse_args():
    """Koniguration für CLI."""

    parser = argparse.ArgumentParser(description="Generiere einen .ics-Kalender mit deutschen Feiertagen.")

    parser.add_argument(
        "-b", "--bundesland",
        nargs="+",
        choices=BUNDESLAENDER,
        default=["NW", "BW"],
        help="Eins oder mehrere Bundesländer (z. B. BW, NW)."
    )

    parser.add_argument(
        "-y", "--year",
        type=int,
        default=date.today().year,
        help="Das Jahr der relevanten Feiertage."
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Outputpfad."
    )

    return parser.parse_args()

def main():
    args = parse_args()

    output = args.output or Path(f"Feiertage_{args.year}.ics")

    try:
        kalender = erstelle_kalender(args.year, args.bundesland)
        speichere_kalender(kalender, output)

    except (requests.RequestException, ValueError, KeyError) as error:
        print(f"Error: {error}")

    print(f"Kalender erfolgreich erstellt: {output}")

if __name__ == "__main__":
    raise SystemExit(main())