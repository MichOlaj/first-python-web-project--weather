from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()


def get_current_weather(city="Nepean"):    

    request_url = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_KEY")}&q={city}&units=metric'

    weather_data = requests.get(request_url).json()

    return weather_data


if __name__ == "__main__":
    print('\n*** Get Current Weather Conditions ***\n')

    city = input("\nPlease enter a city name:\n")

    # Check for empty strings or string with only spaces
    if not bool(city.strip()):
        city = "Nepean"

    weather_data = get_current_weather(city)

    print("\n")
    pprint(weather_data)
#     print(f'\nfeels like {weather_data["main"]["feels_like"]} and {weather_data["weather"][0]["description"].capitalize()}')


# if __name__ == "__main__":
#     get_current_weather()