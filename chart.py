import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("weather.csv")

# Temperature chart
plt.bar(df["City"], df["Temperature"], color="skyblue")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.title("Average Temperature per City")
plt.savefig("temperature.png")
plt.show()

# Rainfall chart
plt.bar(df["City"], df["Rainfall"], color="green")
plt.xlabel("City")
plt.ylabel("Rainfall (mm)")
plt.title("Average Rainfall per City")
plt.savefig("rainfall.png")
plt.show()

# Wind speed chart
plt.bar(df["City"], df["WindSpeed"], color="orange")
plt.xlabel("City")
plt.ylabel("Wind Speed (km/h)")
plt.title("Average Wind Speed per City")
plt.savefig("wind.png")
plt.show()
