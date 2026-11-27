from PySide6.QtWidgets import QDialog, QTableWidget
from ui.generated.ui_entry_details_dialog import Ui_entryDetailsDialog

class EntryDetailsDialog(QDialog):

  def __init__(self, parent=None):
      super().__init__(parent)

      self.ui = Ui_entryDetailsDialog()
      self.ui.setupUi(self)

      self.setWindowTitle("Entry Details")

      self.setup_ui()

  def setup_ui(self):
     self.ui.pathLineEdit.setReadOnly(True)
     self.ui.usLineEdit.setReadOnly(True)
     self.ui.urlLineEdit.setReadOnly(True)
     self.ui.modelLineEdit.setReadOnly(True)
     
     self.ui.gusTableWidget.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

  def load_data(self, data):
    self.ui.pathLineEdit.setText(data["path"])
    self.ui.usLineEdit.setText(data["csv"])
    self.ui.urlLineEdit.setText(data["url"])
    self.ui.modelLineEdit.setText(data["model"])
      