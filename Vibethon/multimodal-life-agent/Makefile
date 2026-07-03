.PHONY: help install dev build test clean docker-up docker-down

help:
	@echo "Available commands:"
	@echo "  make install    - Install all dependencies"
	@echo "  make dev        - Run development servers"
	@echo "  make build      - Build production"
	@echo "  make test       - Run tests"
	@echo "  make clean      - Clean build artifacts"
	@echo "  make docker-up  - Start Docker containers"
	@echo "  make docker-down- Stop Docker containers"

install:
	@echo "Installing backend dependencies..."
	cd backend && python -m venv venv && . venv/bin/activate && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

dev:
	@echo "Starting development servers..."
	@make -j 2 dev-backend dev-frontend

dev-backend:
	cd backend && . venv/bin/activate && uvicorn main:app --reload --port 8000

dev-frontend:
	cd frontend && npm run dev

build:
	@echo "Building frontend..."
	cd frontend && npm run build
	@echo "Build complete!"

test:
	@echo "Running backend tests..."
	cd backend && . venv/bin/activate && pytest
	@echo "Running frontend tests..."
	cd frontend && npm test

clean:
	@echo "Cleaning build artifacts..."
	rm -rf backend/__pycache__ backend/*.pyc backend/.pytest_cache
	rm -rf frontend/.next frontend/out
	@echo "Clean complete!"

docker-up:
	docker-compose up -d
	@echo "Docker containers started!"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/docs"

docker-down:
	docker-compose down
	@echo "Docker containers stopped!"

docker-build:
	docker-compose build

docker-logs:
	docker-compose logs -f

migrate:
	cd backend && . venv/bin/activate && alembic upgrade head

create-migration:
	cd backend && . venv/bin/activate && alembic revision --autogenerate -m "$(msg)"