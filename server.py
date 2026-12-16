from fastapi  import FastAPI , Query
from redis.backoff import NoBackoff
from redis.retry import Retry
import time
from pydantic import BaseModel , Field
from sim.location_store import update_location , nearby_units
import redis

r=redis.Redis(host="127.0.0.1" , port=6379 , decode_responses=True , socket_connect_timeout=1,
    socket_timeout=1,
    retry=Retry(NoBackoff(), 0), )

class Ping(BaseModel):
    unit_id :int= Field(ge=0)
    x : float = Field(ge=0 , le=20)
    y : float = Field(ge=0 , le=20)


app=FastAPI()


@app.get("/health")
def health():
    return{"status" : "ok" , "redis" : r.ping()}


@app.post("/ping")
def ping(p:Ping):
    t =time.time()
    update_location(r,p.unit_id,p.x,p.y , t)
    return {"stored" : p.unit_id , "at" : t}

@app.get("/nearest")
def nearest(
    x: float = Query(ge=0 , le=20),
    y: float = Query(ge=0 , le=20),
    radius : float = Query(3, gt=0 , le=30),
    count : int = Query(5 ,ge=1 , le=50)):


    found=nearby_units(r,x,y,radius,count)

    return { "units" : [{"unit_id" : uid , "km" : km} for uid,km in found]}
    


