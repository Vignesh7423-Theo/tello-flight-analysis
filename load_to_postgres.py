import glob
import getpass
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

password = getpass.getpass("PostgreSQL password: ")
url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="tello",
)
engine = create_engine(url)

frames = []
for f in sorted(glob.glob("flight_2*.csv")):
    df = pd.read_csv(f)
    df["flight_id"] = f.replace("flight_", "").replace(".csv", "")
    frames.append(df)

flights = pd.concat(frames, ignore_index=True)
flights = flights.rename(columns={"time": "motor_time_s", "t": "seconds_logged"})
flights.to_sql("telemetry", engine, if_exists="replace", index=False)
print("Loaded", len(flights), "rows into table telemetry")