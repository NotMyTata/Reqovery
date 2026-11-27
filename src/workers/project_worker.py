from PySide6.QtCore import QThread, Signal

from services.project_service import create_project


class ProjectWorker(QThread):

    progress = Signal(int, str)
    succeeded = Signal(object)
    failed = Signal(str)

    def __init__(self, data):
        super().__init__()
        self.data = data

    def run(self):
        try:
            result = create_project(
                self.data,
                report_progress=self.progress.emit
            )
            self.succeeded.emit(result)

        except Exception as e:
            self.failed.emit(str(e))