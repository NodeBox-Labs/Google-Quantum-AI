"""
Experiment tracker for logging optimization attempts.
"""
import csv
import os
import datetime

LOG_FILE = "experiments/log.csv"

def log_experiment(benchmark: str, commit_hash: str, cost: float, status: str, notes: str):
    """Logs a new experiment result."""
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    
    file_exists = os.path.isfile(LOG_FILE)
    
    with open(LOG_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "benchmark", "commit", "cost", "status", "notes"])
            
        now = datetime.datetime.now().isoformat()
        writer.writerow([now, benchmark, commit_hash, cost, status, notes])

def print_summary():
    """Prints a summary of all experiments."""
    if not os.path.isfile(LOG_FILE):
        print("No experiments found.")
        return
        
    with open(LOG_FILE, mode="r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    print(f"Total experiments: {len(rows)}")
    for row in rows[-5:]: # Print last 5
        print(f"[{row['timestamp']}] {row['benchmark']} | Cost: {row['cost']} | {row['status']} | {row['notes']}")
