import requests
import json


def forecast():
    url = "https://api.weather.yandex.ru/v2/forecast?lat=55.75396&lon=37.620393&limit=7&hours=false&extra=false"

    headers = {
        'X-Yandex-API-Key': "f76449c3-3b1f-4038-a301-2957fceb14d6"
        }

    response = requests.request("GET", url, headers=headers)

    #print(json.dumps(response.json(), sort_keys=True, indent=4))
    a = json.loads(response.text)['forecasts']
    dict_to_decode = {
        'clear': 1,
        'partly-cloudy': 2,
        'cloudy': 3,
        'overcast': 4,
        'drizzle': 5,
        'light-rain': 5,
        'rain': 5,
        'moderate-rain': 5,
        'heavy-rain': 5,
        'continuous-heavy-rain': 5,
        'showers': 5,
        'wet-snow': 5,
        'light-snow': 5,
        'snow': 5,
        'snow-showers': 5,
        'hail': 5,
        'thunderstorm': 5,
        'thunderstorm-with-rain': 5,
        'thunderstorm-with-hail': 5
        }

    day_data = []
    for i in a:      # i - это словарь для каждой даты
        day_data.append(
            (i['date'],
             dict_to_decode[i['parts']['day']['condition']],
             i['parts']['day']['temp_avg'])
        )
    return day_data
