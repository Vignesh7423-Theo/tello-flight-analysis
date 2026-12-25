import glob
import pandas as pd

files = sorted(glob.glob("flight_2*.csv"))
frames = []
for f in files:
    df = pd.read_csv(f)
    df["flight_id"] = f.replace("flight_", "").replace(".csv", "")
    frames.append(df)
flights = pd.concat(frames, ignore_index=True)

summary = flights.groupby("flight_id").agg(
    seconds=("t", "max"),
    start_battery=("bat", "first"),
    end_battery=("bat", "last"),
    max_height_cm=("h", "max"),
    max_tof_cm=("tof", "max"),
    max_temp=("temph", "max"),
)
summary["battery_used"] = summary["start_battery"] - summary["end_battery"]
print(summary)