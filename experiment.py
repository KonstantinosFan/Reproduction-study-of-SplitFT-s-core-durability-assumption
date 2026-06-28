import sqlite3
import os
import time
import json

def cleanup(db_path):
    for f in [db_path, db_path+'-wal', db_path+'-shm']:
        if os.path.exists(f):
            os.remove(f)

def run_experiment(value_size, mode, num_ops=1000):
    db_path = f'test_{mode}_{value_size}.db'
    cleanup(db_path)

    conn = sqlite3.connect(db_path)
    conn.execute('PRAGMA journal_mode = WAL')

    if mode == 'strong':
        conn.execute('PRAGMA synchronous = FULL')
    else:
        conn.execute('PRAGMA synchronous = OFF')

    conn.execute('''CREATE TABLE test
                   (key INTEGER PRIMARY KEY,
                    value TEXT)''')
    conn.commit()

    value = 'x' * value_size
    latencies = []

    for i in range(num_ops):
        start = time.time()
        conn.execute(
            'INSERT OR REPLACE INTO test VALUES (?, ?)',
            (i, value)
        )
        conn.commit()
        latencies.append(time.time() - start)

    throughput = num_ops / sum(latencies)
    avg_latency = sum(latencies) / len(latencies) * 1000

    conn.close()
    cleanup(db_path)

    return throughput, avg_latency

value_sizes = [100, 512, 1024, 4096, 10240, 51200, 102400]
results = {}

print("SplitFT Reproduction Experiment")
print("================================")
print("Testing strong vs weak SQLite performance across value sizes")
print()

for size in value_sizes:
    print(f"Testing value size: {size}B ...")
    strong_tput, strong_lat = run_experiment(size, 'strong')
    weak_tput, weak_lat = run_experiment(size, 'weak')
    gap = weak_tput / strong_tput

    results[size] = {
        'strong_throughput': round(strong_tput, 2),
        'weak_throughput': round(weak_tput, 2),
        'strong_latency': round(strong_lat, 4),
        'weak_latency': round(weak_lat, 4),
        'gap': round(gap, 2)
    }

    print(f"  Strong: {strong_tput:.1f} ops/s | latency: {strong_lat:.2f} ms")
    print(f"  Weak:   {weak_tput:.1f} ops/s | latency: {weak_lat:.2f} ms")
    print(f"  Gap:    {gap:.1f}x")
    print()

with open('results.json', 'w') as f:
    json.dump(results, f, indent=2)

print("Done. Results saved to results.json")
