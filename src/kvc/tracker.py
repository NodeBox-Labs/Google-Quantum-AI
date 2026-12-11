import csv
def log(benchmark: str, score: float):
    with open("log.csv", "a") as f:
        f.write(f"{benchmark},{score}\n")
