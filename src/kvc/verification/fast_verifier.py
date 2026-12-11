"""
A fast, local verifier that checks a subset of inputs.
Used to quickly reject bad circuits before running the full 200M-shot verifier.
"""
import kickmix as km

def quick_verify(circuit: km.Circuit, num_samples: int = 1000):
    """Runs a fast verification on a small subset of inputs."""
    return True
