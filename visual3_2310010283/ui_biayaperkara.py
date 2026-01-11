# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'biayaperkara.ui'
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

        self.editIdBiaya = QLineEdit(self.groupBox)
        self.editIdBiaya.setObjectName(u"editIdBiaya")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editIdBiaya)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.editIdPerkara = QLineEdit(self.groupBox)
        self.editIdPerkara.setObjectName(u"editIdPerkara")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editIdPerkara)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.editTotalBiaya = QLineEdit(self.groupBox)
        self.editTotalBiaya.setObjectName(u"editTotalBiaya")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTotalBiaya)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.editSisaPembayaran = QLineEdit(self.groupBox)
        self.editSisaPembayaran.setObjectName(u"editSisaPembayaran")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editSisaPembayaran)

        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.editStatusPembayaran = QLineEdit(self.groupBox)
        self.editStatusPembayaran.setObjectName(u"editStatusPembayaran")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editStatusPembayaran)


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

        self.tabelBiayaPerkara = QTableWidget(Form)
        if (self.tabelBiayaPerkara.columnCount() < 5):
            self.tabelBiayaPerkara.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelBiayaPerkara.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelBiayaPerkara.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelBiayaPerkara.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelBiayaPerkara.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelBiayaPerkara.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelBiayaPerkara.setObjectName(u"tabelBiayaPerkara")

        self.verticalLayout.addWidget(self.tabelBiayaPerkara)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Data Biaya Perkara", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Form Data Biaya Perkara", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Biaya:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"ID Perkara:", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Total Biaya:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Sisa Pembayaran:", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Status Pembayaran:", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.editCari.setPlaceholderText(QCoreApplication.translate("Form", u"Cari data...", None))
        ___qtablewidgetitem = self.tabelBiayaPerkara.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Biaya", None));
        ___qtablewidgetitem1 = self.tabelBiayaPerkara.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID Perkara", None));
        ___qtablewidgetitem2 = self.tabelBiayaPerkara.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Total Biaya", None));
        ___qtablewidgetitem3 = self.tabelBiayaPerkara.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Sisa Pembayaran", None));
        ___qtablewidgetitem4 = self.tabelBiayaPerkara.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Status Pembayaran", None));
    # retranslateUi

