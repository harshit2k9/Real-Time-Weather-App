# Real-Time Weather App

A Django web application that accepts a city name, retrieves current conditions from the OpenWeather API and presents weather information in a browser.

## Features

The application is designed to display:
- Temperature and feels-like temperature
- Atmospheric pressure and humidity
- Geographic coordinates
- Country information

## Requirements

- Python
- Django (the existing project uses an older Django 3.2-era configuration)
- An OpenWeather API key

> **Compatibility note:** The dependency configuration needs modernization and verification before choosing a supported Python/Django version for deployment. Do not assume this legacy setup is production-ready.

## Local setup

1. Clone the repository and create a virtual environment.
2. Install a Django version compatible with the current project configuration.
3. Configure the environment variables below.
4. Apply migrations and start the development server.

```bash
python -m venv .venv
# Activate the environment, then install the project's verified dependencies.
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Configuration

Configure these values in the environment:

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django secret key; use a fresh, private value |
| `OPENWEATHER_API_KEY` | OpenWeather API credential |
| `DJANGO_DEBUG` | Enable debug mode only for local development |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hostnames |

Never commit real credentials. Rotate any key that has previously appeared in a public commit.

## Project structure

- `django_project/` — project settings and URL configuration.
- `main/views.py` — city lookup and weather API request.
- `main/templates/main/index.html` — search form and weather result view.
- `manage.py` — Django management entry point.

## Issues to resolve before professional release

- Remove tracked virtual-environment, local database, bytecode and machine-specific dependency artifacts from version control after reviewing their contents.
- Regenerate a portable, verified dependency specification.
- Add tests for successful lookups, unknown cities, missing credentials, provider errors and timeouts.
- Verify production settings, allowed hosts, secret management and deployment behavior.

Adding a `.gitignore` prevents future untracked artifacts from being added by default; it does not remove files already tracked in Git history.

## License

No license is currently declared.