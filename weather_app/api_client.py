"""
Client per l'API meteo (Open-Meteo).

Responsabilità:
- Risolvere il nome città in coordinate (lat, lon).
- Chiamare l'API meteo.
- Gestire errori di rete e di formato risposta.
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any, List

import requests

from .config import HTTP_TIMEOUT, WEATHER_API_BASE_URL, GEOCODING_API_URL


class WeatherApiError(Exception):
    """Errore generico per problemi con l'API meteo."""


@dataclass
class CityWeather:
    city: str
    temperature_c: float
    windspeed_kmh: float
    description: str


def _geocode_city(city: str) -> Optional[Dict[str, float]]:
    """
    Risolve il nome di una città in coordinate (lat, lon) usando l'API di geocoding.

    Ritorna:
        dict con 'latitude' e 'longitude', oppure None se non trovata.
    """
    try:
        resp = requests.get(
            GEOCODING_API_URL,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=HTTP_TIMEOUT,
        )
    except requests.RequestException as exc:
        raise WeatherApiError(f"Errore di rete durante il geocoding: {exc}") from exc

    if resp.status_code != 200:
        raise WeatherApiError(
            f"Errore geocoding (status {resp.status_code}): {resp.text[:200]}"
        )

    data = resp.json()
    results: List[Dict[str, Any]] = data.get("results") or []
    if not results:
        return None

    first = results[0]
    return {
        "latitude": first["latitude"],
        "longitude": first["longitude"],
    }


def get_weather_for_city(city: str) -> CityWeather:
    """
    Ottiene il meteo corrente per una città.

    Passi:
    - Geocoding del nome città.
    - Chiamata all'API meteo.
    - Parsing dei dati principali (temperatura, vento, descrizione semplice).
    """
    coords = _geocode_city(city)
    if coords is None:
        raise WeatherApiError(f"Città '{city}' non trovata.")

    params = {
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "current_weather": True,
    }

    try:
        resp = requests.get(
            WEATHER_API_BASE_URL,
            params=params,
            timeout=HTTP_TIMEOUT,
        )
    except requests.RequestException as exc:
        raise WeatherApiError(f"Errore di rete durante la richiesta meteo: {exc}") from exc

    if resp.status_code != 200:
        raise WeatherApiError(
            f"Errore API meteo (status {resp.status_code}): {resp.text[:200]}"
        )

    data = resp.json()
    current = data.get("current_weather")
    if not current:
        raise WeatherApiError("Risposta API priva di 'current_weather'.")

    temperature = float(current["temperature"])
    windspeed = float(current["windspeed"])
    # Open-Meteo non fornisce una descrizione testuale, quindi ne creiamo una semplice
    description = f"Temp: {temperature}°C, vento: {windspeed} km/h"

    return CityWeather(
        city=city,
        temperature_c=temperature,
        windspeed_kmh=windspeed,
        description=description,
    )

