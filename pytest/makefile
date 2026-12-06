.PHONY: clean-cache
clean-cache:
	@echo "Cleaning pytest cache..."
	@rm -rf .pytest_cache > /dev/null 2>&1
	@find . -type d -name "__pycache__" -exec rm -rf {} + > /dev/null 2>&1
	@echo "Cache cleaned."

test:
	@uv run -m pytest