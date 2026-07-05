import sys
from PyQt5 import QtCore, QtGui
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QIcon, QPixmap, QPainter, QPen
from PyQt5.QtWidgets import QWidget, QApplication, QPushButton

class DrawingDemo(QWidget):
    def __init__(self, parent=None):
        super(DrawingDemo, self).__init__(parent)
        self.lastPoint = QPoint()
        self.endPoint = QPoint()
        self.initUI()

    def initUI(self):
        # 设置定位和左上角坐标
        self.resize(800, 600)
        # 初始化画布
        self.original_pix = QPixmap('pictures/xiong.jpg')
        self.pix = self.original_pix.scaled(self.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        # 创建关闭按钮
        self.closeButton = QPushButton('X', self)
        self.closeButton.setGeometry(self.width() - 40, 10, 30, 30)  # 设置按钮位置和大小
        self.closeButton.setStyleSheet("""
            QPushButton {
                background: transparent; 
                color: red; 
                border: none; 
                font-size: 20px; 
                font-weight: bold;
            }
            QPushButton:hover {
                color: darkred; 
            }
        """)
        self.closeButton.clicked.connect(self.close)

    def resizeEvent(self, event):
        self.pix = self.original_pix.scaled(self.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.update()
        # 更新关闭按钮的位置
        self.closeButton.setGeometry(self.width() - 40, 10, 30, 30)
        super().resizeEvent(event)

    def paintEvent(self, event):
        pp = QPainter(self.pix)
        pen = QPen(Qt.red, 5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)  # 设置画笔，颜色为黑色，宽度为5
        pp.setPen(pen)
        # 根据鼠标指针前后两个位置绘制直线
        pp.drawLine(self.lastPoint, self.endPoint)
        # 让前一个坐标等于后一个坐标值
        # 这样就能实现出连续的线
        self.lastPoint = self.endPoint
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self.pix)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.lastPoint = event.pos()
        if event.button() == QtCore.Qt.RightButton and not self.isMaximized():
            self.m_flag = True
            self.m_Position = event.globalPos() - self.pos()
            event.accept()
            self.setCursor(QtGui.QCursor(QtCore.Qt.OpenHandCursor))

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.endPoint = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.endPoint = event.pos()
            self.update()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    # 设置应用图标
    app.setWindowIcon(QIcon('../web.ico'))
    w = DrawingDemo()
    w.show()
    sys.exit(app.exec_())
