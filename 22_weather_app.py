import requests

city = input('Enter the name of city ')

# https://api.open-meteo.com/v1/forecast?latitude=28.6&longitude=77.2&current=temperature_2m
geo = requests.get(
"https://geocoding-api.open-meteo.com/v1/search",
    params={"name": city, "count": 1}
).json()

# print(geo)

try:
    results = geo['results'][0]
    # print(results)
except Exception as e:
    print('City not found !!')
else:
    latitude = results['latitude']
    longitude = results['longitude']
    print(f'Geo Coordinates of {city} : {latitude}, {longitude}')

    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m"
        }
    ).json()

    # print(weather)
    # for degree symbol - Alt + 0176
    temperature = weather['current']['temperature_2m']
    print(f'Weather in {city} temperature : {temperature} °C')


