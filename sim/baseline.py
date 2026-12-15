from sim.geo import dist
from sim.simulator import World

def dispatch_nearest(world: World) ->None:
    
    for req in world.pending_requests():
        free=world.free_units()
        if not free:
            return
        nearest=min(
            free,
            key=lambda u: dist(u.x , u.y , req.x , req.y)
        )
        world.assign(nearest  , req)

