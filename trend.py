import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("weather.csv")

# Temperature trend
plt.plot(df["City"], df["Temperature"], marker="o", color="skyblue")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Trend Across Cities")
plt.grid(True)
plt.savefig("temperature_trend.png")
plt.show()

# Rainfall trend
plt.plot(df["City"], df["Rainfall"], marker="o", color="green")
plt.xlabel("City")
plt.ylabel("Rainfall (mm)")
plt.title("Rainfall Trend Across Cities")
plt.grid(True)
plt.savefig("rainfall_trend.png")
plt.show()

# Wind speed trend
plt.plot(df["City"], df["WindSpeed"], marker="o", color="orange")
plt.xlabel("City")
plt.ylabel("Wind Speed (km/h)")
plt.title("Wind Speed Trend Across Cities")
plt.grid(True)
plt.savefig("wind_trend.png")
plt.show()
