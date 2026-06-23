# weather app 
import requests

import datetime

def get_weather(city):
    # Replace 'YOUR_API_KEY' with your actual OpenWeatherMap API key
    API_KEY = ""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return {}

while True:
    print("\n--- Weather App ---")
    print("1. Search Weather")
    print("2. View History")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        city = input("Enter city name: ")
        weather_data = get_weather(city)

        if weather_data.get("cod") != 200:
            print("City not found! Please check the name.")
            
        else:
            temp = weather_data["main"]["temp"]
            feels_like = weather_data["main"]["feels_like"]
            weather = weather_data["weather"][0]["description"].title()
            humidity = weather_data["main"]["humidity"]
            wind_speed = weather_data["wind"]["speed"]
            
            pressure = weather_data["main"]["pressure"]
            visibility = weather_data["visibility"] / 1000
            
             # Convert Unix timestamps into readable time
            sunrise = datetime.datetime.fromtimestamp(
                weather_data["sys"]["sunrise"]
            ).strftime("%I:%M %p")

            sunset = datetime.datetime.fromtimestamp(
                weather_data["sys"]["sunset"]
            ).strftime("%I:%M %p")

            current_time = datetime.datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )
            
            print("\n" + "=" * 40)
            print(f"Weather Report for {city.title()}")
            print("=" * 40)
            

            
            

            print(f"\nWeather in {city.title()}:")
            print(f"Temperature: {temp}°C (Feels like: {feels_like}°C)")
            print(f"Condition: {weather}")
            print(f"Humidity: {humidity}%")
            print(f"Wind Speed: {wind_speed} m/s")
            
            print(f"pressure: {pressure} hPa")
            print(f"visibility: {visibility} km")
            print(f"sunrise: {sunrise}")
            print(f"sunset: {sunset}")
            print(f"Retrieved At: {current_time}")
            
            print("=" * 40)

            
            current_time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            print(f"Retrieved At: {current_time}")

            # Save to history
            with open("history.txt", "a") as file:
                file.write(
                    f"{datetime.datetime.now()} - {city.title()} - {temp}°C, {weather}, Humidity: {humidity}%, Wind: {wind_speed} m/s, {pressure} hPa, {visibility} km, {sunrise} AM, {sunset} PM,\n"
                )

    elif choice == "2":
        try:
            with open("history.txt", "r") as file:
                history = file.read()
                
                if history.strip() == "":
                    print("No history found.")
                    
                else:
                    print("\nWeather Search History:")
                    print(history)
                    
        except FileNotFoundError:
            print("No history file found yet.")

    elif choice == "3":
        print("Exiting Weather App. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")

# NOTE: THE CODE IS WORKING AS EXPECTED. 