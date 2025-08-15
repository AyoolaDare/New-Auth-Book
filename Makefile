.PHONY: install run test lint format migrate seed docker-up docker-down

install:
	pip install -r requirements.txt
	-pre-commit install

run:
	flask run --host=0.0.0.0 --port=5000

test:
	PYTHONPATH=. pytest tests/ -v --cov=app

lint:
	ruff check app/ tests/
	black --check app/ tests/

format:
	black app/ tests/
	ruff check --fix app/ tests/

migrate:
	flask db upgrade

seed:
	python scripts/seed_database.py

docker-up:
	docker-compose up --build

docker-down:
	docker-compose down -v
