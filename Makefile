PYTHON = venv/Scripts/python.exe

.PHONY: ui run install clean help

# Compile all Qt Designer files
ui:
	$(PYTHON) scripts/compile_ui.py

# Run application
run:
	$(PYTHON) src/main.py

# Install dependencies
install:
	$(PYTHON) -m pip install -r requirements.txt

# Remove generated Python UI files
clean:
	rm -f src/generated/ui_*.py

# Display available commands
help:
	@echo "Available commands:"
	@echo "  make ui       - Compile all .ui files"
	@echo "  make run      - Run application"
	@echo "  make install  - Install dependencies"
	@echo "  make clean    - Remove generated UI files"
	@echo "  make help     - Show this help"