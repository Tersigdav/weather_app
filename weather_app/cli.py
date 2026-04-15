"""
Interfaccia a riga di comando per l'app meteo.

Funzionalità:
- Richiedere il meteo per una o più città.
- Usare una cache in memoria per evitare richieste duplicate ravvicinate.
- Mostrare messaggi chiari in caso di errore.
"""

import argparse
from typing import List

from .api_client import get_weather_for_city, WeatherApiError
from .cache import InMemoryCache


cache = InMemoryCache(ttl_seconds=300)


def fetch_weather_with_cache(city: str):
    """
    Recupera il meteo per una città usando la cache.

    Chiave di cache: nome città in minuscolo.
    """
    key = city.strip().lower()
    cached = cache.get(key)
    if cached is not None:
        return cached

    weather = get_weather_for_city(city)
    cache.set(key, weather)
    return weather


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Semplice app CLI per consultare il meteo di una o più città."
    )
    parser.add_argument(
        "cities",
        nargs="+",
        help="Nome della città (o più città separate da spazio).",
    )
    args = parser.parse_args(argv)

    for city in args.cities:
        try:
            weather = fetch_weather_with_cache(city)
            print(f"=== {weather.city} ===")
            print(f"Temperatura: {weather.temperature_c} °C")
            print(f"Vento: {weather.windspeed_kmh} km/h")
            print(f"Descrizione: {weather.description}")
            print()
        except WeatherApiError as exc:
            # Gestione errori: messaggio chiaro per l'utente
            print(f"[ERRORE] Impossibile ottenere il meteo per '{city}': {exc}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

