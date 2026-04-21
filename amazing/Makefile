# ===============================
# Maze Project Makefile
# ===============================

# Python interpreter (uses the currently active venv if any)
PYTHON = python3

# Dependencies file
REQS = requirements.txt

# Main script
MAIN = a_maze_ing.py
CONFIG = config.txt

# -------------------------------
# Install dependencies
# -------------------------------
install:
	bash auto_venv.sh
# 	@echo "Checking virtual environment..."
# 	@python3 check_venv.py
# 	@if [ $$? -ne 0 ]; then \
# 		echo "Launching auto_venv.sh to create/activate venv..."; \

# 	else \
# 		echo "Virtual environment already active, skipping."; \
# 	fi
# # 	@echo "Installing dependencies..."
# 	$(PYTHON) -m pip install --upgrade pip
# 	$(PYTHON) -m pip install -r $(REQS)

# -------------------------------
# Run the main script
# -------------------------------
run:
	$(PYTHON) $(MAIN) $(CONFIG)

# -------------------------------
# Run in debug mode using pdb
# -------------------------------
debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

# -------------------------------
# Clean temporary files
# -------------------------------
clean:
	rm -rf __pycache__ .mypy_cache venv

# -------------------------------
# Lint using flake8 and mypy
# -------------------------------
lint:
	flake8 . && mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

# Strict lint
lint-strict:
	flake8 . && mypy . --strict