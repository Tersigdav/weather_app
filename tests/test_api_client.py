from unittest.mock import patch, Mock

from weather_app.api_client import get_weather_for_city, WeatherApiError


@patch("weather_app.api_client.requests.get")
def test_get_weather_for_city_success(mock_get):
    # Mock geocoding response
    geocode_resp = Mock()
    geocode_resp.status_code = 200
    geocode_resp.json.return_value = {
        "results": [{"latitude": 10.0, "longitude": 20.0}]
    }

    # Mock weather response
    weather_resp = Mock()
    weather_resp.status_code = 200
    weather_resp.json.return_value = {
        "current_weather": {
            "temperature": 25.0,
            "windspeed": 5.0,
        }
    }

    # L'ordine delle chiamate: prima geocoding, dopo meteo
    mock_get.side_effect = [geocode_resp, weather_resp]

    weather = get_weather_for_city("Perugia")
    assert weather.city == "Perugia"
    assert weather.temperature_c == 25.0
    assert weather.windspeed_kmh == 5.0


@patch("weather_app.api_client.requests.get")
def test_get_weather_for_city_not_found(mock_get):
    geocode_resp = Mock()
    geocode_resp.status_code = 200
    geocode_resp.json.return_value = {"results": []}
    mock_get.return_value = geocode_resp

    try:
        get_weather_for_city("CittàCheNonEsiste123")
    except WeatherApiError as exc:
        assert "non trovata" in str(exc)
    else:
        assert False, "WeatherApiError non sollevato"

