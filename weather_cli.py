import urllib.request
import urllib.parse
import json



class WeatherClieant:

    def Cordinator(self, cityname: str):
        new_city = urllib.parse.quote(cityname)

        url = f"https://geocoding-api.open-meteo.com/v1/search?name={new_city}&count=1"

        with urllib.request.urlopen(url) as res:
            filtered = json.loads(res.read().decode("utf-8"))
        if "results" in filtered and len(filtered["results"]) > 0:
            result = filtered["results"][0]
            return result["latitude"], result["longitude"], result["name"]
        return None

    def weather(self, latitude: float, longtitude   : float):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longtitude}&current_weather=true"

        with urllib.request.urlopen(url) as res:
            return json.loads(res.read().decode("utf-8"))


def main():

    runner = WeatherClieant()

    city = input("Which city's Weather did you want to check?")

    cords = runner.Cordinator(city)

    if not cords:
        print("City not found")
        return
    
    lat, lon, name = cords
    weather_info = runner.weather(lat, lon)

    temp = weather_info["current_weather"]["temperature"]
    wind = weather_info["current_weather"]["windspeed"]

    print(f"\n🌤️ Current Weather in {name}:")
    print(f"🌡️ Temperature: {temp}°C")
    print(f"💨 Wind Speed:  {wind} km/h")
if __name__ == "__main__":
    main()