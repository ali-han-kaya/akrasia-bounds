# One-command verification:  make verify
PYTHON ?= python3

.PHONY: verify deps

verify:
	$(PYTHON) verify_manuscript.py
	$(PYTHON) independent_audit.py
	$(PYTHON) akrasia_bounds.py
	$(PYTHON) circularity_analysis.py
	@test -z "$$(git status --porcelain)" || { git status --short; echo "FAILED: regenerated files differ from the committed ones"; exit 1; }
	@echo "All four checks passed; every figure and JSON record is byte-identical."

deps:
	$(PYTHON) -m pip install -r requirements.txt
