from sim.simulator import World
from sim.baseline import dispatch_nearest
from sim.metrics import summarize

w = World(num_units=45, request_rate_per_min=2, seed=1)

for _ in range(28800):
    w.tick()
    dispatch_nearest(w)

for key, value in summarize(w).items():
    print(key, ":", value)