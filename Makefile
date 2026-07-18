.PHONY: install run

install:
	uv sync --all-extras

lint:
	uv run ruff check .
	uv run ruff format --check .

test:
	uv run pytest .

run:
	uv run fastapi dev src/main.py

typecheck:
	uv run mypy .
