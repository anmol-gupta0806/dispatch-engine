import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

print(r.ping())

r.set("unit:1" , "hello" )

print(r.get("unit:1"))

r.geoadd(key , )