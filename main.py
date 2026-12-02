import json
import requests

url = "https:// api.open-meteo.com/v1/forecast"
params = {
    "latitude": 39.6542,
    "longitude": 66.9597,
    "current": "temperature_2m,wind_speed_10m",
    "wind_speed_unit": "ms"
}
response = requests.get(url,params=params)
if raspone.status_code == 200:
    data = respone.json()
    with open("weather.json","w",encoding = "utf-8") as file:
        json.dump(data,file, ensure_ascii=False,indent=4)

        temp = data["current"]["temperature_2m"]
        wind = data["current"]["wind_speed_10m"]

        temp_str = f"+{temp}" if temp > 0 else f"{temp}"

        print(f"Сейчас в Самарканде: {temp_str}°C, ветер {wind} м/с")
else:
    print(f"Ошибка запроса: статус {response.status_code}")
