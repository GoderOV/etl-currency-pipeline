import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=56.85&longitude=53.21&current_weather=true"



def extract(payload):
    current_weather = payload["current_weather"]
    return {
        "temper": current_weather["temperature"],
        "windspeed": current_weather["windspeed"],
    }


try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    payload = response.json()
    print(extract(payload))# здесь достань температуру и ветер и выведи их
except requests.RequestException as err:
    print("Ошибка сети:", err)