"""
Configurazioni di base dell'applicazione.

In un contesto reale, qui potresti:
- leggere variabili d'ambiente (per API key, se necessarie)
- gestire configurazioni per ambienti diversi (dev, prod, test)
"""

import os

# Timeout di rete (secondi) per le chiamate HTTP
HTTP_TIMEOUT = float(os.getenv("WEATHER_APP_HTTP_TIMEOUT", "5.0"))

# Base URL dell'API (Open-Meteo non richiede chiave)
WEATHER_API_BASE_URL = "https://api.open-meteo.com/v1/forecast"

# Endpoint per geocoding (per ottenere lat/lon da nome città)
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
