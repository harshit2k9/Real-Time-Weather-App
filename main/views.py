import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

from django.shortcuts import render


def index(request):
    context = {}
    if request.method == "POST":
        city = request.POST.get("city", "").strip()
        api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()

        if not city:
            context["error"] = "Enter a city name."
        elif not api_key:
            context["error"] = "Weather service is not configured. Set OPENWEATHER_API_KEY."
        else:
            params = urlencode({"q": city, "appid": api_key, "units": "metric"})
            url = f"https://api.openweathermap.org/data/2.5/weather?{params}"
            try:
                with urlopen(url, timeout=8) as response:
                    weather = json.loads(response.read().decode("utf-8"))

                context.update({
                    "country_code": weather["sys"]["country"],
                    "coordinate": f'{weather["coord"]["lon"]} {weather["coord"]["lat"]}',
                    "temp": weather["main"]["temp"],
                    "pressure": weather["main"]["pressure"],
                    "humidity": weather["main"]["humidity"],
                    "feels_like": weather["main"]["feels_like"],
                    "min_temp": weather["main"]["temp_min"],
                    "max_temp": weather["main"]["temp_max"],
                    "city_name": weather["name"],
                })
            except HTTPError as exc:
                if exc.code == 404:
                    context["error"] = "City not found. Check the spelling and try again."
                elif exc.code == 401:
                    context["error"] = "Weather service rejected the API key. Check OPENWEATHER_API_KEY."
                else:
                    context["error"] = "Weather service is temporarily unavailable."
            except (URLError, TimeoutError):
                context["error"] = "Could not reach the weather service. Please try again."
            except (KeyError, ValueError, json.JSONDecodeError):
                context["error"] = "The weather service returned an unexpected response."

    return render(request, "main/index.html", context)
