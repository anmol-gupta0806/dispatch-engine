import redis

import math 

ORIGIN_LAT = 22.50
ORIGIN_LNG = 88.30
KM_PER_DEG_LAT = 111.32
KM_PER_DEG_LNG = KM_PER_DEG_LAT * math.cos(math.radians(ORIGIN_LAT))

GEO_KEY = "units:geo"
SEEN_KEY = "units:last_seen"

def to_latlang(x : float , y: float) -> tuple[float,float]:
    lat=ORIGIN_LAT+ y/KM_PER_DEG_LAT
    lng=ORIGIN_LNG+ x/KM_PER_DEG_LNG

    return lat,lng


def update_location(r , unit_id : int ,  x: float , y: float , now : int) -> None:
    lat,lng=to_latlang(x,y)
    r.geoadd(GEO_KEY, (lng , lat , str(unit_id) ))
    r.hset(SEEN_KEY, str(unit_id) , now)



def nearby_units(r , x: float , y: float , radius_km : float , count:int | None=None ) -> list[tuple[int , float]]:
    lat,lng=to_latlang(x,y)
    results=r.geosearch(
        GEO_KEY,
        longitude=lng ,
        latitude=lat,
        radius=radius_km,
        unit="km",
        sort="ASC",
        count=count,
        withdist=True
    )
    return [(int(member), dist ) for member , dist in results]

def location_update_bulk(r  ,rows : list[tuple[int,float,float]] , now: int) ->None:
    if not rows:
        return
    geo_values=[]
    seen={}

    for id,x,y in rows:
        lat,lng=to_latlang(x,y)
        geo_values.extend((lng , lat ,str(id)))
        seen[str(id)]=now

    pipe=r.pipeline(transaction=False)
    pipe.geoadd(GEO_KEY,geo_values)
    pipe.hset(SEEN_KEY,mapping=seen)
    pipe.execute()

        
def freshness(r, now:int)->dict:
    seen=r.hgetall(SEEN_KEY)
    ages=sorted(now-int(t) for t in seen.values())
    if not ages:
        return {"units:0"}
    return{
        "units" : len(ages),
        "median": ages[len(ages) // 2],
        "p95": ages[round(0.95 * (len(ages) - 1))],
        "max": ages[-1],
    }
