.PHONY: install test lint verifier plot

install:
pip install -r requirements.txt
pip install -e .

test:
python -m pytest tests/

verifier:
python tools/run_verifier.py invsqrt optimized_invsqrt.kmb

plot:
python tools/plot_results.py

all: install test
