from sim.simulator import World
from sim.models import Unitstatus
from sim.geo import dist, travel_time

w = World(num_units=3, request_rate_per_min=2, seed=1)

while not w.requests:
    w.tick()

req = w.requests[0]
unit = w.free_units()[0]

# Work out the expected answer by hand, BEFORE assigning
expected_travel = travel_time(dist(unit.x, unit.y, req.x, req.y), 30)

w.assign(unit, req)
print("unit status:", unit.status)                 # BUSY
print("expected travel (s):", expected_travel)
print("assigned_at - created_at:", req.assigned_at - req.created_at)   # 0 here

while unit.status == Unitstatus.BUSY:
    w.tick()

print("wait time:", req.wait_time)                 # should equal expected_travel
print("unit at request location:", (unit.x, unit.y) == (req.x, req.y))  # True
print("unit is free again:", unit.status == Unitstatus.FREE)            # True

try:
    w.assign(unit, req)        # request already assigned
except ValueError as e:
    print("caught:", e)