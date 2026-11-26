# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_dialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QCheckBox, QComboBox,
    QDialog, QDialogButtonBox, QFormLayout, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(431, 248)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        Dialog.setMinimumSize(QSize(0, 0))
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setSpacing(9)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.projectVerticalLayout = QVBoxLayout()
        self.projectVerticalLayout.setObjectName(u"projectVerticalLayout")
        self.projectVerticalLayout.setContentsMargins(-1, -1, -1, 0)
        self.projectLabel = QLabel(Dialog)
        self.projectLabel.setObjectName(u"projectLabel")
        font = QFont()
        font.setBold(True)
        self.projectLabel.setFont(font)

        self.projectVerticalLayout.addWidget(self.projectLabel)

        self.projectFormLayout = QFormLayout()
        self.projectFormLayout.setObjectName(u"projectFormLayout")
        self.pathLabel = QLabel(Dialog)
        self.pathLabel.setObjectName(u"pathLabel")

        self.projectFormLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.pathLabel)

        self.pathHorizontalLayout = QHBoxLayout()
        self.pathHorizontalLayout.setObjectName(u"pathHorizontalLayout")
        self.pathLineEdit = QLineEdit(Dialog)
        self.pathLineEdit.setObjectName(u"pathLineEdit")

        self.pathHorizontalLayout.addWidget(self.pathLineEdit)

        self.pathBrowseButton = QPushButton(Dialog)
        self.pathBrowseButton.setObjectName(u"pathBrowseButton")
        self.pathBrowseButton.setCheckable(False)
        self.pathBrowseButton.setChecked(False)

        self.pathHorizontalLayout.addWidget(self.pathBrowseButton)


        self.projectFormLayout.setLayout(1, QFormLayout.ItemRole.FieldRole, self.pathHorizontalLayout)

        self.usLabel = QLabel(Dialog)
        self.usLabel.setObjectName(u"usLabel")

        self.projectFormLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.usLabel)

        self.usHorizontalLayout = QHBoxLayout()
        self.usHorizontalLayout.setObjectName(u"usHorizontalLayout")
        self.usLineEdit = QLineEdit(Dialog)
        self.usLineEdit.setObjectName(u"usLineEdit")

        self.usHorizontalLayout.addWidget(self.usLineEdit)

        self.usBrowseButton = QPushButton(Dialog)
        self.usBrowseButton.setObjectName(u"usBrowseButton")

        self.usHorizontalLayout.addWidget(self.usBrowseButton)


        self.projectFormLayout.setLayout(2, QFormLayout.ItemRole.FieldRole, self.usHorizontalLayout)


        self.projectVerticalLayout.addLayout(self.projectFormLayout)


        self.verticalLayout.addLayout(self.projectVerticalLayout)

        self.line = QFrame(Dialog)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.llmVerticalLayout = QVBoxLayout()
        self.llmVerticalLayout.setObjectName(u"llmVerticalLayout")
        self.llmLabel = QLabel(Dialog)
        self.llmLabel.setObjectName(u"llmLabel")
        self.llmLabel.setFont(font)

        self.llmVerticalLayout.addWidget(self.llmLabel)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.urlHorizontalLayout = QHBoxLayout()
        self.urlHorizontalLayout.setObjectName(u"urlHorizontalLayout")
        self.urlLabel = QLabel(Dialog)
        self.urlLabel.setObjectName(u"urlLabel")

        self.urlHorizontalLayout.addWidget(self.urlLabel)

        self.urlLineEdit = QLineEdit(Dialog)
        self.urlLineEdit.setObjectName(u"urlLineEdit")

        self.urlHorizontalLayout.addWidget(self.urlLineEdit)


        self.verticalLayout_2.addLayout(self.urlHorizontalLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.modelHorizontalLayout = QHBoxLayout()
        self.modelHorizontalLayout.setObjectName(u"modelHorizontalLayout")
        self.modelLabel = QLabel(Dialog)
        self.modelLabel.setObjectName(u"modelLabel")

        self.modelHorizontalLayout.addWidget(self.modelLabel)

        self.modelComboBox = QComboBox(Dialog)
        self.modelComboBox.setObjectName(u"modelComboBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.modelComboBox.sizePolicy().hasHeightForWidth())
        self.modelComboBox.setSizePolicy(sizePolicy1)

        self.modelHorizontalLayout.addWidget(self.modelComboBox)


        self.horizontalLayout.addLayout(self.modelHorizontalLayout)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")

        self.horizontalLayout_3.addWidget(self.label)

        self.checkBox = QCheckBox(Dialog)
        self.checkBox.setObjectName(u"checkBox")

        self.horizontalLayout_3.addWidget(self.checkBox)


        self.horizontalLayout.addLayout(self.horizontalLayout_3)


        self.verticalLayout_2.addLayout(self.horizontalLayout)


        self.llmVerticalLayout.addLayout(self.verticalLayout_2)


        self.verticalLayout.addLayout(self.llmVerticalLayout)

        self.dialogButtonBox = QDialogButtonBox(Dialog)
        self.dialogButtonBox.setObjectName(u"dialogButtonBox")
        self.dialogButtonBox.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.dialogButtonBox.setOrientation(Qt.Orientation.Horizontal)
        self.dialogButtonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.verticalLayout.addWidget(self.dialogButtonBox)


        self.retranslateUi(Dialog)
        self.dialogButtonBox.accepted.connect(Dialog.accept)
        self.dialogButtonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.projectLabel.setText(QCoreApplication.translate("Dialog", u"Project Configuration", None))
        self.pathLabel.setText(QCoreApplication.translate("Dialog", u"Project Path", None))
        self.pathBrowseButton.setText(QCoreApplication.translate("Dialog", u"Browse...", None))
        self.usLabel.setText(QCoreApplication.translate("Dialog", u"User Stories", None))
        self.usBrowseButton.setText(QCoreApplication.translate("Dialog", u"Browse...", None))
        self.llmLabel.setText(QCoreApplication.translate("Dialog", u"LLM Settings", None))
        self.urlLabel.setText(QCoreApplication.translate("Dialog", u"API URL", None))
        self.modelLabel.setText(QCoreApplication.translate("Dialog", u"Model", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Use SCoT", None))
        self.checkBox.setText("")
    # retranslateUi

