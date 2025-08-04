import pandas as pd
from datetime import datetime

# Read the CSV file
df = pd.read_csv("Temps_Fremont.csv")

# Ensure the date column is in datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Filter for dates after 2025-01-27
df = df[df["date"] > pd.Timestamp("2025-01-27")]

# Filter for air temperature (_A_)
df_air = df[df["type"] == "A"]

# Group by date and calculate min and max air temperature
daily_temps = (
    df_air.groupby(df_air["date"].dt.date)["temperature"]
    .agg(["min", "max"])
    .reset_index()
)


def f_to_c(f):
    return (f - 32) * 5.0 / 9.0


daily_temps["tmin"] = daily_temps["min"].apply(f_to_c)
daily_temps["tmax"] = daily_temps["max"].apply(f_to_c)

# Prepare final DataFrame
final = daily_temps[["date", "tmin", "tmax"]]

# Save to CSV
final.to_csv("air_temps_celsius.csv", index=False)
