from sim.simulator import World
from sim.geo import dist

w = World(num_units=1, seed=1)
while not w.requests:
    w.tick()

req = w.requests[0]
unit = w.units[0]
print("start:", round(unit.x, 2), round(unit.y, 2), " target:", round(req.x, 2), round(req.y, 2))

w.assign(unit, req)
print("travel time:", unit.arrives_at - w.now, "s")

last = (unit.x, unit.y)
while unit.arrives_at is not None:
    w.tick()
    if w.now % 60 == 0:
        moved = dist(last[0], last[1], unit.x, unit.y)
        print(w.now, round(unit.x, 2), round(unit.y, 2), "moved", round(moved, 3), "km")
        last = (unit.x, unit.y)

print("arrived exactly at target:", (unit.x, unit.y) == (req.x, req.y))