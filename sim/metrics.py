from sim.simulator import World

def percentile(values: list[int] , p:float)->int:
    ordered = sorted(values)
    index = round(p / 100 * (len(ordered) - 1))
    return ordered[index]


def summarize(world: World) -> dict:
    created = len(world.requests)
    waiting = len(world.pending_requests())
    waits = [r.wait_time for r in world.requests if r.wait_time is not None]
    completed = len(waits)

    summary = {
        "created": created,
        "completed": completed,
        "waiting": waiting,
        "in_transit": created - completed - waiting,
        "avg_wait": None,
        "p50_wait": None,
        "p95_wait": None,
        "max_wait": None,
    }

    if waits:
        summary["avg_wait"] = sum(waits) / len(waits)
        summary["p50_wait"] = percentile(waits, 50)
        summary["p95_wait"] = percentile(waits, 95)
        summary["max_wait"] = max(waits)

    return summary