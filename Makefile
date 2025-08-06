# Makefile for KittenTTS project using uv

.PHONY: help setup install run run-dev test clean

# Default target
help:
	@echo "KittenTTS API - Available commands:"
	@echo ""
	@echo "Setup:"
	@echo "  make setup     - Complete project setup (install uv + dependencies + KittenTTS)"
	@echo "  make install   - Install project dependencies"
	@echo ""
	@echo "Development:"
	@echo "  make run       - Run the API server"
	@echo "  make run-dev   - Run the API server with auto-reload"
	@echo "  make test      - Test the API endpoints"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean     - Clean up temporary files"

# Setup
setup:
	@echo "🚀 Setting up KittenTTS project..."
	python setup.py

install:
	@echo "📦 Installing project dependencies..."
	uv sync

# Development
run:
	@echo "🚀 Starting KittenTTS API server..."
	uv run python run_api.py --host 0.0.0.0 --port 8000

run-dev:
	@echo "🚀 Starting KittenTTS API server (development mode)..."
	uv run python run_api.py --reload

test:
	@echo "🧪 Testing API endpoints..."
	@echo "Running simple API test..."
	uv run python test_simple.py

# Maintenance
clean:
	@echo "🧹 Cleaning up temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.wav" -delete

# Quick test of direct TTS
test-tts:
	@echo "🎵 Testing direct TTS generation..."
	uv run python tts.py
