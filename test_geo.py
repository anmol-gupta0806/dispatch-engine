from sim.geo import dist , travel_time

d = dist(0, 0, 3, 4)
print("distance:", d)                      

t = travel_time(d, speed_km_h=30)
print("travel time:", t)                   

print("same point:", dist(2, 2, 2, 2))  