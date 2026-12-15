from sim.models import unit , request , unitstatus

u = unit( id=1 , x=2 , y=3)
r=request( id=2 , x=3 , y=4 , created_at = 5)


print (u)
print (r)
print("wait before arrival : " , r.wait_time)

r.arrived_at = 9

print("wait after arrival : " , r.wait_time)