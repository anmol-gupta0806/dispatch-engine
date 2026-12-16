import random
import time

import redis

from sim.geo import dist
from sim.location_store import update_location, nearby_units, GEO_KEY, SEEN_KEY
from sim.simulator import World

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

RADIUS = 3.0
LOOKUPS = 1000
K = 5

def brute_nearby(units, x, y, radius):
    found = [(dist(u.x, u.y, x, y), u.id) for u in units]
    found = [(d, uid) for d, uid in found if d <= radius]
    return [uid for d, uid in sorted(found)][:K]
def benchmark(num_units):
    w = World(num_units=num_units, seed=1)

    r.delete(GEO_KEY, SEEN_KEY)
    for u in w.units:
        update_location(r, u.id, u.x, u.y, now=0)

    rng = random.Random(123)
    points = [(rng.uniform(0, 20), rng.uniform(0, 20)) for _ in range(LOOKUPS)]

    start = time.perf_counter()
    brute_results = [brute_nearby(w.units, x, y, RADIUS) for x, y in points]
    brute_ms = (time.perf_counter() - start) / LOOKUPS * 1000

    start = time.perf_counter()
    redis_results = [[uid for uid, d in nearby_units(r, x, y, RADIUS, K)] for x, y in points]
    redis_ms = (time.perf_counter() - start) / LOOKUPS * 1000

    same_set = sum(1 for a, b in zip(brute_results, redis_results) if set(a) == set(b))
    same_order = sum(1 for a, b in zip(brute_results, redis_results) if a == b)

    print(f"{num_units:>6} units | brute {brute_ms:8.3f} ms | redis {redis_ms:8.3f} ms | "
          f"same units {same_set}/{LOOKUPS} | same order {same_order}/{LOOKUPS}")


for n in [40, 1000, 10000,30000]:
    benchmark(n)