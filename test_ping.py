import time

import redis

from sim.simulator import World
from sim.pinger import send_pings
from sim.location_store import SEEN_KEY,GEO_KEY,freshness
from sim.baseline import dispatch_nearest



r = redis.Redis(host="localhost", port=6379, decode_responses=True)
r.delete(SEEN_KEY,GEO_KEY)

r=redis.Redis()
w=World(1000,seed=1)

ping_time=0.0
TICKS=120

for _ in range(TICKS):
    w.tick()
    dispatch_nearest(w)

    start=time.perf_counter()
    send_pings(w,r)
    ping_time+=time.perf_counter()-start
print("avg time per send_pings call:", round(ping_time / TICKS * 1000, 2), "ms")
print("units in redis:", r.zcard(GEO_KEY))
print("freshness:", freshness(r, w.now))






