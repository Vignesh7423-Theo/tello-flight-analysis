-- 1. Check that all flights loaded
SELECT flight_id, COUNT(*) AS rows_logged
FROM telemetry
GROUP BY flight_id
ORDER BY flight_id;

-- 2. Battery, height and temperature per flight
SELECT
    flight_id,
    MAX(bat) AS start_battery,
    MIN(bat) AS end_battery,
    MAX(bat) - MIN(bat) AS battery_used,
    MAX(tof) AS max_height_cm,
    MAX(temph) AS max_temp
FROM telemetry
GROUP BY flight_id
ORDER BY flight_id;

-- 3. When did each flight start dropping? (positive vgz = moving down)
SELECT flight_id, MIN(seconds_logged) AS drop_started_at_s
FROM telemetry
WHERE vgz > 0
GROUP BY flight_id
ORDER BY flight_id;