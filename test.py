from simulator import generate_air_data

aqi, temp, humidity, status = generate_air_data()

print("AQI:", aqi)
print("Temperature:", temp)
print("Humidity:", humidity)
print("Status:", status)