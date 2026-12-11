import csv
import os
import datetime

def log_experiment(benchmark: str, score: float, status: str):
    os.makedirs("experiments", exist_ok=True)
    with open("experiments/log.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.datetime.now(), benchmark, score, status])
