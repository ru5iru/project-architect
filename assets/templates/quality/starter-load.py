"""Load starter using only the standard library. Adapt URL, requests and thresholds from the architecture's performance budget.

Run: python starter-load.py http://localhost:5000/items 50 20   (url, total requests, concurrency)
Reports error count and p50/p95 latency. Compare with the budget; never present a local run as production capacity.
"""
import statistics
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

url = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:5000/'
total = int(sys.argv[2]) if len(sys.argv) > 2 else 50
workers = int(sys.argv[3]) if len(sys.argv) > 3 else 10


def hit(_):
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            ok = response.status < 500
    except Exception:
        ok = False
    return ok, time.perf_counter() - start


with ThreadPoolExecutor(workers) as pool:
    results = list(pool.map(hit, range(total)))
times = sorted(t for _, t in results)
errors = sum(1 for ok, _ in results if not ok)
print(f'requests {total}, concurrency {workers}, errors {errors}, p50 {statistics.median(times):.3f}s, p95 {times[int(len(times) * 0.95) - 1]:.3f}s')
sys.exit(1 if errors else 0)
