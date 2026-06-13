import random

def generate_air_data():

    aqi = random.randint(20, 350)
    temperature = random.randint(20, 40)
    humidity = random.randint(30, 90)

    if aqi <= 50:
        status = "Good"
    elif aqi <= 100:
        status = "Moderate"
    elif aqi <= 200:
        status = "Poor"
    else:
        status = "Hazardous"

    return aqi, temperature, humidity, status