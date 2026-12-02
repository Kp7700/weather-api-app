Weather Application

Description

The Weather Application is a desktop-based Python application that fetches current weather information for a city using the OpenWeatherMap API. The application provides a simple graphical interface built with Tkinter.

Technologies Used

Python
Tkinter
Requests library
OpenWeatherMap API
JSON

Features

Enter a city name to search for weather information.
Display current temperature in Celsius.
Display weather condition.
Display humidity.
Display wind speed.
Handle empty city input.
Handle invalid city names.
Handle connection and API errors.

How It Works

The user enters a city name and clicks the "Search Weather" button. The application sends a request to the OpenWeatherMap API using the city name and API key. The received JSON data is processed and the required weather information is displayed in the application.

How to Run

1. Make sure Python is installed.
2. Install the required library using:

pip install requests

3. Add a valid OpenWeatherMap API key to the Python program.
4. Run weather_app.py.

Project Purpose

This project was developed to understand Python GUI development, API integration, HTTP requests, JSON data handling, user input validation, and error handling.
