# Tello Flight Telemetry Pipeline

An end-to-end data project built around a DJI Ryze Tello drone: fly it with Python, log its sensor data, store it in PostgreSQL, query it with SQL and show it in a Power BI dashboard.

![Power BI dashboard](Dashboard.png)

## Pipeline

Tello drone -> CSV files (Python) -> pandas summary and charts -> PostgreSQL -> SQL queries -> Power BI dashboard

## Files

| File | What it does |
|---|---|
| `fly_and_log.py` | Flies a short test route and logs telemetry twice a second |
| `analyze_flights.py` | Loads all flight files and prints one summary row per flight |
| `plot_flights.py` | Draws height and battery over time for each flight |
| `load_to_postgres.py` | Loads all flights into a PostgreSQL table called `telemetry` |
| `queries.sql` | SQL queries: row counts, battery and height per flight, drop detection |
| `tello_dashboard.pbix` | Power BI dashboard built on the PostgreSQL table |

## Tools

Python, pandas, matplotlib, djitellopy, PostgreSQL, SQL, Power BI, Git/GitHub.

## What I found

- Both test flights follow the same pattern: takeoff to about 85 cm, a hover of about 5 seconds, then a drop back to the floor. A SQL query for the first moment of downward speed gives 8.0 seconds in both flights.
- The drone returned `error No valid imu` when asked to climb further. This may be why it came down, but I have not confirmed the cause.
- The battery lost 4% and 5% during the two 10-second flights, and about 13% more while the drone sat on the ground between them. This points to a worn battery, which I am replacing.
- The numbers from pandas, SQL and Power BI all agree.

## Limits

Only two short flights so far, so these findings are early. More flights are needed before drawing conclusions.

## Next steps

- Replace the battery, calibrate the drone's motion sensor and fly again.
- Add the new flights to the database and compare them with these two.
- Add more charts, for example temperature and acceleration.

## How to run

    py -m pip install djitellopy pandas matplotlib sqlalchemy psycopg2-binary
    py fly_and_log.py          # needs the Tello Wi-Fi
    py analyze_flights.py
    py plot_flights.py
    py load_to_postgres.py     # asks for your PostgreSQL password