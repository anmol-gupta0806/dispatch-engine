from dataclasses import dataclass
from enum import Enum


class Unitstatus(Enum):
    FREE= "Free"
    BUSY = "Busy"

@dataclass
class Unit:
    id : int
    x : float
    y : float
    status : Unitstatus = Unitstatus.FREE
    request_id : int | None = None
    arrives_at : int | None = None
    free_at : int | None = None
    start_x : float | None = None 
    start_y : float | None = None
    dest_x : float | None = None
    dest_y : float | None = None
    depart_at : int | None=None

@dataclass
class Request:
    id : int
    x :float
    y: float
    created_at : int
    assigned_at  : int | None = None
    arrived_at : int | None = None

    @property
    def wait_time(self) ->int | None:
        if self.arrived_at is None:
            return None
        else:
            return self.arrived_at-self.created_at

