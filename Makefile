.PHONY: install run clean help

help:
	@echo "Available commands:"
	@echo "  make install  - Install dependencies using UV"
	@echo "  make run      - Run the research system"
	@echo "  make clean    - Remove cache and temporary files"

install:
	uv pip install -r requirements.txt

sync:
	uv sync

run:
	uv run python deep_research.py

clean:
	rm -rf __pycache__ .uv *.pyc
	find . -type d -name "__pycache__" -exec rm -rf {} +
