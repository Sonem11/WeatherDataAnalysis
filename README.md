# Weather Data Analysis

## Project Overview
This project demonstrates data analysis and visualization using Python.  
We analyze weather data (temperature, rainfall, wind speed) across multiple Serbian cities, calculate average values, and visualize the distribution and trends.

## Technologies Used
- Python 3.14
- Pandas (data analysis)
- Matplotlib (visualization)

## Dataset
File: `weather.csv`

City,Temperature,Rainfall,WindSpeed
Belgrade,18,45,12
Novi Sad,17,50,10
Niš,20,40,14
Kragujevac,19,42,11
Subotica,16,55,9


## Scripts
- `analysis.py` → Calculates average temperature, rainfall, and wind speed.  
- `chart.py` → Creates bar charts for each weather parameter.  
- `trend.py` → Creates line charts showing weather trends across cities.  

## How to Run
1. Install dependencies:
pip install pandas matplotlib
2. Run analysis:
python analysis.py
3. Run charts:
python chart.py
python trend.py

## Results
- Average weather values are calculated and displayed in the console.  
- Bar charts show weather parameters per city.  
- Line charts show weather trends across cities.  

### Charts
![Temperature Chart](temperature.png)  
![Rainfall Chart](rainfall.png)  
![Wind Speed Chart](wind.png)  

### Trends
![Temperature Trend](temperature_trend.png)  
![Rainfall Trend](rainfall_trend.png)  
![Wind Speed Trend](wind_trend.png)

