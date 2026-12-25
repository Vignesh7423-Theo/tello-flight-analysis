import glob
import pandas as pd
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

for f in sorted(glob.glob("flight_2*.csv")):
    df = pd.read_csv(f)
    label = f.replace("flight_", "").replace(".csv", "")
    ax1.plot(df["t"], df["tof"], label=label)
    ax2.plot(df["t"], df["bat"], label=label)

ax1.set_ylabel("Height above floor (cm)")
ax1.set_title("Tello flights: takeoff, hover, then drop")
ax1.legend()
ax2.set_ylabel("Battery (%)")
ax2.set_xlabel("Seconds since logging started")

plt.tight_layout()
plt.savefig("flights_chart.png", dpi=150)
print("Saved flights_chart.png")