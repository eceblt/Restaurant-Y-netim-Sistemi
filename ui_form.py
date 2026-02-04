# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

class Ui_anaPencere(object):
    def setupUi(self, anaPencere):
        if not anaPencere.objectName():
            anaPencere.setObjectName(u"anaPencere")
        anaPencere.resize(1229, 612)
        self.gridLayoutWidget = QWidget(anaPencere)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(40, 160, 271, 281))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.label_7 = QLabel(self.gridLayoutWidget)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 5, 0, 1, 1)

        self.lineEdit_kizartma = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_kizartma.setObjectName(u"lineEdit_kizartma")

        self.gridLayout.addWidget(self.lineEdit_kizartma, 1, 1, 1, 1)

        self.lineEdit_cheeseBurger = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_cheeseBurger.setObjectName(u"lineEdit_cheeseBurger")

        self.gridLayout.addWidget(self.lineEdit_cheeseBurger, 5, 1, 1, 1)

        self.lineEdit_pizza = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_pizza.setObjectName(u"lineEdit_pizza")

        self.gridLayout.addWidget(self.lineEdit_pizza, 4, 1, 1, 1)

        self.lineEdit_burger = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_burger.setObjectName(u"lineEdit_burger")

        self.gridLayout.addWidget(self.lineEdit_burger, 3, 1, 1, 1)

        self.lineEdit_ogleYemegi = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_ogleYemegi.setObjectName(u"lineEdit_ogleYemegi")

        self.gridLayout.addWidget(self.lineEdit_ogleYemegi, 2, 1, 1, 1)

        self.label_2 = QLabel(self.gridLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label_1 = QLabel(self.gridLayoutWidget)
        self.label_1.setObjectName(u"label_1")

        self.gridLayout.addWidget(self.label_1, 0, 0, 1, 1)

        self.label_6 = QLabel(self.gridLayoutWidget)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 3, 0, 1, 1)

        self.lineEdit_siparisNo = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_siparisNo.setObjectName(u"lineEdit_siparisNo")

        self.gridLayout.addWidget(self.lineEdit_siparisNo, 0, 1, 1, 1)

        self.label_3 = QLabel(self.gridLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_4 = QLabel(self.gridLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 4, 0, 1, 1)

        self.label_5 = QLabel(self.gridLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 6, 0, 1, 1)

        self.lineEdit_icecekler = QLineEdit(self.gridLayoutWidget)
        self.lineEdit_icecekler.setObjectName(u"lineEdit_icecekler")

        self.gridLayout.addWidget(self.lineEdit_icecekler, 6, 1, 1, 1)

        self.gridLayoutWidget_2 = QWidget(anaPencere)
        self.gridLayoutWidget_2.setObjectName(u"gridLayoutWidget_2")
        self.gridLayoutWidget_2.setGeometry(QRect(330, 200, 251, 171))
        self.gridLayout_2 = QGridLayout(self.gridLayoutWidget_2)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_9 = QLabel(self.gridLayoutWidget_2)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_2.addWidget(self.label_9, 1, 0, 1, 1)

        self.lineEdit_18KDV = QLineEdit(self.gridLayoutWidget_2)
        self.lineEdit_18KDV.setObjectName(u"lineEdit_18KDV")

        self.gridLayout_2.addWidget(self.lineEdit_18KDV, 2, 1, 1, 1)

        self.label_11 = QLabel(self.gridLayoutWidget_2)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout_2.addWidget(self.label_11, 3, 0, 1, 1)

        self.lineEdit_fiyat = QLineEdit(self.gridLayoutWidget_2)
        self.lineEdit_fiyat.setObjectName(u"lineEdit_fiyat")

        self.gridLayout_2.addWidget(self.lineEdit_fiyat, 0, 1, 1, 1)

        self.label_10 = QLabel(self.gridLayoutWidget_2)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout_2.addWidget(self.label_10, 2, 0, 1, 1)

        self.lineEdit_araToplam = QLineEdit(self.gridLayoutWidget_2)
        self.lineEdit_araToplam.setObjectName(u"lineEdit_araToplam")

        self.gridLayout_2.addWidget(self.lineEdit_araToplam, 3, 1, 1, 1)

        self.label_8 = QLabel(self.gridLayoutWidget_2)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout_2.addWidget(self.label_8, 0, 0, 1, 1)

        self.lineEdit_servisHizmeti = QLineEdit(self.gridLayoutWidget_2)
        self.lineEdit_servisHizmeti.setObjectName(u"lineEdit_servisHizmeti")

        self.gridLayout_2.addWidget(self.lineEdit_servisHizmeti, 1, 1, 1, 1)

        self.label_12 = QLabel(self.gridLayoutWidget_2)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout_2.addWidget(self.label_12, 4, 0, 1, 1)

        self.lineEdit_toplam = QLineEdit(self.gridLayoutWidget_2)
        self.lineEdit_toplam.setObjectName(u"lineEdit_toplam")

        self.gridLayout_2.addWidget(self.lineEdit_toplam, 4, 1, 1, 1)

        self.pushButton_fiyatlar = QPushButton(anaPencere)
        self.pushButton_fiyatlar.setObjectName(u"pushButton_fiyatlar")
        self.pushButton_fiyatlar.setGeometry(QRect(20, 510, 121, 51))
        self.pushButton__toplam = QPushButton(anaPencere)
        self.pushButton__toplam.setObjectName(u"pushButton__toplam")
        self.pushButton__toplam.setGeometry(QRect(160, 510, 141, 51))
        self.pushButton_sifirlama = QPushButton(anaPencere)
        self.pushButton_sifirlama.setObjectName(u"pushButton_sifirlama")
        self.pushButton_sifirlama.setGeometry(QRect(340, 510, 111, 51))
        self.pushButton_cikis = QPushButton(anaPencere)
        self.pushButton_cikis.setObjectName(u"pushButton_cikis")
        self.pushButton_cikis.setGeometry(QRect(480, 510, 131, 51))
        self.label = QLabel(anaPencere)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(410, 10, 311, 41))
        font = QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_tarih = QLabel(anaPencere)
        self.label_tarih.setObjectName(u"label_tarih")
        self.label_tarih.setGeometry(QRect(450, 60, 211, 20))
        font1 = QFont()
        font1.setPointSize(12)
        self.label_tarih.setFont(font1)
        self.label_tarih.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gridLayoutWidget_4 = QWidget(anaPencere)
        self.gridLayoutWidget_4.setObjectName(u"gridLayoutWidget_4")
        self.gridLayoutWidget_4.setGeometry(QRect(720, 160, 345, 321))
        self.gridLayout_5 = QGridLayout(self.gridLayoutWidget_4)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_5.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.pushButton_0 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_0.setObjectName(u"pushButton_0")

        self.gridLayout_3.addWidget(self.pushButton_0, 4, 0, 1, 1)

        self.pushButton_9 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_9.setObjectName(u"pushButton_9")

        self.gridLayout_3.addWidget(self.pushButton_9, 1, 2, 1, 1)

        self.pushButton_carp = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_carp.setObjectName(u"pushButton_carp")

        self.gridLayout_3.addWidget(self.pushButton_carp, 3, 3, 1, 1)

        self.pushButton_bol = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_bol.setObjectName(u"pushButton_bol")

        self.gridLayout_3.addWidget(self.pushButton_bol, 4, 3, 1, 1)

        self.pushButton_5 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.gridLayout_3.addWidget(self.pushButton_5, 2, 1, 1, 1)

        self.pushButton_hesapla = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_hesapla.setObjectName(u"pushButton_hesapla")

        self.gridLayout_3.addWidget(self.pushButton_hesapla, 6, 0, 1, 4)

        self.pushButton_6 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_6.setObjectName(u"pushButton_6")

        self.gridLayout_3.addWidget(self.pushButton_6, 2, 2, 1, 1)

        self.pushButton_4 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.gridLayout_3.addWidget(self.pushButton_4, 2, 0, 1, 1)

        self.pushButton_topla = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_topla.setObjectName(u"pushButton_topla")

        self.gridLayout_3.addWidget(self.pushButton_topla, 1, 3, 1, 1)

        self.pushButton_3 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.gridLayout_3.addWidget(self.pushButton_3, 3, 2, 1, 1)

        self.pushButton_cikart = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_cikart.setObjectName(u"pushButton_cikart")

        self.gridLayout_3.addWidget(self.pushButton_cikart, 2, 3, 1, 1)

        self.pushButton_2 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.gridLayout_3.addWidget(self.pushButton_2, 3, 1, 1, 1)

        self.pushButton_c = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_c.setObjectName(u"pushButton_c")

        self.gridLayout_3.addWidget(self.pushButton_c, 4, 1, 1, 1)

        self.pushButton_1 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_1.setObjectName(u"pushButton_1")

        self.gridLayout_3.addWidget(self.pushButton_1, 3, 0, 1, 1)

        self.pushButton_nokta = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_nokta.setObjectName(u"pushButton_nokta")

        self.gridLayout_3.addWidget(self.pushButton_nokta, 4, 2, 1, 1)

        self.pushButton_7 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_7.setObjectName(u"pushButton_7")

        self.gridLayout_3.addWidget(self.pushButton_7, 1, 0, 1, 1)

        self.pushButton_10 = QPushButton(self.gridLayoutWidget_4)
        self.pushButton_10.setObjectName(u"pushButton_10")

        self.gridLayout_3.addWidget(self.pushButton_10, 1, 1, 1, 1)


        self.gridLayout_5.addLayout(self.gridLayout_3, 2, 0, 1, 1)

        self.label_sonuc = QLabel(self.gridLayoutWidget_4)
        self.label_sonuc.setObjectName(u"label_sonuc")
        self.label_sonuc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_5.addWidget(self.label_sonuc, 1, 0, 1, 1)

        self.label_saatBilgisi = QLabel(anaPencere)
        self.label_saatBilgisi.setObjectName(u"label_saatBilgisi")
        self.label_saatBilgisi.setGeometry(QRect(460, 60, 181, 20))
        self.label_saatBilgisi.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.retranslateUi(anaPencere)

        QMetaObject.connectSlotsByName(anaPencere)
    # setupUi

    def retranslateUi(self, anaPencere):
        anaPencere.setWindowTitle(QCoreApplication.translate("anaPencere", u"anaPencere", None))
        self.label_7.setText(QCoreApplication.translate("anaPencere", u"Cheese burger", None))
        self.label_2.setText(QCoreApplication.translate("anaPencere", u"K\u0131zartma", None))
        self.label_1.setText(QCoreApplication.translate("anaPencere", u"Sipari\u015f No.", None))
        self.label_6.setText(QCoreApplication.translate("anaPencere", u"Burger", None))
        self.label_3.setText(QCoreApplication.translate("anaPencere", u"\u00d6\u011fle Yeme\u011fi", None))
        self.label_4.setText(QCoreApplication.translate("anaPencere", u"Pizza", None))
        self.label_5.setText(QCoreApplication.translate("anaPencere", u"\u0130\u00e7ecekler", None))
        self.label_9.setText(QCoreApplication.translate("anaPencere", u"Servis Hizmeti", None))
        self.label_11.setText(QCoreApplication.translate("anaPencere", u"Ara Toplam", None))
        self.label_10.setText(QCoreApplication.translate("anaPencere", u"% 18 KDV", None))
        self.label_8.setText(QCoreApplication.translate("anaPencere", u"Fiyat", None))
        self.label_12.setText(QCoreApplication.translate("anaPencere", u"Toplam", None))
        self.pushButton_fiyatlar.setText(QCoreApplication.translate("anaPencere", u"F\u0130YATLAR", None))
        self.pushButton__toplam.setText(QCoreApplication.translate("anaPencere", u"TOPLAM", None))
        self.pushButton_sifirlama.setText(QCoreApplication.translate("anaPencere", u"SIFIRLAMA", None))
        self.pushButton_cikis.setText(QCoreApplication.translate("anaPencere", u"\u00c7IKI\u015e", None))
        self.label.setText(QCoreApplication.translate("anaPencere", u"Restaurant Y\u00f6netim Sistemi", None))
        self.label_tarih.setText("")
        self.pushButton_0.setText(QCoreApplication.translate("anaPencere", u"0", None))
        self.pushButton_9.setText(QCoreApplication.translate("anaPencere", u"9", None))
        self.pushButton_carp.setText(QCoreApplication.translate("anaPencere", u"*", None))
        self.pushButton_bol.setText(QCoreApplication.translate("anaPencere", u"/", None))
        self.pushButton_5.setText(QCoreApplication.translate("anaPencere", u"5", None))
        self.pushButton_hesapla.setText(QCoreApplication.translate("anaPencere", u"=", None))
        self.pushButton_6.setText(QCoreApplication.translate("anaPencere", u"6", None))
        self.pushButton_4.setText(QCoreApplication.translate("anaPencere", u"4", None))
        self.pushButton_topla.setText(QCoreApplication.translate("anaPencere", u"+", None))
        self.pushButton_3.setText(QCoreApplication.translate("anaPencere", u"3", None))
        self.pushButton_cikart.setText(QCoreApplication.translate("anaPencere", u"-", None))
        self.pushButton_2.setText(QCoreApplication.translate("anaPencere", u"2", None))
        self.pushButton_c.setText(QCoreApplication.translate("anaPencere", u"c", None))
        self.pushButton_1.setText(QCoreApplication.translate("anaPencere", u"1", None))
        self.pushButton_nokta.setText(QCoreApplication.translate("anaPencere", u".", None))
        self.pushButton_7.setText(QCoreApplication.translate("anaPencere", u"7", None))
        self.pushButton_10.setText(QCoreApplication.translate("anaPencere", u"8", None))
        self.label_sonuc.setText("")
        self.label_saatBilgisi.setText(QCoreApplication.translate("anaPencere", u"TextLabel", None))
    # retranslateUi

