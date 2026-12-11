import shutil
import os

def build():
    os.makedirs("submission", exist_ok=True)
    # Copy optimized files
    print("Submission built.")
