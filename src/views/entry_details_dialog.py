from PySide6.QtWidgets import QDialog, QTableWidget
from ui.generated.ui_entry_details_dialog import Ui_entryDetailsDialog

GUS_TABLE_COLUMNS = ["ID", "Description"]

class EntryDetailsDialog(QDialog):

  def __init__(self, parent=None):
      super().__init__(parent)

      self.ui = Ui_entryDetailsDialog()
      self.ui.setupUi(self)

      self.setWindowTitle("Entry Details")

      self.setup_ui()

  def setup_ui(self):
     self.ui.idLineEdit.setReadOnly(True)
     self.ui.pathLineEdit.setReadOnly(True)
     self.ui.usLineEdit.setReadOnly(True)
     self.ui.dateLineEdit.setReadOnly(True)
     self.ui.urlLineEdit.setReadOnly(True)
     self.ui.modelLineEdit.setReadOnly(True)

     self.ui.progressBar.setValue(0)

     self.ui.gusTableWidget.setColumnCount(len(GUS_TABLE_COLUMNS))
     self.ui.gusTableWidget.setHorizontalHeaderLabels(GUS_TABLE_COLUMNS)
     self.ui.gusTableWidget.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

  def load_data(self, data):
    self.ui.idLineEdit.setText(data["id"])
    self.ui.pathLineEdit.setText(data["path"])
    self.ui.usLineEdit.setText(data["csv"])
    self.ui.dateLineEdit.setText(data["date"])
    self.ui.urlLineEdit.setText(data["url"])
    self.ui.modelLineEdit.setText(data["model"])

    # load progress

    # load logs

    #
      