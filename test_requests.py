from sim.simulator import world

w=world(5 , random_seed=2)

for _ in range(3600):
    w.tick()



print("time:", w.now)                     
print("requests in 1 hour:", len(w.requests))  

for i in range(0,124,4):
    print(w.requests[i])

a=world(5 , random_seed=42)
b=world(5 , random_seed=42)

for _ in range(1000):
    a.tick()
    b.tick()

print("request is same" , a.requests==b.requests)

# burst

nw=world(5 ,request_rate_per_min=600 , random_seed=42)

for _ in range(60):
    nw.tick()



print("time:", nw.now)                     
print("requests in 1 min:", len(nw.requests))


times=[r.created_at for r in nw.requests]
print( "len is" , len(times)!= len(set(times)))


