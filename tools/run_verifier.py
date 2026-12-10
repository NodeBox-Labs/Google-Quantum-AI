"""
Wrapper script to run the official verifier and save the output to results/.
"""
import subprocess
import json
import os
import sys

def run_and_capture(benchmark: str, circuit_file: str):
    print(f"Running verifier for {benchmark} on {circuit_file}...")
    
    # Determine verifier path
    verifier_path = f"verifiers/{benchmark}/verify_submission_{benchmark}.py"
    if benchmark == "dfthcsos":
        verifier_path = "verifiers/dfthcsos/verify.py"
        
    cmd = [sys.executable, verifier_path, circuit_file, "--max-workers", "4"]
    
    # Run and capture stdout
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    os.makedirs("results", exist_ok=True)
    out_file = f"results/{benchmark}_result.json"
    
    try:
        # The verifier prints JSON to stdout
        data = json.loads(result.stdout)
        with open(out_file, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Success! Status: {data.get('status')}, Score: {data.get('score')}")
        print(f"Saved to {out_file}")
    except json.JSONDecodeError:
        print("Error: Could not parse verifier output as JSON.")
        print("Output was:")
        print(result.stdout)
        print(result.stderr)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python tools/run_verifier.py <benchmark> <circuit_file>")
        sys.exit(1)
    run_and_capture(sys.argv[1], sys.argv[2])
