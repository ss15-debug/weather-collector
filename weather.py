import requests 
import pandas as pd 
import numpy as np 
import json 

CITIES = {
    "New Brunswick" : (40.49, -74.45),
    "New York" : (40.71, -74.01),
    "San Francisco" : (37.77, -122.42)
}
URL = "https://api.open-meteo.com/v1/forecast"

def fetch_weather(city, lat, long):
    """
    From the API, get the information about the weather for the city at the given lat and long 
    """
    param = {
        "latitude": lat,
        "longitude": long,
        "hourly": "temperature_2m",
        "past_days": 30, # we are looking at the last 30 days
        "forecast_days": 0,
        "timezone": "auto"
    }
    try: 
        r = requests.get(URL, params=param, timeout=10) # the timeout tells it to stop waiting if server is slow
        r.raise_for_status()
    except requests.exceptions.Timeout as e:
        print(f"For city {city}, we had a timeout from the server: {e}") 
        return None
    except requests.exceptions.RequestException as e:
        print(f"For city {city}, we had a request error from the server: {e}")
        return None
    else: 
        return r.json()


def build_table(responses, city): 
    """
    This method takes the city name and API json response and returns a DataFrame with 
    city, time (the city's own local clock), time_utc, temp_c and timezone
    """   
    list_temp_c = responses["hourly"]["temperature_2m"]
    list_time = responses["hourly"]["time"]
    tz_name = responses["timezone"] # e.g. "America/New_York", because we asked for timezone=auto

    df = pd.DataFrame({
        "city": city,
        "time": pd.to_datetime(list_time), # local wall clock, no timezone attached to it
        "temp_c": list_temp_c
    })
    # Each city comes back on its own local clock, so "15:00" does NOT mean the same
    # moment in New York and San Francisco. Attach the real timezone and also keep a
    # UTC column so rows from different cities can be compared to each other.
    # ambiguous/nonexistent handle the hour that repeats or is skipped on a DST switch
    df["time_utc"] = (df["time"]
                      .dt.tz_localize(tz_name, ambiguous=True, nonexistent="shift_forward")
                      .dt.tz_convert("UTC"))
    df["timezone"] = tz_name
    return df

def describe_row(row):
    """
    Describes one row of the table. The time is given twice: the city's own local
    time (with the timezone it belongs to) and the same moment in UTC, so that a
    New York row and a San Francisco row can actually be compared.
    """
    return {
        "city": row["city"],
        "temp_c": float(row["temp_c"]),
        "local_time": str(row["time"]),
        "timezone": row["timezone"],
        "time_utc": str(row["time_utc"])
    }

def analyze(df):  
    """
    Gives the summary of the data collected 
    """      
    summary = {}

    cities = list(df["city"].unique()) # only the cities we actually fetched

    summary["timezones"] = df.groupby("city")["timezone"].first().to_dict()

    summary["avg_by_city"] = df.groupby("city")["temp_c"].mean().to_dict()

    hot_row = df.loc[df["temp_c"].idxmax()] # get the hottest row
    summary["hottest"] = describe_row(hot_row)

    cold_row = df.loc[df["temp_c"].idxmin()] # get the coldest row
    summary["coldest"] = describe_row(cold_row)

    freezing_by_city = df[df["temp_c"] < 0].groupby("city").size()
    freezing_by_city = freezing_by_city.reindex(cities, fill_value=0) # makes any missing cities 0

    summary["freezing_by_city"] = freezing_by_city.to_dict()

    for key in cities:
        temps = df[df["city"] == key]["temp_c"].to_numpy()
        m = np.mean(temps)
        sd = np.std(temps)
        r = temps.max() - temps.min()
        summary[key+" statistics"] = {
            "mean": float(m),
            "standard deviation": float(sd), 
            "range": float(r)
        }

    return summary

def save(df, summary):              
    df.to_csv("weather.csv", index= False)
    with open("summary.json", "w") as f: 
        json.dump(summary, f, indent=2)

def main():                         
    city_tables = []
    for key in CITIES.keys():
        name = key 
        location = CITIES[key]
        data = fetch_weather(name, lat=location[0], long=location[1])
        if(data is None): continue #If the request was unsuccessful 
        city_tables.append(build_table(responses=data, city=name))
    if len(city_tables) == 0: return
    df = pd.concat(city_tables, ignore_index=True) #merge the data frame for cities
    # time was already turned into real datetimes inside build_table
    print(df.head())
    # print(df.shape) Should be (2160, 5)
    summary = analyze(df=df)
    #print(summary)
    save(df=df, summary=summary)


if __name__ == "__main__":
    main()
