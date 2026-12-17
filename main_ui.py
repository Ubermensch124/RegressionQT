from PyQt5 import uic
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import (QApplication, QFileDialog, QTableWidgetItem)
import os
import csv
from datetime import datetime
from datetime import timedelta
import regression
import numpy as np
import sys
import pyqtgraph as pg
from pyqtgraph import PlotWidget


def get_csv_first():
    file_name, _ = QFileDialog.getOpenFileName(window, '', 'Choose file', 'CSV files (*.csv)')
    if len(file_name) > 0:
        form.lineEdit.setText(file_name)


def get_csv_second():
    file_name, _ = QFileDialog.getOpenFileName(window, '', 'Choose file', 'CSV files (*.csv)')
    if len(file_name) > 0:
        form.lineEdit_2.setText(file_name)


def correct_answers():
    window.statusBar().showMessage('')
    if form.lineEdit.displayText() == '' or form.lineEdit_2.displayText() == '':
        window.statusBar().showMessage('Вы не указали файл с данными! Попробуйте снова')
    else:
        filename_first = os.path.abspath(form.lineEdit.displayText())
        filename_second = os.path.abspath(form.lineEdit_2.displayText())
        if os.path.exists(filename_first) and os.path.exists(filename_second):
            date_from = form.dateEdit.date().toPyDate()
            date_to = form.dateEdit_2.date().toPyDate()
            mat = regression.main_f(filename_first, filename_second, date_from, date_to)
            draw_table(matrix=mat)
        else:
            window.statusBar().showMessage('Вы неправильно указали путь к файлу! Попробуйте снова')




def change_second_date():
    form.dateEdit_2.setDateRange(form.dateEdit.date(), future_date)


def draw_table(matrix):
    for i in range(7):
        form.tableWidget.setItem(i, 0, QTableWidgetItem(''))
        form.tableWidget.setItem(i, 1, QTableWidgetItem(''))
    form.pltwidget.clear()
    x = []
    y = []
    for row in range(len(matrix)):
        date_for_view = '.'.join(matrix[row][0].split('-')[::-1])
        form.tableWidget.setItem(row, 0, QTableWidgetItem(date_for_view))
        form.tableWidget.setItem(row, 1, QTableWidgetItem(str(matrix[row][1])))

        x.append(row+1)
        y.append(matrix[row][1])

    form.pltwidget.plot(x, y, symbol='o', pen=1)


Form, Window = uic.loadUiType("main_des.ui")
app = QApplication([])
window = Window()
form = Form()
form.setupUi(window)
window.show()




year_now = str(datetime.date(datetime.today())).split('-')[0]
mounth_now = str(datetime.date(datetime.today())).split('-')[1]
day_now = str(datetime.date(datetime.today())).split('-')[2]

future_date = datetime.today() + timedelta(days=6)
year_future = str(datetime.date(future_date)).split('-')[0]
mounth_future = str(datetime.date(future_date)).split('-')[1]
day_future = str(datetime.date(future_date)).split('-')[2]

date_now = QDate(int(year_now), int(mounth_now), int(day_now))
future_date = QDate(int(year_future), int(mounth_future), int(day_future))

form.dateEdit.setDateRange(date_now, future_date)
form.dateEdit_2.setDateRange(date_now, future_date)

form.dateEdit.dateChanged.connect(change_second_date)

form.pushButton.clicked.connect(correct_answers)
form.pushButton_2.clicked.connect(get_csv_first)
form.pushButton_3.clicked.connect(get_csv_second)

app.exec_()
