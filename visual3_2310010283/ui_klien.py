# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'klien.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(600, 500)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.formLayout = QFormLayout(self.groupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.editIdKlien = QLineEdit(self.groupBox)
        self.editIdKlien.setObjectName(u"editIdKlien")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editIdKlien)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.editNamaKlien = QLineEdit(self.groupBox)
        self.editNamaKlien.setObjectName(u"editNamaKlien")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNamaKlien)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.editNoTelepon = QLineEdit(self.groupBox)
        self.editNoTelepon.setObjectName(u"editNoTelepon")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editNoTelepon)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.editAlamat = QLineEdit(self.groupBox)
        self.editAlamat.setObjectName(u"editAlamat")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editAlamat)


        self.verticalLayout.addWidget(self.groupBox)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.horizontalLayout.addWidget(self.btnSimpan)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.horizontalLayout.addWidget(self.btnUbah)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.horizontalLayout.addWidget(self.btnHapus)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.editCari = QLineEdit(Form)
        self.editCari.setObjectName(u"editCari")

        self.verticalLayout.addWidget(self.editCari)

        self.tabelKlien = QTableWidget(Form)
        if (self.tabelKlien.columnCount() < 4):
            self.tabelKlien.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKlien.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKlien.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelKlien.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelKlien.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabelKlien.setObjectName(u"tabelKlien")

        self.verticalLayout.addWidget(self.tabelKlien)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Data Klien", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Form Data Klien", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Klien:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama Klien:", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"No Telepon:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Alamat:", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.editCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari data...", None))
        ___qtablewidgetitem = self.tabelKlien.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Klien", None));
        ___qtablewidgetitem1 = self.tabelKlien.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Klien", None));
        ___qtablewidgetitem2 = self.tabelKlien.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"No Telepon", None));
        ___qtablewidgetitem3 = self.tabelKlien.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Alamat", None));
    # retranslateUi

