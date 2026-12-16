from sim.simulator import World
from sim.metrics import summarize
from sim.baseline import dispatch_nearest


FLEET_SIZES = [30, 35, 38, 40, 45, 60]
HOURS=8
SEED=1
RATE_PER_MIN=2


def run_baseline(num_units , hours=HOURS , rate=RATE_PER_MIN , seed=SEED):
    w=World(num_units , rate , seed)
    for _ in range(hours*3600):
        w.tick()
        dispatch_nearest(w)
    return summarize(w)

def fmt(value):
    return "-" if value is None else f"{value:.0f}"


def table_row(num_units, s):
    return (
        f"| nearest | {num_units} | {s['created']} | {s['completed']} | "
        f"{s['waiting']} | {s['in_transit']} | {fmt(s['avg_wait'])} | "
        f"{fmt(s['p95_wait'])} | {fmt(s['max_wait'])} |"
    )

if __name__=="__main__":
    header = (
        f"# Results\n\n"
        f"Settings: {HOURS} simulated hours, {RATE_PER_MIN} requests/min, seed {SEED}. "
        f"Waits in seconds.\n\n"
        "| method | units | created | completed | waiting | in transit | avg | p95 | max |\n"
        "|---|---|---|---|---|---|---|---|---|\n"
    )
    rows = []
    for n in FLEET_SIZES:
        print(f"running {n} units...")
        summary = run_baseline(n)
        print(summary)
        rows.append(table_row(n, summary))

    with open("RESULTS.md", "a") as f:
        f.write(header + "\n".join(rows) + "\n")

    print("saved RESULTS.md")
