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
