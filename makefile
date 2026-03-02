.PHONY: install run test health check-all

PORT = 8080
HOST = 0.0.0.0

install:
	@echo "Installing required dependencies from requirements.txt..."
	pip install -r requirements.txt

run:
	@echo "Launching FastAPI server..."
	uvicorn src.main:app --host $(HOST) --port $(PORT)

test:
	@echo "Running unit tests..."
	pytest -v

health:
	@echo "Checking application status..."
	curl -i http://localhost:$(PORT)/health

check-all: install test
	@echo "All checks passed successfully!"
