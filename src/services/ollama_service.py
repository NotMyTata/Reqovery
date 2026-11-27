import httpx
import ollama

from PySide6.QtCore import QRunnable, QObject, Signal
from config import OLLAMA_URL


class WorkerSignals(QObject):
    finished = Signal(list)


class OllamaService(QRunnable):

    def __init__(self):
        super().__init__()
        self.signals = WorkerSignals()

    def run(self):
        try:
            response = httpx.get(OLLAMA_URL, timeout=3)

            if response.text.strip() != "Ollama is running":
                self.signals.finished.emit([])
                return

            models = [m.model for m in ollama.list().models]
            self.signals.finished.emit(models)

        except Exception:
            self.signals.finished.emit([])