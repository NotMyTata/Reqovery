from PySide6.QtCore import QThread, Signal

from services.ollama_service import OllamaService


class OllamaWorker(QThread):

    models_loaded = Signal(list)
    error_occurred = Signal(str)

    def run(self):
        try:
            models = OllamaService.get_models()
            self.models_loaded.emit(models)

        except Exception as e:
            self.error_occurred.emit(str(e))