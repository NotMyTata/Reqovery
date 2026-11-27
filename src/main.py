import sys

from PySide6.QtWidgets import QApplication
from views.main_window import MainWindow
from pipelines.scout import scout_project


def main():
    # app = QApplication(sys.argv)

    # app.setStyle("Fusion")

    # window = MainWindow()
    # window.show()

    # sys.exit(app.exec())

    scout_project(
        directory="C:\\Users\\Sasmita\\Documents\\Kuliah\\TA\\lsp",
        model="qwen3.5:4b-q4_K_M",
        output_file=None
    )


if __name__ == "__main__":
    main()