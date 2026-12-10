"""
Plots the cost improvements over time using matplotlib.
"""
import csv
import matplotlib.pyplot as plt
import os

def plot_experiments():
    if not os.path.exists("experiments/log.csv"):
        print("No experiment log found.")
        return
        
    timestamps = []
    costs = []
    
    with open("experiments/log.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["status"] == "PASS":
                timestamps.append(row["timestamp"])
                costs.append(float(row["cost"]))
                
    if not costs:
        print("No PASS experiments to plot.")
        return
        
    plt.figure(figsize=(10, 5))
    plt.plot(range(len(costs)), costs, marker='o', linestyle='-', color='b')
    plt.title('Cost Improvement over Experiments')
    plt.xlabel('Experiment Number')
    plt.ylabel('Cost (Qubits * Toffoli Equivalent)')
    plt.grid(True)
    plt.savefig('results/cost_plot.png')
    print("Plot saved to results/cost_plot.png")

if __name__ == "__main__":
    plot_experiments()
