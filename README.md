# Tello Flight Telemetry Analysis

A small data pipeline built around a DJI Ryze Tello drone: fly it with Python, log its sensor data, then analyse it.

![Height and battery for two flights](flights_chart.png)

## What it does

1. `fly_and_log.py` flies a short test route with the drone and records its telemetry (height, battery, temperature, speed, acceleration) twice a second.
2. `analyze_flights.py` loads every saved flight and prints one summary row per flight.
3. `plot_flights.py` draws height and battery over time for each flight.

## Tools

Python, pandas, matplotlib, djitellopy, Git/GitHub.

## What I found so far

- Both test flights show the same pattern: takeoff to about 85 cm, a hover of about 5 seconds, then a drop back to the floor.
- The drone reported `error No valid imu` when asked to climb further, which may have caused the drop. This is not confirmed.
- The battery lost about 4 to 5% per 10-second flight, and about 13% more while sitting on the ground between flights. This points to a worn battery, so I am replacing it.

## Next steps

- Fly again with a new battery and compare.
- Load the data into PostgreSQL and query it with SQL.
- Build a Power BI dashboard of battery use and flight height.

## How to run

    py -m pip install djitellopy pandas matplotlib
    py fly_and_log.py        # needs the Tello Wi-Fi
    py analyze_flights.py    # works on normal Wi-Fi
    py plot_flights.py