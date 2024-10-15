.PHONY: install run test train docker-build docker-run clean

install:
	pip install -r requirements.txt
	python -m spacy download en_core_web_sm

run:
	python run_server.py

cli:
	python main.py

test:
	python -m pytest tests/ -v

train:
	python train_model.py

docker-build:
	docker build -t resume-analyzer .

docker-run:
	docker-compose up

docker-stop:
	docker-compose down

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf logs/
	rm -rf uploads/

help:
	@echo "Available commands:"
	@echo "  install     - Install dependencies"
	@echo "  run         - Run web server"
	@echo "  cli         - Run CLI interface"
	@echo "  test        - Run tests"
	@echo "  train       - Train ML model"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-run  - Run with Docker Compose"
	@echo "  clean       - Clean temporary files"