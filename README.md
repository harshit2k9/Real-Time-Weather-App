# Real-Time Weather App

A Django application that accepts a city name, requests current weather from the OpenWeather API, and displays temperature, feels-like temperature, pressure, humidity, coordinates, and country information.

## Run locally

This repository currently contains an older Django 3.2-era project configuration. Use a compatible Python environment while modernizing the dependency set.

1. Clone the repository and create/activate a virtual environment.
2. Install Django: `python -m pip install "Django>=3.2,<4.0"`.
3. Set the required environment variables:
   - `SECRET_KEY`: a fresh, unpredictable Django secret.
   - `OPENWEATHER_API_KEY`: your OpenWeather API key.
   - `DJANGO_DEBUG=true` for local development only.
   - `DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1` for local development; set your actual hostnames in deployment.
4. Run `python manage.py migrate` and `python manage.py runserver`.

Do not commit real API keys or Django secret keys. Any API key previously committed to a public repository should be rotated with its provider.

## Configuration

Settings are read from environment variables. Debug mode is off by default, allowed hosts default to local development hosts, and clickjacking protection uses `DENY`. Configure `DJANGO_ALLOWED_HOSTS` explicitly before deployment.

## Project structure

- `django_project/` — Django project settings and URL configuration.
- `main/views.py` — city lookup and OpenWeather API request.
- `main/templates/main/index.html` — weather search form and result display.
- `manage.py` — Django management entry point.

## Important cleanup still required

The repository history currently includes a local SQLite database, a virtual environment, Python bytecode/cache directories, and machine-specific dependency artifacts. Adding `.gitignore` does not remove already tracked files. Remove those generated artifacts from version control in a dedicated cleanup, regenerate a portable dependency lock, and review the SQLite file for personal or operational data before publishing.

The project also needs automated tests for successful lookups, unknown cities, missing API configuration, provider errors, and timeouts. This change does not claim those tests have been run.
