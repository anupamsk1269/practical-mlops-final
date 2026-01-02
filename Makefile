setup:
	python3 -m venv .venv
	# Then you'd run 'source .venv/bin/activate' manually
	source .venv/bin/activate
install:
	pip install --upgrade pip &&\
		pip install -r requirements.txt

format:
	black *.py

lint:
	pylint --disable=R,C hello.py

test:
	python -m pytest -vv test_hello.py

all: install lint format test
load-test:
	locust -f locustfile.py --host http://localhost:8080
clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .venv