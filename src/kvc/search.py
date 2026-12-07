"""Automated search loop for optimizing quantum circuits."""
import csv
import os
import time

def log_experiment(exp_id: str, change: str, score: float, status: str, runtime: float):
    """Logs an experiment result to experiments/log.csv."""
    file_exists = os.path.isfile("experiments/log.csv")
    with open("experiments/log.csv", mode="a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["id", "change", "score", "status", "runtime"])
        writer.writerow([exp_id, change, score, status, runtime])
