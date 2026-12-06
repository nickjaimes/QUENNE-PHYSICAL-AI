.PHONY: setup test lint fmt demo-sim demo-safety docker clean

setup:
	python -m pip install -U pip
	python -m pip install -e ".[sim,dev]"
	pre-commit install

test:
	pytest

lint:
	ruff check src tests
	mypy src

fmt:
	ruff format src tests
	ruff check --fix src tests

demo-sim:
	python -m quenne demo sim

demo-safety:
	python -m quenne demo safety

docker:
	docker compose -f docker/docker-compose.yml build

clean:
	rm -rf build dist *.egg-info .pytest_cache .mypy_cache .ruff_cache .coverage
