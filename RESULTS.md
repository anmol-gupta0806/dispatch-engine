# Results

Settings: 8 simulated hours, 2 requests/min, seed 1. Waits in seconds.

Official baseline: 40 units, avg 299 s, p95 669 s. Stress test: 38 units.

| method | units | created | completed | waiting | in transit | avg | p95 | max |
|---|---|---|---|---|---|---|---|---|
| nearest | 30 | 971 | 556 | 390 | 25 | 5617 | 11120 | 12166 |
| nearest | 35 | 971 | 724 | 219 | 28 | 2644 | 6958 | 8007 |
| nearest | 38 | 971 | 919 | 20 | 32 | 470 | 1351 | 2727 |
| nearest | 40 | 971 | 961 | 0 | 10 | 299 | 669 | 1753 |
| nearest | 45 | 971 | 961 | 0 | 10 | 246 | 551 | 1263 |
| nearest | 60 | 971 | 963 | 0 | 8 | 178 | 365 | 577 |

## Week 2: nearest-5 lookup (3 km radius, 1000 queries, Redis in Docker on Windows)

| units  | brute force (ms) | redis (ms) |
|---|---|---|
| 40     | 0.011 | 0.74 |
| 1,000  | 0.28  | 0.82 |
| 10,000 | 2.9   | 0.97 |
| 30,000 | 14.8  | 1.5  |

Redis has a fixed cost of ~0.75 ms per call; the scan costs ~0.3 ms per 1,000 units
and worsens beyond 10,000. Crossover is between 1,000 and 10,000 units. At 30,000
units Redis is ~10x faster. Redis agrees with brute force on ~99.5% of queries
(differences are boundary/near-tie cases).