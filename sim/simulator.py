from sim.models import Unit,Unitstatus,Request
from sim.geo import dist , travel_time
import random
from sim.traffic import zone_travel_time , Zone

MAP_SIZE_KM = 20
SERVICE_TIME_SECONDS=300
TRAVEL_SPEED_KMH=30

class World:
    def __init__(self , num_units : int ,request_rate_per_min : float=2.0 ,
                  seed : int = 42,zones : list[Zone] | None = None):
        
        self.unit_rng=random.Random(seed)
        self.request_rng=random.Random(seed+1)
        self.now=0
        self.units : list[Unit]=[]
        self.requests : list[Request] = []
        self.request_rate_per_second=request_rate_per_min/60

        self._spawn_units(num_units)
        self.next_request_at=self.request_rng.expovariate(self.request_rate_per_second)
        self.zones=zones if zones is not None else []
        

    def _spawn_units(self , num_units : int) ->None:
        for i in range(num_units):
                
            unit=Unit(
                id=i,
                x=self.unit_rng.uniform(0,MAP_SIZE_KM),
                y=self.unit_rng.uniform(0,MAP_SIZE_KM)
            )
            self.units.append(unit)
    def tick(self) -> None:
        self.now+=1
        self._update_units()
        self._generate_requests()

    def _generate_requests(self)->None:
        while(self.next_request_at <= self.now):
            temp_request=Request(
                id=len(self.requests),
                x=self.request_rng.uniform(0,MAP_SIZE_KM),
                y=self.request_rng.uniform(0,MAP_SIZE_KM),
                created_at=self.now

            )
            self.requests.append(temp_request)
            self.next_request_at+=self.request_rng.expovariate(self.request_rate_per_second)
    def assign(self , unit : Unit , request : Request):
        if unit.status!=Unitstatus.FREE:
            raise ValueError (f"unit {unit.id} is not free")
        
        if request.assigned_at!=None:
            raise ValueError (f"request {request.id} is occupied")
        
        distance=dist(unit.x , unit.y , request.x , request.y)
        time_needed=zone_travel_time(unit.x , unit.y , request.x , request.y,self.zones , TRAVEL_SPEED_KMH)

        unit.arrives_at=self.now+time_needed
        unit.free_at=unit.arrives_at+SERVICE_TIME_SECONDS
        unit.request_id=request.id
        unit.status=Unitstatus.BUSY
        unit.start_x=unit.x
        unit.start_y=unit.y
        unit.dest_x=request.x
        unit.dest_y=request.y
        unit.depart_at=self.now



        request.assigned_at=self.now

    def free_units(self) -> list[Unit]:
        return [u for u in self.units if u.status==Unitstatus.FREE]
    def pending_requests(self) ->list[Request]:
        return [ r for r in self.requests if r.assigned_at is None]

    def _update_units(self):
        for unit in self.units:
            if unit.status!=Unitstatus.BUSY:
                continue
            if unit.arrives_at!=None and unit.arrives_at<=self.now:
                request=self.requests[unit.request_id]
                request.arrived_at=unit.arrives_at

                unit.arrives_at=None
                unit.x=request.x
                unit.y=request.y
            elif unit.arrives_at!=None:
                self._move(unit)

            if unit.free_at!=None and unit.free_at<=self.now:
                unit.status=Unitstatus.FREE
                unit.request_id=None
                unit.free_at=None

    def _move(self , unit : Unit) -> None:
        duration = unit.arrives_at-unit.depart_at
        if duration>0 :
            progress=(self.now-unit.depart_at)/duration
        else:
            progress=1
        progress=min(max(0.0,progress),1.0)

        unit.x=unit.start_x+(progress*(unit.dest_x-unit.start_x))
        unit.y=unit.start_y+(progress*(unit.dest_y-unit.start_y))

    
