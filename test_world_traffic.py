from sim.simulator import World
from sim.baseline import dispatch_nearest
from sim.models import Request
from sim.traffic import Zone

zone = Zone(x=10, y=10, radius=2, speed_kmh=15)

for label, zones in [("no traffic", []), ("traffic", [zone])]:
    world = World(2, zones=zones)
    a, b = world.units
    a.x, a.y = 10, 10          # 2 km away, inside the zone
    b.x, b.y = 15, 10          # 3 km away, outside

    req = Request(id=0, x=12, y=10, created_at=0)
    world.requests.append(req)
    dispatch_nearest(world)

    picked = req.id == a.request_id
    while req.arrived_at is None:
        world.tick()
    print(f"{label}: picked A={picked}, arrived_at={req.arrived_at}")