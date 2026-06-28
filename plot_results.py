import json
import matplotlib.pyplot as plt
import numpy as np

# Load results
with open('results.json', 'r') as f:
    results = json.load(f)

value_sizes = [int(k) for k in results.keys()]
strong_tput = [results[str(k)]['strong_throughput'] for k in value_sizes]
weak_tput = [results[str(k)]['weak_throughput'] for k in value_sizes]
gaps = [results[str(k)]['gap'] for k in value_sizes]
strong_lat = [results[str(k)]['strong_latency'] for k in value_sizes]
weak_lat = [results[str(k)]['weak_latency'] for k in value_sizes]

labels = ['100B', '512B', '1KB', '4KB', '10KB', '51KB', '100KB']
x = np.arange(len(labels))

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('SplitFT Reproduction: Strong vs Weak SQLite Performance\nacross Value Sizes', 
             fontsize=13, fontweight='bold')

# Plot 1: Throughput
axes[0].plot(labels, strong_tput, marker='o', linewidth=2, 
             label='Strong (fsync)', color='#E24B4A')
axes[0].plot(labels, weak_tput, marker='s', linewidth=2, 
             label='Weak (no fsync)', color='#1D9E75')
axes[0].set_xlabel('Value Size')
axes[0].set_ylabel('Throughput (ops/s)')
axes[0].set_title('Throughput vs Value Size')
axes[0].legend()
axes[0].grid(True, alpha=0.3)
axes[0].tick_params(axis='x', rotation=45)

# Plot 2: Performance gap
axes[1].bar(labels, gaps, color='#378ADD', alpha=0.8, edgecolor='white')
axes[1].set_xlabel('Value Size')
axes[1].set_ylabel('Gap Ratio (weak / strong)')
axes[1].set_title('Performance Gap vs Value Size\n(SplitFT motivation weakens as values grow)')
axes[1].grid(True, alpha=0.3, axis='y')
axes[1].tick_params(axis='x', rotation=45)
for i, v in enumerate(gaps):
    axes[1].text(i, v + 0.5, f'{v:.1f}x', ha='center', fontsize=9, fontweight='bold')

# Plot 3: Latency
axes[2].plot(labels, strong_lat, marker='o', linewidth=2, 
             label='Strong (fsync)', color='#E24B4A')
axes[2].plot(labels, weak_lat, marker='s', linewidth=2, 
             label='Weak (no fsync)', color='#1D9E75')
axes[2].set_xlabel('Value Size')
axes[2].set_ylabel('Average Latency (ms)')
axes[2].set_title('Latency vs Value Size')
axes[2].legend()
axes[2].grid(True, alpha=0.3)
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('results_plot.png', dpi=150, bbox_inches='tight')
print("Plot saved to results_plot.png")
