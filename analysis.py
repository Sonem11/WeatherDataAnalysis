import pandas as pd

df = pd.read_csv("weather.csv")

print(df)
print("Average temperature:", df["Temperature"].mean())
print("Average rainfall:", df["Rainfall"].mean())
print("Average wind speed:", df["WindSpeed"].mean())
