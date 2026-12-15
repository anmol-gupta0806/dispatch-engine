import math

def dist (  x1 : float , y1:float , x2 : float , y2 : float)  -> float:
    return math.sqrt   (((x1-x2)**2) + ((y1-y2)**2))

def travel_time ( distance : float , speed_km_h : float) -> int:
    distance*=3600
    t= distance / speed_km_h
    t=round(t)
    return t