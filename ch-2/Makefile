install:
	pip install --upgrade pip && pip install -r requirements.txt && pip install awsebcli

deploy:
	eb deploy

test:
	python -m pytest -vv test_*.py

lint:
	pylint --disable=R,C,E1120 utils.py cli.py

all: install lint test
container-build:
	docker build -t knapsack-app .

container-run:
	docker run knapsack-app --count 15