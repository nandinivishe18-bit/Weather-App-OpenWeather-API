# Weather App with Live OpenWeather API

## Overview
A Python-based weather application that retrieves real-time weather information and a five-day forecast for a user-entered city using the OpenWeather API.

The application displays temperature, feels-like temperature, humidity, weather conditions and wind speed. It also handles invalid cities, API errors and network problems.

## Features
- Fetches live weather information using a REST API.
- Displays temperature in Celsius.
- Shows humidity, weather description and wind speed.
- Retrieves a five-day weather forecast.
- Handles invalid city names and API errors.
- Uses environment variables to protect the API key.
- Caches recent results for five minutes.
- Provides an interactive command-line interface.

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON
- Python-dotenv
- Git and GitHub

## Installation

1. Install Python.
2. Clone or download this repository.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project directory:

```text
OPENWEATHER_KEY=your_actual_api_key_here
```

5. Replace the placeholder with your own OpenWeather API key.

## How to Run

```bash
python weather_app.py
```

Enter a city name to view its current weather and five-day forecast. Press Enter without entering a city name to exit.

## API Endpoints
- Current Weather: `https://api.openweathermap.org/data/2.5/weather`
- Five-Day Forecast: `https://api.openweathermap.org/data/2.5/forecast`

## API Key Security
The API key is stored in a local `.env` file and loaded using Python-dotenv. The `.env` file is excluded from Git tracking through `.gitignore`. The API key is never written directly into the Python source code or uploaded to GitHub.

## Error Handling
The application handles:
- Invalid or unknown cities.
- Invalid or inactive API keys.
- Network connection problems.
- Request timeouts.
- HTTP and API errors.
- Missing response fields.

## Responsible API Usage
The application uses request timeouts and a five-minute cache to reduce unnecessary API calls. It uses metric units to display temperatures in Celsius.

## Learning Outcomes
This project provides practical experience with REST API integration, HTTP requests, JSON parsing, environment variables, API-key security, exception handling, caching and Python application development.

## Screenshots
Screenshots of the working application and its weather output are included in the `screenshots` folder.
