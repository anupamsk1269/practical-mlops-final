install:
	pip install -r requirements.txt

convert:
	python3 convert_roberta.py

build:
	docker build -t roberta-onnx-service .

run:
	docker run -p 8080:8080 roberta-onnx-service