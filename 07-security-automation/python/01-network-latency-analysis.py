# Project: Cyber Labs 101
# Reference: PY-001
# Purpose: Network Latency Analysis
# Status: Validation Pending

import argparse
import csv
import math
import statistics
import matplotlib.pyplot as plt


parser = argparse.ArgumentParser(
    description="Analyse network latency measurements."
)
parser.add_argument("csv_file")
parser.add_argument("--output", default="latency.png")
args = parser.parse_args()

latency = []

with open(args.csv_file, newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        value = float(row["latency_ms"])

        if not math.isfinite(value) or value < 0:
            raise ValueError("Invalid latency measurement")

        latency.append(value)

if not latency:
    raise ValueError("No latency measurements found")

average_latency = statistics.mean(latency)

print(f"Measurements: {len(latency)}")
print(f"Average latency: {average_latency:.2f} ms")
print(f"Minimum latency: {min(latency):.2f} ms")
print(f"Maximum latency: {max(latency):.2f} ms")

plt.style.use("dark_background")
plt.figure(figsize=(10, 5))

plt.plot(
    range(1, len(latency) + 1),
    latency,
    color="#00A8FF",
    marker="o",
    label="Response time"
)

plt.axhline(
    average_latency,
    color="#F5A623",
    linestyle="--",
    label="Average latency"
)

plt.title("Cyber Labs 101 | Network Latency Analysis")
plt.xlabel("Successful response sample")
plt.ylabel("Latency (ms)")
plt.grid(alpha=0.2)
plt.legend()
plt.tight_layout()
plt.savefig(args.output, dpi=200)
plt.show()
