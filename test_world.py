from sim.simulator import world

w = world(num_units=5, random_seed=1)
print("time:", w.now)
for u in w.units:
    print(u)

a = world(num_units=5, random_seed=1)
b = world(num_units=5, random_seed=1)
c = world(num_units=5, random_seed=2)

print("same seed, same world:", a.units == b.units)       
print("different seed, different world:", a.units == c.units)  