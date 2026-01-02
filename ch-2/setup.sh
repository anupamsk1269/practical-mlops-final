#!/usr/bin/env bash

echo "🏗️  Starting MLOps Scaffold Build..."

# 1. Create the Virtual Environment
python3 -m venv .venv
source .venv/bin/activate
echo "✅ Virtual Environment Created and Activated"

# 2. Create the standard MLOps files
touch requirements.txt Makefile utils.py cli.py test_utils.py
echo "✅ Project Files Created"

# 3. Add default content to requirements.txt
cat <<EOT > requirements.txt
click
pytest
pylint
EOT

# 4. Add the 'Standard' Makefile
cat <<EOT > Makefile
install:
	pip install --upgrade pip && pip install -r requirements.txt

test:
	python -m pytest -vv test_*.py

lint:
	pylint --disable=R,C utils.py cli.py

all: install lint test
EOT

# 5. Run the install
make install

echo "🚀 Scaffold Complete! Your environment is ready."