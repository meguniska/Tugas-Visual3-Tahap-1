# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QWidget)

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(800, 600)
        self.actionUsers = QAction(main)
        self.actionUsers.setObjectName(u"actionUsers")
        self.actionKlien = QAction(main)
        self.actionKlien.setObjectName(u"actionKlien")
        self.actionPerkara = QAction(main)
        self.actionPerkara.setObjectName(u"actionPerkara")
        self.actionBiayaPerkara = QAction(main)
        self.actionBiayaPerkara.setObjectName(u"actionBiayaPerkara")
        self.actionPembayaran = QAction(main)
        self.actionPembayaran.setObjectName(u"actionPembayaran")
        self.centralwidget = QWidget(main)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(240, 220, 351, 81))
        main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuHalaman = QMenu(self.menubar)
        self.menuHalaman.setObjectName(u"menuHalaman")
        main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(main)
        self.statusbar.setObjectName(u"statusbar")
        main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman.menuAction())
        self.menuHalaman.addAction(self.actionUsers)
        self.menuHalaman.addAction(self.actionKlien)
        self.menuHalaman.addAction(self.actionPerkara)
        self.menuHalaman.addAction(self.actionBiayaPerkara)
        self.menuHalaman.addAction(self.actionPembayaran)

        self.retranslateUi(main)

        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"main", None))
        self.actionUsers.setText(QCoreApplication.translate("main", u"Users", None))
        self.actionKlien.setText(QCoreApplication.translate("main", u"Klien", None))
        self.actionPerkara.setText(QCoreApplication.translate("main", u"Perkara", None))
        self.actionBiayaPerkara.setText(QCoreApplication.translate("main", u"BiayaPerkara", None))
        self.actionPembayaran.setText(QCoreApplication.translate("main", u"Pembayaran", None))
        self.label.setText(QCoreApplication.translate("main", u"APLIKASI PEMBAYARAN", None))
        self.menuHalaman.setTitle(QCoreApplication.translate("main", u"Halaman", None))
    # retranslateUi

