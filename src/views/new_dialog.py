
from PySide6.QtWidgets import QDialog, QFileDialog
from ui.generated.ui_new_dialog import Ui_Dialog
from workers.ollama_worker import OllamaWorker
from config import OLLAMA_URL

class NewDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # self.setup_ui()
        self.setup_connections()
        self.load_data()

    # def setup_ui(self):
    #     self.ui.dialogButtonBox

    def setup_connections(self):
        self.ui.pathBrowseButton.clicked.connect(self.browse_folder)
        self.ui.usBrowseButton.clicked.connect(self.browse_csv)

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
        self.ui.modelComboBox.clear()
        self.ui.modelComboBox.setDisabled(True)

        self.ui.modelComboBox.setEditable(True)
        self.ui.modelComboBox.setEditText("Loading models...")
        self.ui.modelComboBox.lineEdit().setReadOnly(True)

        self.ollama_worker = OllamaWorker()

        self.ollama_worker.models_loaded.connect(
            self.on_models_loaded
        )

        self.ollama_worker.error_occurred.connect(
            self.on_models_error
        )

        self.ollama_worker.start()


    def on_models_loaded(self, models):
        self.ui.modelComboBox.clear()

        if not models:
            self.ui.modelComboBox.setEditText("No models available")
            self.ui.modelComboBox.setDisabled(True)
            return

        self.ui.modelComboBox.setEditable(False)
        self.ui.modelComboBox.setDisabled(False)
        self.ui.modelComboBox.addItems(models)


    def on_models_error(self, error):
        self.ui.modelComboBox.setEditText("Ollama unavailable")
        self.ui.modelComboBox.setDisabled(True)

        print(f"Ollama error: {error}")

    
