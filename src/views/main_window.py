from PySide6.QtWidgets import QMainWindow, QHeaderView
from ui.generated.ui_main_window import Ui_MainWindow
from views.new_dialog import NewDialog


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

    def setup_ui(self):
        self.setWindowTitle("Reqovery")

        self.ui.tableWidget.setColumnCount(6)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.ui.tableWidget.setHorizontalHeaderLabels([
            "Name",
            "Path",
            "Status",
            "Score",
            "Date",
            "Actions"
        ])

    def setup_connections(self):
        self.ui.addButton.clicked.connect(self.open_new_dialog)

    def open_new_dialog(self):
        dialog = NewDialog(self)
        dialog.setWindowTitle("Add New Entry")

        if dialog.exec():
            data = dialog.get_data()
            print(data)

    def load_data(self):
        print("load test")