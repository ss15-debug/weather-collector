# Weather Data Pipeline
My first project: fetch real weather data, analyze it with pandas, and save the results.

# GOAL
- Pull **real** weather data from a public API
- Turn the data into a **pandas** table
- Analyze the table
- **save** the results

## API: [click here](https://open-meteo.com/)
It is free and needs no API key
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
- the API is called with `timezone=auto`, so each city answers on its own local clock.
  Keep the city's timezone and a `time_utc` column so the cities can be compared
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
- Weather.csv will contain all the information that the pandas table held:
  `city, time, temp_c, time_utc, timezone` (`time` is that city's local clock)
- Summary.json will have the critical information analyzed
  - `timezones` - the timezone each city's local times are in
  - `avg_by_city`, `freezing_by_city` and the per-city statistics
  - `hottest` / `coldest` - these give `local_time` **and** `time_utc`, because
    the same local hour is a different moment in New York and San Francisco
