import requests

def get_weather(city):
    api_key = "cb52fb4c4272560c3b7544dab8210f0f"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            print(f"Error: {data.get('message', 'City not found.')}")
            return

        temp = data['main']['temp']
        humidity = data['main']['humidity']
        condition = data['weather'][0]['description'].title()

        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition}")

    except requests.exceptions.RequestException as e:
        print("Error: Could not connect to the weather service.")
        print(e)

def main():
    print("Welcome to the Weather App!")
    city = input("Enter city name: ")
    get_weather(city)

if __name__ == "__main__":
    main()


