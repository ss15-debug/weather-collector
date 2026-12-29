# GOAL
- Pull **real** weather data from a public API
- Turn the data into a **pandas** table 
- Analyze the table 
- **save** the results

## API: [click here](https://open-meteo.com/) 
It is free and needs no API key
I will use hourly *temperature_2m* and *past_days* 

# Plan 
## Step 1 - Fetch
- Write a function fetch_weather(city, lat, lon) that calls the API 
- Call raise_for_status() inside a try/except to prevent crashing
- look and understand the json of the response 
## Step 2 - Build
- Build the dataframe of each city with columns: city, time, temp_c
- merge the cities into one DataFrame 
- convert time to a real datetimes 
## Step 3 - Inspect and Engineer
*Look at the data and try finding results on your own*  
1. What is the avg temperature by City?
2. Which city had the hottest and coldest hour? When?
3. How many hours was each city below 0 °C?
4. Add a temp_f column computed from temp_c 
5. Using a NumPy array of one city's temperatures, find the mean, standard deviation and range
## Step 4 - Store
- save the combined table into a csv file [Call it weather.csv]
- save the answers to our questions into a json [Call it summary.json]
