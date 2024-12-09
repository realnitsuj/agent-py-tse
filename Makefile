# Detect OS and set commands accordingly
ifeq ($(OS),Windows_NT)
    PYTHON := .venv\Scripts\python
    PIP := .venv\Scripts\pip
    RM_CMD := rmdir /s /q
else
    PYTHON := .venv/bin/python
    PIP := .venv/bin/pip
    RM_CMD := rm -rf
endif

.PHONY: all test install environment debug

SRC_DIR = src

test: ## Launch pytest
	$(PYTHON) -m pytest -s $(SRC_DIR)/tests/test*

install: ## Install runtime requirements
	$(PIP) install -r requirements.txt

environment: ## Configure venv & dev requirements
	python -m venv .venv
	$(PIP) install -r requirements.dev.txt

clean: ## Remove virtual env
	@echo "> Removing virtual environment"
	-$(RM_CMD) .venv

run: ## Run default mode
	$(PYTHON) $(SRC_DIR)/main.py

debug: ## Run local mode
	$(PYTHON) $(SRC_DIR)/main.py --debug --env local

help: ## Display this help screen
ifeq ($(OS),Windows_NT)
	@findstr /R /C:"^[a-zA-Z_-]*:.*##.*$$" $(MAKEFILE_LIST) | findstr /V "findstr" | for /f "tokens=1,2 delims=:" %%a in ('more') do @echo %%a: %%b
else
	@grep -h -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'
endif