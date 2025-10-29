import requests

api_key = "60837acc9c505de6c0d6a3e1c2439c73"
ciudad = "Huaraz"
url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric&lang=es"
respuesta = requests.get(url)

if respuesta.status_code == 200:
    datos = respuesta.json()
    print(f"Ciudad: {datos['name']}")
    print(f"Temperatura: {datos['main']['temp']}°C")
    print(f"Clima: {datos['weather'][0]['description']}")
else:
    print("❌ Error al obtener los datos:", respuesta.status_code)