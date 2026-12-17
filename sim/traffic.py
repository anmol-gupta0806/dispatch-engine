
from dataclasses import dataclass
import math

from sim.geo import dist , travel_time
@dataclass
class Zone:
    x : float
    y : float
    radius : float
    speed_kmh : float

def km_inside(x1:float,y1:float,x2:float,y2:float,z:Zone)->float:
    x_dirn , y_dirn = x2-x1 , y2-y1
    fx , fy=x1-z.x , y1-z.y

    a=x_dirn*x_dirn+y_dirn*y_dirn
    b=2*(x_dirn*fx + y_dirn*fy)
    c=(fx*fx + fy*fy )-z.radius*z.radius

    if a==0:
        return 0
    disc=b*b-4*a*c
    if disc<=0:
        return 0
    t1=(-b- math.sqrt(disc))/(2*a)
    t2=(-b + math.sqrt(disc))/(2*a)
    t1=max(0,t1)
    t2=min(t2,1)
    if(t2<=t1):
        return 0
    return (t2-t1)*dist(x1,y1,x2,y2)

def zone_travel_time(x1 : float,y1 : float,x2 : float,y2 : float,zones,speed_km_h)->int:
    eff_dist=dist(x1,y1,x2,y2)
    
    for zone in zones:
        km=km_inside(x1,y1,x2,y2,zone)
        eff_dist+=km*(speed_km_h/zone.speed_kmh -1)
    return travel_time(eff_dist,speed_km_h)






    


