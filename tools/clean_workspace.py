import shutil
def clean():
    shutil.rmtree("__pycache__", ignore_errors=True)
