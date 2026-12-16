import time 
import redis
import json
import statistics
import http.client

from redis.retry import Retry
from redis.backoff import NoBackoff

from sim.location_store import GEO_KEY,SEEN_KEY,update_location



r=redis.Redis(host="127.0.0.1" ,
                port=6379 , 
                decode_responses=True , 
                socket_connect_timeout=1 , 
                socket_timeout=1 ,
                retry=Retry(NoBackoff(),0)
            )

r.delete(GEO_KEY,SEEN_KEY)

N=2000
ids=[i for i in range(900000,900000+N)]


conn=http.client.HTTPConnection(host="127.0.0.1" , port=8000 , timeout=5)
http_times=[]

def report(name , times):
    times.sort()
    median = statistics.median(times)*1000
    p95 = times[int(0.95*(len(times)-1))]*1000
    print(f"{name}: {len(times) / sum(times):.0f}/s, median {median:.2f} ms, p95 {p95:.2f} ms")




for uid in ids:
    body=json.dumps({"unit_id" : uid , "x" :10 , "y" : 10})
    start=time.perf_counter()
    conn.request("POST" , "/ping" , body , {"content-type" : "application/json"})
    response=conn.getresponse()
    response.read()
    http_times.append(time.perf_counter()-start)
    assert response.status==200 , response.status
conn.close()
report("HTTP " , http_times)

direct_times=[]
for uid in ids:
    start=time.perf_counter()
    update_location(r,uid,10,10,int(time.time()))
    direct_times.append(time.perf_counter()-start)

report("Direct" , direct_times)
r.zrem(GEO_KEY, *ids)
r.hdel(SEEN_KEY, *ids)


    


