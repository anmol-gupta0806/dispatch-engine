from sim.simulator import World

from sim.location_store import location_update_bulk

PING_INTERVAL_SECONDS=4

def send_pings( w: World, r , interval : int = PING_INTERVAL_SECONDS )->None:
    rows=[
        (u.id,u.x,u.y)
        for u in w.units
        if (u.id+w.now) % interval==0
        
    ]
    location_update_bulk(r,rows,w.now)






