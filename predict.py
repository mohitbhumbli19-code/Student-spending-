import joblib
import matplotlib.pyplot as plt

model = joblib.load("model.pkl")

print("===== AQI Predictor =====")

pm25 = float(input("Enter PM2.5: "))
pm10 = float(input("Enter PM10: "))
no2 = float(input("Enter NO2: "))
so2 = float(input("Enter SO2: "))
co = float(input("Enter CO: "))
o3 = float(input("Enter O3: "))
temperature = float(input("Enter Temperature: "))
humidity = float(input("Enter Humidity: "))

prediction = model.predict([[pm25, pm10, no2, so2, co, o3, temperature, humidity]])

print("\nPredicted AQI:", round(prediction[0], 2))

aqi = prediction[0]

if aqi <= 50:
    print("Category: Good")
elif aqi <= 100:
    print("Category: Satisfactory")
elif aqi <= 200:
    print("Category: Moderate")
elif aqi <= 300:
    print("Category: Poor")
elif aqi <= 400:
    print("Category: Very Poor")
else:
    print("Category: Severe")
print("========================================")

while True:
    choice = input("Do you want to predict again? (y/n): ").strip().upper()
    if choice == "Y":
        break
    elif choice == "N":
        print("\nThanks for using the AQI Predictor")
        break
#    Graph
# Graph
parameters = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3", "Temp", "Humidity"]
values = [pm25, pm10, no2, so2, co, o3, temperature, humidity]

plt.figure(figsize=(8,5))
plt.bar(parameters, values)
plt.title("AQI Input Parameters")
plt.xlabel("Parameters")
plt.ylabel("Values")
plt.show()