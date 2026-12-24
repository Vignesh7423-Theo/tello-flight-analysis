from djitellopy import Tello
import pandas as pd
import time, threading

tello = Tello()
tello.connect()
print("Battery:", tello.get_battery())

rows = []
flying = True
phase = "ground"

def logger():
    start = time.time()
    while flying:
        s = tello.get_current_state()
        s["t"] = round(time.time() - start, 1)
        s["phase"] = phase
        rows.append(s)
        time.sleep(0.5)

thread = threading.Thread(target=logger)
thread.start()

try:
    phase = "takeoff"; tello.takeoff()
    phase = "up";      tello.move_up(50)
    phase = "forward"; tello.move_forward(100)
    phase = "rotate";  tello.rotate_clockwise(180)
    phase = "back";    tello.move_forward(100)
    phase = "land";    tello.land()
except Exception as e:
    print("Problem:", e)
    tello.land()
finally:
    flying = False
    thread.join()
    pd.DataFrame(rows).to_csv("flight_01.csv", index=False)
    print("Saved", len(rows), "rows")
