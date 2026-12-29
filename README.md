# Weather Data Pipeline
My first project: fetch real weather data, analyze it with pandas, and save the results.

# GOAL
- Pull **real** weather data from a public API
- Turn the data into a **pandas** table
- Analyze the table
- **save** the results

## API: [click here](https://open-meteo.com/)
It is free and needs no API key\
I will use hourly *temperature_2m* and *past_days=30*

## Cities
| City | Latitude | Longitude |
| --- | --- | --- |
| New Brunswick | 40.49 | -74.45 |
| New York | 40.71 | -74.01 |
| San Francisco | 37.77 | -122.42 |

# Plan
## Step 1 - Fetch
- Write a function fetch_weather(city, lat, lon) that calls the API
- Call raise_for_status() inside a try/except to prevent crashing
  - catch requests.exceptions.RequestException, not a bare except
- look and understand the json of the response
## Step 2 - Build
- Build the dataframe of each city with columns: city, time, temp_c
- merge the cities into one DataFrame
- convert time to real datetimes
## Step 3 - Inspect and Engineer
*Look at the data and try finding results on your own*
1. What is the avg temperature by City?
2. Which city had the hottest and coldest hour? When?
3. How many hours was each city below 0 °C?
4. Using a NumPy array of one city's temperatures, find the mean, standard deviation and range
## Step 4 - Store
- save the combined table into a csv file [Call it weather.csv]
- save the answers to our questions into a json [Call it summary.json]

# How to run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python weather.py
```
Outputs `weather.csv` and `summary.json` in the project folder.

# Results
- Weather.csv will contain all the information that the pandas table held
- Summary.json will have the critical information analyzed

# My Results (last 30 days)
- **Warmest on average:** San Francisco (10.2 °C), then New York (7.7 °C) and New Brunswick (7.3 °C)
- **Hottest hour:** New York, 19.7 °C on Dec 5 at 3 pm
- **Coldest hour:** New Brunswick, −3.7 °C on Dec 20 at 7 am
- **Hours below freezing:** New Brunswick 51, New York 14, San Francisco 0
- **Steadiest:** San Francisco (std. dev. 2.9 °C, 14 °C range); **biggest swing:** New Brunswick (22.8 °C range)
