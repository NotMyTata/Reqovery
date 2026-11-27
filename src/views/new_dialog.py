from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox
from PySide6.QtCore import QThreadPool
from services.ollama_service import OllamaService
from ui.generated.ui_new_dialog import Ui_Dialog
from config import OLLAMA_URL
from datetime import datetime

class NewDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.setWindowTitle("New Entry")

        self.setup_connections()
        self.load_data()

    def setup_connections(self):
        self.ui.pathBrowseButton.clicked.connect(self.browse_folder)
        self.ui.usBrowseButton.clicked.connect(self.browse_csv)

        self.ui.dialogButtonBox.accepted.disconnect()
        self.ui.dialogButtonBox.accepted.connect(self.validate_fields)

    def browse_folder(self):
        folder_path = QFileDialog.getExistingDirectory(
            self,
            "Select Project Folder",
            ""
        )

        if folder_path:
            self.ui.pathLineEdit.setText(folder_path)

    def browse_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select CSV File",
            "",
            "CSV Files (*.csv)"
        )

        if file_path:
            self.ui.usLineEdit.setText(file_path)

    def load_data(self):
        self.load_url()
        self.load_models()

    def load_url(self):
        self.ui.urlLineEdit.setText(OLLAMA_URL)

    def load_models(self):
        self.ui.modelComboBox.setDisabled(True)
        self.ui.modelComboBox.setPlaceholderText("Loading models...")

        self.ollama_service = OllamaService()
        self.ollama_service.signals.finished.connect(self.on_models_loaded)

        QThreadPool.globalInstance().start(self.ollama_service)

    def on_models_loaded(self, models):
        self.ui.modelComboBox.clear()
        self.ui.modelComboBox.addItems(models)
        self.ui.modelComboBox.setDisabled(not bool(models))
        self.ui.modelComboBox.setCurrentIndex(0)

    def validate_fields(self):
        fields = [
            self.ui.pathLineEdit.text().strip(),
            self.ui.usLineEdit.text().strip(),
            self.ui.urlLineEdit.text().strip(),
            self.ui.modelComboBox.currentText().strip()
        ]

        if not all(fields):
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please fill in all required fields."
            )
            return

        self.accept()

    def get_data(self):
        return {
            "id": "ENTRY-1",
            "path": self.ui.pathLineEdit.text().strip(),
            "csv": self.ui.usLineEdit.text().strip(),
            "url": self.ui.urlLineEdit.text().strip(),
            "model": self.ui.modelComboBox.currentText().strip(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
