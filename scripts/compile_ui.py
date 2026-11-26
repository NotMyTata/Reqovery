
from pathlib import Path
import subprocess
import sys

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
UI_DIR = BASE_DIR / "src" / "ui"
OUTPUT_DIR = BASE_DIR / "src" / "ui" / "generated"

# Find pyside6-uic inside the active virtual environment
UIC = Path(sys.executable).parent / "pyside6-uic.exe"

if not UIC.exists():
    raise FileNotFoundError(
        f"Cannot find PySide6 compiler: {UIC}\n"
        "Install PySide6 using: python -m pip install PySide6"
    )

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Compile all UI files, including subdirectories
for ui_file in UI_DIR.rglob("*.ui"):
    relative_path = ui_file.relative_to(UI_DIR)

    output_file = (
        OUTPUT_DIR / relative_path.parent / f"ui_{ui_file.stem}.py"
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            str(UIC),
            str(ui_file),
            "-o",
            str(output_file)
        ],
        check=True
    )

    print(f"Compiled: {ui_file.name} -> {output_file}")

print("\nAll UI files compiled successfully!")
