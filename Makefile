.PHONY: help setup start stop restart logs clean test

help:
	@echo "ERP AI System - Makefile Commands"
	@echo ""
	@echo "setup          - Setup project (copy .env files, install dependencies)"
	@echo "start          - Start all Docker services"
	@echo "stop           - Stop all Docker services"
	@echo "restart        - Restart all Docker services"
	@echo "logs           - Show Docker logs"
	@echo "clean          - Clean up Docker containers and volumes"
	@echo "test           - Run tests"
	@echo "backend        - Run FastAPI backend"
	@echo "install        - Install Python dependencies"

setup:
	@echo "Setting up project..."
	cp -n backend/.env.example backend/.env || true
	cp -n docker/.env.example docker/.env || true
	@echo "✓ Environment files created"
	@echo "Please edit backend/.env and add your GEMINI_API_KEY"

install:
	@echo "Installing Python dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "✓ Dependencies installed"

start:
	@echo "Starting Docker services..."
	cd docker && docker-compose up -d
	@echo "✓ Services started"
	@echo ""
	@echo "Services available at:"
	@echo "  - EMQX Dashboard: http://localhost:18083 (admin/public)"
	@echo "  - Node-RED: http://localhost:1880"
	@echo "  - Grafana: http://localhost:3000 (admin/admin)"
	@echo "  - FastAPI: Run 'make backend' to start"

stop:
	@echo "Stopping Docker services..."
	cd docker && docker-compose stop
	@echo "✓ Services stopped"

restart:
	@echo "Restarting Docker services..."
	cd docker && docker-compose restart
	@echo "✓ Services restarted"

logs:
	cd docker && docker-compose logs -f

clean:
	@echo "Cleaning up..."
	cd docker && docker-compose down -v
	@echo "✓ Cleaned up"

backend:
	@echo "Starting FastAPI backend..."
	cd backend && python -m app.main

test:
	@echo "Running tests..."
	cd backend && pytest tests/
	@echo "✓ Tests completed"

status:
	@echo "Checking service status..."
	cd docker && docker-compose ps
