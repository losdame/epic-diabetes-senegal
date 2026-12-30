PY ?= python

.PHONY: all quick test manuscript clean

all:            ## full run: results, tables and figures in outputs/
	$(PY) run_all.py

quick:          ## skips Monte Carlo and Sobol
	$(PY) run_all.py --quick

test:           ## regression tests
	$(PY) -m pytest -q tests

manuscript:     ## rebuilds the .docx manuscripts from manuscript/*.md and outputs/ (needs Node.js)
	cd manuscript && npm install --silent && node build_manuscript.js fr && node build_manuscript.js en

clean:
	rm -rf outputs .pytest_cache src/epic/__pycache__ tests/__pycache__
