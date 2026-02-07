# Weather Forecast App Pro (Version 4.0)

A professional-grade Python GUI application that fetches real-time weather data for any city using the OpenWeatherMap API. Features a modern interface, live icons, and history tracking.

## Features

- **Modern GUI**: Built with Tkinter and ttk for a clean, responsive interface.
- **Real-Time Data**: Fetches temperature, humidity, wind speed, and descriptions instantly.
- **Weather Icons**: Visual representation of current weather conditions.
- **History Tracking**: Automatically saves search history to a CSV file and displays recent searches in the app.
- **Robust Error Handling**: Gracefully handles invalid city names and network issues.

## Technologies Used

- **Python 3.x**
- **Tkinter** (Standard GUI framework)
- **Requests** (API calls)
- **Pandas** (Data management)
- **Pillow (PIL)** (Image processing for icons)
- **OpenWeatherMap API**

## Setup & Usage

1. **Install Dependencies:**
   ```bash
   pip install requests pandas pillow
   ```

2. **Environment Variable:**
   Set your OpenWeatherMap API key in the environment variable `current_weather_data`.
   
   *Windows (PowerShell):*
   ```powershell
   $env:current_weather_data="your_api_key_here"
   ```

3. **Run the App:**
   ```bash
   python main.py
   ```

## Directory Structure

- `main.py`: Entry point for the application.
- `gui.py`: Handles the User Interface logic.
- `weather_service.py`: Encapsulates API and data logic.
- `weather_forcast.csv`: Stores search history.

## Author
- Alina Bukhari
