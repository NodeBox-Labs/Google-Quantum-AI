"""
Submits the optimized files to Kaggle using the Kaggle CLI.
"""
import subprocess
import sys
import os

def submit():
    if not os.path.exists("kaggle_submission.zip"):
        print("Error: kaggle_submission.zip not found. Run src/kvc/submission.py first.")
        sys.exit(1)
        
    print("Submitting to Kaggle...")
    # Note: Requires the Kaggle API to be configured
    cmd = [
        "kaggle", "competitions", "submit",
        "-c", "google-verifiable-quantum-circuit-compilation",
        "-f", "kaggle_submission.zip",
        "-m", "Optimized invsqrt and skeleton for DQI/FeMoCo"
    ]
    
    subprocess.run(cmd)

if __name__ == "__main__":
    submit()
