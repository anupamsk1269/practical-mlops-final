# Variables - Update these with your AWS info
AWS_ID := 372362723027
REGION := us-east-1
REPO_NAME := edge-tpu-service
IMAGE_URI := $(AWS_ID).dkr.ecr.$(REGION).amazonaws.com/$(REPO_NAME)

.PHONY: setup convert build-compiler compile-model push-ecr deploy-aws help

freeze:
	. .venv/bin/activate && pip freeze > requirements.txt

## 1. Setup local virtual environment and install libraries
setup:
	python3 -m venv .venv
	source .venv/bin/activate && pip install tensorflow tensorflow-hub tf-keras flask gunicorn

## 2. Convert TFHub model to TFLite (Mac)
convert:
	. .venv/bin/activate && python3 convert.py

## 3. Build the Docker-based Edge TPU Compiler
build-compiler:
	docker build --platform linux/amd64 -t edgetpu-compiler -f Dockerfile.compiler --no-cache .

## 4. Run the compiler inside Docker to produce the _edgetpu.tflite file
compile-model:
	docker run --rm \
		-v $(shell pwd)/models:/home/edgetpu \
		edgetpu-compiler /usr/bin/edgetpu_compiler mobilenet_v2.tflite

## 5. Authenticate, Tag, and Push the service image to AWS ECR
push-ecr:
	aws ecr get-login-password --region $(REGION) | docker login --username AWS --password-stdin $(AWS_ID).dkr.ecr.$(REGION).amazonaws.com
	docker build --platform linux/amd64 -t $(REPO_NAME) .
	docker tag $(REPO_NAME):latest $(IMAGE_URI):latest
	docker push $(IMAGE_URI):latest

## 6. Show help
help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'