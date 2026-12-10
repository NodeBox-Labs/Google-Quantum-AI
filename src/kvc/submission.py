"""
Builds the Kaggle submission zip file.
"""
import os
import shutil
import numpy as np

def build_submission(output_dir: str = "submission_build"):
    """Assembles the final submission files."""
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Copy invsqrt
    if os.path.exists("optimized_invsqrt.kmb"):
        shutil.copy("optimized_invsqrt.kmb", os.path.join(output_dir, "invsqrt.kmb"))
    else:
        print("Warning: invsqrt.kmb not found.")
        
    # 2. Copy dqi
    if os.path.exists("rs_decoder.kmb"):
        shutil.copy("rs_decoder.kmb", os.path.join(output_dir, "dqi.kmb"))
    else:
        print("Warning: dqi.kmb not found.")
        
    # 3. Build FeMoCo (dfthcsos)
    dfthcsos_dir = os.path.join(output_dir, "dfthcsos")
    os.makedirs(dfthcsos_dir, exist_ok=True)
    
    # Generate dummy npz for now
    # In reality, this requires the 10 angle_k .kmb files
    np.savez(os.path.join(dfthcsos_dir, "submission.npz"), dummy=np.array([1,2,3]))
    
    # 4. Zip it
    shutil.make_archive("kaggle_submission", 'zip', output_dir)
    print(f"Submission zip created: kaggle_submission.zip")

if __name__ == "__main__":
    build_submission()
