from sim.simulator import World
from sim.baseline import dispatch_nearest

w = World(num_units=60, request_rate_per_min=2, seed=1)

for _ in range(3600):          # one simulated hour
    w.tick()
    dispatch_nearest(w)

done = [r for r in w.requests if r.wait_time is not None]
waits = [r.wait_time for r in done]

print("requests created:", len(w.requests))
print("requests picked up:", len(done))
print("still waiting:", len(w.pending_requests()))
print("average wait (s):", sum(waits) / len(waits))
print("longest wait (s):", max(waits))