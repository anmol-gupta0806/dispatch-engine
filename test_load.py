import redis 
import time

from sim.simulator import World
from sim.pinger import send_pings , PING_INTERVAL_SECONDS
from sim.location_store import SEEN_KEY,GEO_KEY,freshness
from sim.baseline import dispatch_nearest


r = redis.Redis(host="localhost", port=6379, decode_responses=True)
    
TICKS=120

def load_test(num_units: int):

    w=World(num_units , seed=1)
    r.delete(SEEN_KEY,GEO_KEY)

    sim_total=0
    ping_worst=0
    ping_total=0
    
    
    for _ in range ( TICKS):
        t0=time.perf_counter()
        w.tick()
       

        dispatch_nearest(w)
        t1=time.perf_counter()
        send_pings(w,r)
        t2=time.perf_counter()


        sim_total+=t1-t0
        ping_total+=t2-t1
        ping_worst=max(ping_worst,t2-t1)

    fresh=freshness(r,w.now)
    print(
        f"{num_units:>6} units | {num_units / PING_INTERVAL_SECONDS:>6.0f} pings/s | "
        f"sim {sim_total / TICKS * 1000:7.2f} ms/tick | "
        f"pings {ping_total / TICKS * 1000:7.2f} ms/tick (worst {ping_worst * 1000:7.2f}) | "
        f"stored {r.zcard(GEO_KEY)} | max age {fresh['max']}"
    )

for n in [1000, 5000, 10000]:
    load_test(n)
