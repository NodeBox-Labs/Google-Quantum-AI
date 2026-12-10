"""
Genetic Algorithm for precision parameter optimization.
Evolves a population of Precision dataclasses to minimize Toffoli count while passing tolerance.
"""
import random
import numpy as np
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "verifiers" / "invsqrt"))
from nr_reference_circuit import Precision, relative_error, build_nr_circuit

TOLERANCE = 5.96e-8
N_P = 10

def evaluate_fitness(prec: Precision, xs: np.ndarray) -> float:
    """Returns a fitness score. Higher is better. Negative infinity if it fails tolerance."""
    try:
        max_err = np.max(relative_error(N_P, prec, xs))
        if max_err > TOLERANCE:
            return float('-inf')
        
        # If it passes, fitness is inversely proportional to Toffoli count
        circuit = build_nr_circuit(N_P, prec=prec, compute_only=True)
        toffolis = circuit.operation_statistics().num_toffoli_like
        return 1.0 / toffolis
    except Exception:
        return float('-inf')

def mutate(prec: Precision) -> Precision:
    """Randomly mutates one parameter by +/- 1."""
    params = [prec.delta_bits, prec.coef_bits, prec.square_bits, prec.product_bits, prec.result_bits]
    idx = random.randint(0, 4)
    change = random.choice([-1, 1])
    params[idx] += change
    
    # Ensure minimums
    params[0] = max(8, params[0])
    params[1] = max(8, params[1])
    params[2] = max(16, params[2])
    params[3] = max(16, params[3])
    params[4] = max(16, params[4])
    
    return Precision(*params)

def run_ga(generations: int = 10, pop_size: int = 20):
    print(f"Starting Genetic Algorithm (Generations: {generations}, Pop: {pop_size})")
    max_x = 3 * (2**N_P - 2)**2
    np.random.seed(42)
    xs = np.random.randint(1, max_x, size=50_000) # Smaller sample for speed
    
    # Initial population
    population = [Precision(13, 17, 28, 28, 28) for _ in range(pop_size)]
    population = [mutate(p) for p in population]
    
    best_prec = Precision(13, 17, 28, 28, 28)
    best_fit = evaluate_fitness(best_prec, xs)
    
    for gen in range(generations):
        scored_pop = [(evaluate_fitness(p, xs), p) for p in population]
        scored_pop.sort(key=lambda x: x[0], reverse=True)
        
        if scored_pop[0][0] > best_fit:
            best_fit = scored_pop[0][0]
            best_prec = scored_pop[0][1]
            print(f"Gen {gen}: New best found! {best_prec} (Toffolis: {int(1/best_fit)})")
            
        # Breed top 50%
        survivors = [p for _, p in scored_pop[:pop_size//2]]
        population = survivors[:]
        while len(population) < pop_size:
            parent = random.choice(survivors)
            population.append(mutate(parent))
            
    print(f"GA Complete. Best Precision: {best_prec}")
    return best_prec

if __name__ == "__main__":
    run_ga(generations=5, pop_size=10)
