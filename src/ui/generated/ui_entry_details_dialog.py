# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'entry_details_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPlainTextEdit, QProgressBar,
    QPushButton, QSizePolicy, QSplitter, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_entryDetailsDialog(object):
    def setupUi(self, entryDetailsDialog):
        if not entryDetailsDialog.objectName():
            entryDetailsDialog.setObjectName(u"entryDetailsDialog")
        entryDetailsDialog.resize(800, 492)
        self.verticalLayout = QVBoxLayout(entryDetailsDialog)
        self.verticalLayout.setSpacing(9)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.infoLayout = QHBoxLayout()
        self.infoLayout.setSpacing(9)
        self.infoLayout.setObjectName(u"infoLayout")
        self.infoLayout1 = QVBoxLayout()
        self.infoLayout1.setObjectName(u"infoLayout1")
        self.idField = QHBoxLayout()
        self.idField.setObjectName(u"idField")
        self.idLabel = QLabel(entryDetailsDialog)
        self.idLabel.setObjectName(u"idLabel")

        self.idField.addWidget(self.idLabel)

        self.idLineEdit = QLineEdit(entryDetailsDialog)
        self.idLineEdit.setObjectName(u"idLineEdit")

        self.idField.addWidget(self.idLineEdit)


        self.infoLayout1.addLayout(self.idField)

        self.pathField = QHBoxLayout()
        self.pathField.setObjectName(u"pathField")
        self.pathLabel = QLabel(entryDetailsDialog)
        self.pathLabel.setObjectName(u"pathLabel")

        self.pathField.addWidget(self.pathLabel)

        self.pathLineEdit = QLineEdit(entryDetailsDialog)
        self.pathLineEdit.setObjectName(u"pathLineEdit")

        self.pathField.addWidget(self.pathLineEdit)


        self.infoLayout1.addLayout(self.pathField)

        self.usField = QHBoxLayout()
        self.usField.setObjectName(u"usField")
        self.usLabel = QLabel(entryDetailsDialog)
        self.usLabel.setObjectName(u"usLabel")

        self.usField.addWidget(self.usLabel)

        self.usLineEdit = QLineEdit(entryDetailsDialog)
        self.usLineEdit.setObjectName(u"usLineEdit")

        self.usField.addWidget(self.usLineEdit)


        self.infoLayout1.addLayout(self.usField)


        self.infoLayout.addLayout(self.infoLayout1)

        self.infoLayout2 = QVBoxLayout()
        self.infoLayout2.setObjectName(u"infoLayout2")
        self.dateField = QHBoxLayout()
        self.dateField.setObjectName(u"dateField")
        self.dateLabel = QLabel(entryDetailsDialog)
        self.dateLabel.setObjectName(u"dateLabel")

        self.dateField.addWidget(self.dateLabel)

        self.dateLineEdit = QLineEdit(entryDetailsDialog)
        self.dateLineEdit.setObjectName(u"dateLineEdit")

        self.dateField.addWidget(self.dateLineEdit)


        self.infoLayout2.addLayout(self.dateField)

        self.urlField = QHBoxLayout()
        self.urlField.setObjectName(u"urlField")
        self.urlLabel = QLabel(entryDetailsDialog)
        self.urlLabel.setObjectName(u"urlLabel")

        self.urlField.addWidget(self.urlLabel)

        self.urlLineEdit = QLineEdit(entryDetailsDialog)
        self.urlLineEdit.setObjectName(u"urlLineEdit")

        self.urlField.addWidget(self.urlLineEdit)


        self.infoLayout2.addLayout(self.urlField)

        self.modelField = QHBoxLayout()
        self.modelField.setObjectName(u"modelField")
        self.modelLabel = QLabel(entryDetailsDialog)
        self.modelLabel.setObjectName(u"modelLabel")

        self.modelField.addWidget(self.modelLabel)

        self.modelLineEdit = QLineEdit(entryDetailsDialog)
        self.modelLineEdit.setObjectName(u"modelLineEdit")

        self.modelField.addWidget(self.modelLineEdit)


        self.infoLayout2.addLayout(self.modelField)


        self.infoLayout.addLayout(self.infoLayout2)


        self.verticalLayout.addLayout(self.infoLayout)

        self.progressBar = QProgressBar(entryDetailsDialog)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setValue(24)

        self.verticalLayout.addWidget(self.progressBar)

        self.widget = QWidget(entryDetailsDialog)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.splitter = QSplitter(self.widget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Horizontal)
        self.splitter.setHandleWidth(9)
        self.verticalLayoutWidget_2 = QWidget(self.splitter)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.gusField = QVBoxLayout(self.verticalLayoutWidget_2)
        self.gusField.setObjectName(u"gusField")
        self.gusField.setContentsMargins(0, 0, 0, 0)
        self.gusLabel = QLabel(self.verticalLayoutWidget_2)
        self.gusLabel.setObjectName(u"gusLabel")

        self.gusField.addWidget(self.gusLabel)

        self.gusTableWidget = QTableWidget(self.verticalLayoutWidget_2)
        if (self.gusTableWidget.rowCount() < 1):
            self.gusTableWidget.setRowCount(1)
        __qtablewidgetitem = QTableWidgetItem()
        self.gusTableWidget.setVerticalHeaderItem(0, __qtablewidgetitem)
        self.gusTableWidget.setObjectName(u"gusTableWidget")
        self.gusTableWidget.horizontalHeader().setStretchLastSection(True)

        self.gusField.addWidget(self.gusTableWidget)

        self.exportPushButton = QPushButton(self.verticalLayoutWidget_2)
        self.exportPushButton.setObjectName(u"exportPushButton")

        self.gusField.addWidget(self.exportPushButton)

        self.splitter.addWidget(self.verticalLayoutWidget_2)
        self.verticalLayoutWidget = QWidget(self.splitter)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.logField = QVBoxLayout(self.verticalLayoutWidget)
        self.logField.setObjectName(u"logField")
        self.logField.setContentsMargins(0, 0, 0, 0)
        self.logLabel = QLabel(self.verticalLayoutWidget)
        self.logLabel.setObjectName(u"logLabel")

        self.logField.addWidget(self.logLabel)

        self.logPlainTextEdit = QPlainTextEdit(self.verticalLayoutWidget)
        self.logPlainTextEdit.setObjectName(u"logPlainTextEdit")

        self.logField.addWidget(self.logPlainTextEdit)

        self.splitter.addWidget(self.verticalLayoutWidget)

        self.horizontalLayout_4.addWidget(self.splitter)


        self.verticalLayout.addWidget(self.widget)


        self.retranslateUi(entryDetailsDialog)

        QMetaObject.connectSlotsByName(entryDetailsDialog)
    # setupUi

    def retranslateUi(self, entryDetailsDialog):
        entryDetailsDialog.setWindowTitle(QCoreApplication.translate("entryDetailsDialog", u"Dialog", None))
        self.idLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Entry ID", None))
        self.pathLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Project Path", None))
        self.usLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"User Stories", None))
        self.dateLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Date", None))
        self.urlLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"API URL", None))
        self.modelLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Model", None))
        self.gusLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Generated User Stories", None))
        self.exportPushButton.setText(QCoreApplication.translate("entryDetailsDialog", u"Export to CSV", None))
        self.logLabel.setText(QCoreApplication.translate("entryDetailsDialog", u"Logs", None))
    # retranslateUi

