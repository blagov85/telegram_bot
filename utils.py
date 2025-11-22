"""Додаткові функції"""

def weather_icon(icon_weather):
    """отримати іконки погоди за кодом"""
    match icon_weather:
        case "01d" | "01n":
            return "☀️"
        case "02d" | "02n":
            return "⛅"
        case "03d" | "03n" | "04d" | "04n":
            return "☁️"
        case "09d" | "09n":
            return "🌧️"
        case "10d" | "10n":
            return "🌦️"
        case "11d" | "11n":
            return "⛈️"
        case "13d" | "13n":
            return "❄️"
        case "50d" | "50n":
            return "🌫️"
    return None

def wind_duration(degree):
    """отримати напрям вітру за градусами"""
    duration = ""
    if 0 <= degree <= 23 or 338 <= degree <= 360:
        duration = "Пн"
    elif 24 <= degree <= 67:
        duration = "ПнС"
    elif 68 <= degree <= 113:
        duration = "С"
    elif 114 <= degree <= 157:
        duration = "ПдС"
    elif 158 <= degree <= 203:
        duration = "Пд"
    elif 204 <= degree <= 247:
        duration = "ПдЗ"
    elif 248 <= degree <= 293:
        duration = "З"
    elif 294 <= degree <= 337:
        duration = "ПнЗ"
    return duration
