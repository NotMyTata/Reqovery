from PySide6.QtWidgets import QMainWindow, QDialog, QHeaderView, QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt
from ui.generated.ui_main_window import Ui_MainWindow
from views.new_dialog import NewDialog
from views.entry_details_dialog import EntryDetailsDialog
from workers.project_worker import ProjectWorker

TABLE_COLUMNS = ["ID","Path","Model","Status","Progress","Date"]

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Initialize generated UI
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Setup application
        self.setup_ui()
        self.setup_connections()
        self.load_data()

        self.project_workers = []

    def setup_ui(self):
        self.setWindowTitle("Reqovery")

        self.ui.tableWidget.clear()
        self.ui.tableWidget.setColumnCount(len(TABLE_COLUMNS))
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)

        self.ui.tableWidget.setHorizontalHeaderLabels(TABLE_COLUMNS)

    def setup_connections(self):
        self.ui.addButton.clicked.connect(self.open_new_dialog)
        self.ui.tableWidget.cellClicked.connect(self.open_details_dialog)

    def open_new_dialog(self):
        dialog = NewDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.add_project(dialog.get_data())

    def open_details_dialog(self, row, data):
        data = self.ui.tableWidget.item(row, 0).data(Qt.ItemDataRole.UserRole)
        
        dialog = EntryDetailsDialog(self)
        dialog.load_data(data)
        dialog.exec()

    def load_data(self):
        self.ui.tableWidget.setRowCount(0)

        # item = QTableWidgetItem("Nothing yet...")
        # item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

    def update_project(self, row, progress, message):
        self.ui.tableWidget.item(row, 2).setText(message)
        self.ui.tableWidget.item(row, 3).setText(f"{progress}%")

    def project_finished(self, row, result):
        self.ui.tableWidget.item(row, 2).setText("Completed")
        self.ui.tableWidget.item(row, 3).setText("100%")
        self.ui.tableWidget.item(row, 5).setText("Done")

    def project_failed(self, row, error):
        self.ui.tableWidget.item(row, 2).setText("Failed")
        self.ui.tableWidget.item(row, 5).setText(error)

    def add_project(self, data):
        row = self.ui.tableWidget.rowCount()
        self.ui.tableWidget.insertRow(row)

        # create new entry object then map it to row

        self.ui.tableWidget.setItem(row, 0, QTableWidgetItem(data["id"]))
        self.ui.tableWidget.setItem(row, 1, QTableWidgetItem(data["path"]))
        self.ui.tableWidget.setItem(row, 2, QTableWidgetItem(data["model"]))
        self.ui.tableWidget.setItem(row, 3, QTableWidgetItem("Pending"))
        self.ui.tableWidget.setItem(row, 4, QTableWidgetItem("0%"))
        self.ui.tableWidget.setItem(row, 5, QTableWidgetItem(data["date"]))

        # Store complete project data in the first column
        self.ui.tableWidget.item(row, 0).setData(Qt.ItemDataRole.UserRole, data)

        worker = ProjectWorker(data)

        # worker.progress.connect(lambda progress, message: self.update_project(row, progress, message))
        # worker.succeeded.connect(lambda result: self.project_finished(row, result))
        # worker.failed.connect(lambda error: self.project_failed(row, error))

        self.project_workers.append(worker)
        worker.start()
