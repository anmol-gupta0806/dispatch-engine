import redis 
from sim.location_store import update_location,nearby_units , SEEN_KEY , GEO_KEY
from sim.simulator import World
from sim.geo import dist

w=World(num_units=40 , seed=1)

r=redis.Redis()
r.delete(SEEN_KEY,GEO_KEY)

for u in w.units:
    update_location(r,u.id,u.x , u.y, now=0)

px,py,radius=10.0,10.0,4.0

from_redis = nearby_units(r,px,py,radius)

brute=sorted(
    ( dist(u.x,u.y,px,py),u.id) for u in w.units
    if dist(u.x,u.y,px,py) <= radius
)

print("from redis:" ,[uid for uid , d in from_redis ] )
print("from brute:" ,[uid for d,uid in brute ] )

print("same units same order:" , [uid for uid , d in from_redis ]==[uid for d , uid in brute ] )



