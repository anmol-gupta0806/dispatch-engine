from sim.traffic import Zone, km_inside, zone_travel_time

zone = Zone(x=10, y=10, radius=2, speed_kmh=15)

cases = [
    ("misses",        (0, 0, 5, 0)),
    ("straight thru", (5, 10, 15, 10)),
    ("starts inside", (10, 10, 15, 10)),
    ("all inside",    (9, 10, 11, 10)),
    ("touches edge",  (5, 12, 15, 12)),
    ("zone behind",   (13, 10, 18, 10)),
    ("zero length",   (10, 10, 10, 10)),
]

for name, trip in cases:
    km = km_inside(*trip, zone)
    secs = zone_travel_time(*trip, [zone], 30)
    print(f"{name:14} inside={km:.2f} km  time={secs} s")

print("no zones:", zone_travel_time(5, 10, 15, 10, [], 30), "s")