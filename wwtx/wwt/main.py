import resource_rc # 导入图片资源
import time # 时间工具（延时、计时用
from zuiz import * #导入主界面（就是 wwt.py 里的所有窗口、按钮、布局）
from dongtai import AnimatedBarChartWidget # 导入动态柱状图动画
import sys # 系统工具（启动程序用
from PyQt5 import QtCore, QtGui # QtCore = 程序逻辑、时间、事件 ,QtGui = 图片、颜色、画笔、画图
from PyQt5.QtGui import QPixmap, QMovie, QPainter, QColor, QPen
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QTableWidgetItem # QtWidgets = 窗口、按钮、标签、布局
import random # 随机数（模拟数据用）
from PyQt5.QtCore import QTimer, Qt, QProcess, QRect # 定时器、动画、进程、绘图区域
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas # 专业绘图库（画折线图、柱状图、统计图）
from matplotlib.figure import Figure
from wenzi import DynamicTextFrame  # 导入 DynamicTextFrame 类,导入动态文字滚动组件
from PyQt5.QtMultimedia import QSoundEffect
from PyQt5.QtCore import QUrl # 播放声音、提示声音
import os # 文件管理
import math


# ==================== 透明画布类（仅用于图表）====================
class TransparentFigureCanvas(FigureCanvas):
    def __init__(self, figure):
        super().__init__(figure)
        self.setStyleSheet("background: transparent;")
        self.setAttribute(Qt.WA_TranslucentBackground)


# ==================== 动态柱状图组件 ====================
class AnimatedBarChartWidget(QWidget):
    def __init__(self, parent=None, trigger_button=None):
        super().__init__(parent)
        self.trigger_button = trigger_button
        self.initUI()

    def initUI(self):
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint)

        layout = QVBoxLayout(self)
        self.figure = Figure(figsize=(10, 6), dpi=100)
        self.canvas = TransparentFigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.ax = self.figure.add_subplot(111)
        self.bars = None
        self.target_heights = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_chart)

        self.setStyleSheet("QWidget { border: 2px solid gray; }")

        self.figure.patch.set_alpha(0)
        self.ax.patch.set_alpha(0)

        if self.trigger_button:
            self.trigger_button.clicked.connect(self.start_animation)

    def start_animation(self):
        categories = [i * 40 for i in range(25)]
        self.target_heights = [random.randint(1, 80) for _ in range(25)]

        self.ax.clear()

        color = '#1e82b4'
        self.bars = self.ax.bar(categories, [0] * 25, width=20, color=color)

        self.ax.set_ylim(0, 80)
        self.ax.set_xlim(0, 1000)
        self.ax.set_title('Double lung density analysis', color='white')
        self.ax.set_xlabel('CT value', color='white')
        self.ax.set_ylabel('LS_density', color='white')

        self.figure.patch.set_alpha(0)
        self.ax.patch.set_alpha(0)

        self.current_heights = [0] * 25
        self.timer.start(50)

    def update_chart(self):
        all_reached = True
        for i, (bar, target) in enumerate(zip(self.bars, self.target_heights)):
            if self.current_heights[i] < target:
                self.current_heights[i] += min(target * 0.1, target - self.current_heights[i])
                all_reached = False
            bar.set_height(self.current_heights[i])

        self.canvas.draw()

        if all_reached:
            self.timer.stop()


# ==================== 扫描动画组件 ====================
class ScanEffectWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.image_path = "pictures/xiong.jpg"
        self.original_pixmap = QPixmap(self.image_path)
        if self.original_pixmap.isNull():
            print(f"❌ 错误：无法加载图片 {self.image_path}，使用默认灰色背景")
            self.original_pixmap = QPixmap(400, 300)
            self.original_pixmap.fill(QColor(50, 50, 50))

        self.pixmap = self.darken_pixmap(self.original_pixmap, 0.6)
        self.label = QLabel(self)
        self.label.setPixmap(self.pixmap)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setGeometry(0, 0, self.width(), self.height())

        self.red_dots = []
        self.sound_effect = QSoundEffect(self)
        self.sound_effect.setSource(
            QUrl.fromLocalFile("C:/Users/26539/PycharmProjects/pythonProject9/Windows Ding.wav"))
        self.sound_effect.setLoopCount(1)
        self.sound_effect.setVolume(1)

        self.scan_height = 30
        self.trail_length = 5
        self.scan_areas = [QLabel(self) for _ in range(self.trail_length)]
        for i, scan_area in enumerate(self.scan_areas):
            opacity = int(255 * (1 - i / self.trail_length))
            # 改为亮蓝色测试 visibility
            scan_area.setStyleSheet(f"background-color: rgba(0, 255, 255, {opacity});")  # 青色更明显
            scan_area.hide()  # 初始隐藏，由 update 控制

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)
        self.setLayout(layout)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scan_area)
        self.timer.start(30)

        self.scan_pos_y = 0
        self.direction = 1

    def reset_scan(self):
        print("🔄 重置扫描效果，生成新红点...")
        self.scan_pos_y = 0
        self.direction = 1

        self.original_pixmap = QPixmap(self.image_path)
        if self.original_pixmap.isNull():
            print(f"❌ 图片加载失败: {self.image_path}")
            self.original_pixmap = QPixmap(400, 300)
            self.original_pixmap.fill(QColor(50, 50, 50))
        self.pixmap = self.darken_pixmap(self.original_pixmap, 0.6)
        self.label.setPixmap(self.pixmap)

        self.generate_random_red_dots()
        print(f"🎯 新生成 {len(self.red_dots)} 个红点")

        # 确保 label 更新
        self.label.adjustSize()
        self.update()

    def generate_random_red_dots(self, num_dots=4, min_distance=60):
        self.red_dots = []
        width = self.pixmap.width()
        height = self.pixmap.height()

        center_x = width // 2
        center_y = height // 2
        radius = min(width, height) // 4

        print(f"🫁 肺部区域: 圆心({center_x}, {center_y}), 半径{radius}")

        attempts = 0
        max_attempts = 1000

        while len(self.red_dots) < num_dots and attempts < max_attempts:
            r = radius * random.random() ** 0.5
            theta = 2 * 3.14159 * random.random()

            x = int(center_x + r * math.cos(theta))
            y = int(center_y + r * math.sin(theta))

            x = max(0, min(x, width - 1))
            y = max(0, min(y, height - 1))

            new_dot = (x, y)

            too_close = False
            for existing in self.red_dots:
                dist = ((new_dot[0] - existing[0]) ** 2 + (new_dot[1] - existing[1]) ** 2) ** 0.5
                if dist < min_distance:
                    too_close = True
                    break

            if not too_close:
                self.red_dots.append(new_dot)
                print(f"📍 生成红点 {len(self.red_dots)}: ({x}, {y})")

            attempts += 1

        if len(self.red_dots) < num_dots:
            print(f"⚠️ 只生成了 {len(self.red_dots)} 个红点（期望 {num_dots} 个）")
        else:
            print(f"✅ 成功在肺部区域生成 {len(self.red_dots)} 个红点")

    def show_red_dots_after_delay(self, delay):
        QTimer.singleShot(delay, self.show_red_dots)

    def show_red_dots(self):
        try:
            print("🔴 显示红点...")
            self.sound_effect.play()
            self.update_red_dots()
        except Exception as e:
            print(f"Error showing red dots: {e}")

    def update_red_dots(self):
        try:
            print(f"🖼️ 更新红点：当前 pixmap 尺寸 {self.pixmap.size()}, 红点数量 {len(self.red_dots)}")
            temp_pixmap = self.pixmap.copy()
            image = temp_pixmap.toImage()
            painter = QPainter(image)

            pen = QPen(QColor(255, 0, 0), 3)
            painter.setPen(pen)
            painter.setBrush(QColor(255, 0, 0))

            radius = 8
            for dot in self.red_dots:
                x = max(radius, min(dot[0], image.width() - radius))
                y = max(radius, min(dot[1], image.height() - radius))
                painter.drawEllipse(x - radius, y - radius, radius * 2, radius * 2)

            painter.end()
            self.label.setPixmap(QPixmap.fromImage(image))
            print("✅ 红点显示完成")
        except Exception as e:
            print(f"Error updating red dots: {e}")

    def darken_pixmap(self, pixmap, factor):
        image = pixmap.toImage()
        painter = QPainter(image)
        painter.fillRect(image.rect(), QColor(0, 0, 0, int(255 * (1 - factor))))
        painter.end()
        return QPixmap.fromImage(image)

    def resizeEvent(self, event):
        self.update_scan_area_size()
        super().resizeEvent(event)

    def update_scan_area_size(self):
        if not self.label.pixmap() or self.label.width() <= 0 or self.label.height() <= 0:
            return

        label_rect = self.label.contentsRect()
        pixmap_rect = self.label.pixmap().rect()

        scale_factor = min(label_rect.width() / pixmap_rect.width(),
                           label_rect.height() / pixmap_rect.height())

        displayed_width = int(pixmap_rect.width() * scale_factor)
        displayed_height = int(pixmap_rect.height() * scale_factor)
        offset_x = int((label_rect.width() - displayed_width) / 2)
        offset_y = int((label_rect.height() - displayed_height) / 2)

        for i, scan_area in enumerate(self.scan_areas):
            if self.direction == 1:
                y_pos = max(0, self.scan_pos_y - i * self.scan_height)
            else:
                y_pos = min(label_rect.height() - self.scan_height,
                            self.scan_pos_y + i * self.scan_height)

            scan_area.setGeometry(
                offset_x,
                y_pos + offset_y,
                displayed_width,
                self.scan_height
            )
            scan_area.show()  # 确保显示

    def update_scan_area(self):
        try:
            if not self.label.pixmap() or self.label.height() <= 0:
                return

            label_height = self.label.height()
            self.scan_pos_y += 8 * self.direction

            if self.scan_pos_y <= 0:
                self.scan_pos_y = 0
                self.direction = 1
            elif self.scan_pos_y >= label_height - self.scan_height:
                self.scan_pos_y = label_height - self.scan_height
                self.direction = -1

            self.update_scan_area_size()

        except Exception as e:
            print(f"Scan area update error: {e}")


# ==================== 主窗口类 ====================
class gaibanWindow(QMainWindow):
    # 两组测试数据：第一组（正常）、第二组（异常）
    DATA_SETS = [
        [
            ["左肺", "76", "2076150", "走行紊乱"],
            ["右肺", "80", "2886417", "走行紊乱"],
            ["肺部", "156", "4962567", "走行紊乱"]
        ],
        [
            ["左肺", "7", "191220", "走行自然"],
            ["右肺", "2", "63740", "走行自然"],
            ["肺部", "9", "254960", "走行自然"]
        ]
    ]

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 窗口设置
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        # 初始化组件
        self.scan_widget = ScanEffectWidget(self)
        self.scan_widget.setParent(None)  # 先解除父控件

        # 设置数据索引
        self.current_data_index = 0

        # 初始化 UI
        self.setup_table()
        self.add_chart()
        self.add_dynamic_text()
        self.add_scan_effect_to_frame_116()

        # 按钮连接
        self.ui.pushButton_10.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(0))
        self.ui.pushButton_11.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(1))
        self.ui.pushButton_13.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(2))
        self.ui.pushButton_35.clicked.connect(self.handle_pushButton_35)
        self.ui.pushButton_14.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(4))
        self.ui.pushButton_12.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(5))
        self.ui.pushButton_6.clicked.connect(self.maximize_window)
        self.ui.pushButton_8.clicked.connect(self.closewindow)
        self.ui.pushButton_34.clicked.connect(self.load_image)
        self.ui.pushButton_39.clicked.connect(self.open_test2)
        self.ui.pushButton_44.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(1))

        self.show()

    def setup_table(self):
        table_widget = self.ui.tableWidget
        if not table_widget:
            print("❌ 未找到 tableWidget")
            return

        table_widget.clear()
        table_widget.setRowCount(3)
        table_widget.setColumnCount(4)

        headers = ["", "总结节数（个）", "结节总体积（立方毫米）", "肺部纹理"]
        table_widget.setHorizontalHeaderLabels(headers)

        data = self.DATA_SETS[self.current_data_index]

        for row in range(3):
            for col in range(4):
                item = QTableWidgetItem(data[row][col])
                item.setTextAlignment(Qt.AlignCenter)
                item.setForeground(QColor(0, 0, 0))
                font = item.font()
                font.setPointSize(12)
                font.setBold(True)
                item.setFont(font)
                table_widget.setItem(row, col, item)

        header = table_widget.horizontalHeader()
        header_font = header.font()
        header_font.setPointSize(12)
        header_font.setBold(True)
        header.setFont(header_font)
        header.setStyleSheet("""
            QHeaderView::section {
                background-color: #f0f0f0;
                color: black;
                font: bold 12pt;
                padding: 8px;
                border: 1px solid #ddd;
                text-align: center;
            }
        """)

        table_widget.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #ccc;
                gridline-color: #eee;
            }
            QTableWidget::item {
                border-bottom: 1px solid #eee;
            }
        """)

        for i in range(table_widget.rowCount()):
            table_widget.setRowHeight(i, 40)

    def handle_pushButton_35(self):
        print("🖱️ 点击上传信息按钮")
        self.current_data_index = 1 - self.current_data_index
        print(f"🔄 当前数据索引：{self.current_data_index}")

        self.setup_table()
        self.clear_images()
        self.ui.stackedWidget.setCurrentIndex(3)

        # 确保扫描组件在正确的页面上
        target_page = self.ui.stackedWidget.widget(3)  # 第4页（索引3）
        if self.scan_widget.parent() != target_page:
            # 重新设置父控件到当前页面
            scan_parent = self.find_scan_parent_in_page(target_page)
            if scan_parent:
                self.scan_widget.setParent(scan_parent)
                self.scan_widget.setGeometry(scan_parent.rect())

        # 重置并显示扫描组件
        self.scan_widget.reset_scan()
        self.scan_widget.show()
        self.scan_widget.raise_()

        # 显示红点（缩短延迟）
        self.scan_widget.show_red_dots_after_delay(5000)

        # 执行后续任务
        QTimer.singleShot(10000, self.execute_additional_tasks)

    def find_scan_parent_in_page(self, page):
        """在页面中查找扫描组件的父控件"""
        # 查找 frame_116 或类似的容器
        frame_116 = page.findChild(QWidget, "frame_116")
        if frame_116:
            return frame_116
        # 如果没有找到，使用页面本身
        return page

    def execute_additional_tasks(self):
        print("🚀 执行附加任务...")
        self.chart_widget.start_animation()
        self.text_frame.refresh_content()
        self.text_frame.start_text_animation()
        self.ui.stackedWidget.setCurrentIndex(5)

        # 延迟隐藏，确保动画完成
        QTimer.singleShot(500, self.scan_widget.hide)
        print("✅ 扫描完成，已跳转到结果页面")

    def add_chart(self):
        frame = self.ui.frame_74
        layout = QVBoxLayout(frame)
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        self.chart_widget = AnimatedBarChartWidget(frame, trigger_button=self.ui.pushButton_38)
        layout.addWidget(self.chart_widget)

    def add_dynamic_text(self):
        frame = self.ui.frame_114
        layout = QVBoxLayout(frame)
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        self.text_frame = DynamicTextFrame(frame)
        layout.addWidget(self.text_frame)

    def add_scan_effect_to_frame_116(self):
        frame = self.ui.frame_116
        # 正确清除现有布局和组件
        if frame.layout():
            # 正确清除布局中的组件
            layout = frame.layout()
            while layout.count():
                child = layout.takeAt(0)
                if child.widget():
                    child.widget().setParent(None)
        else:
            layout = QVBoxLayout(frame)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # 确保扫描组件有正确的父控件
        if hasattr(self, 'scan_widget'):
            self.scan_widget.setParent(frame)
            layout.addWidget(self.scan_widget)

        frame.setStyleSheet("background: transparent; border: none;")

    def resizeEvent(self, event):
        # 确保扫描组件始终正确调整大小
        if hasattr(self, 'scan_widget') and self.scan_widget.isVisible():
            parent = self.scan_widget.parent()
            if parent:
                self.scan_widget.setGeometry(parent.rect())
                self.scan_widget.update_scan_area_size()
        super().resizeEvent(event)

    def open_test2(self):
        process = QProcess(self)
        process.start('python', ['test2.py'])

    def clear_images(self):
        empty_pixmap = QPixmap()
        self.ui.label_13.setPixmap(empty_pixmap)
        self.ui.label_39.setPixmap(empty_pixmap)
        self.ui.label_41.setPixmap(empty_pixmap)
        self.ui.label_72.setPixmap(empty_pixmap)
        self.ui.label_73.setPixmap(empty_pixmap)
        print("📷 界面图片已清除")

    def load_image(self):
        paths = {
            self.ui.label_13: "pictures/5.jpg",
            self.ui.label_39: "pictures/2.jpg",
            self.ui.label_41: "pictures/4.jpg",
            self.ui.label_72: "pictures/6.jpg",
            self.ui.label_73: "pictures/3.jpg"
        }
        for label, path in paths.items():
            pixmap = QPixmap(path)
            scaled = pixmap.scaled(label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            label.setPixmap(scaled)

    def maximize_window(self):
        if self.isMaximized():
            self.showNormal()
            self.ui.pushButton_6.setIcon(QtGui.QIcon('pictures/icons8-shrink-50.png'))
        else:
            self.showMaximized()
            self.ui.pushButton_6.setIcon(QtGui.QIcon('pictures/icons8-star-50.png'))

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton and not self.isMaximized():
            self.m_flag = True
            self.m_Position = event.globalPos() - self.pos()
            self.setCursor(QtGui.QCursor(QtCore.Qt.OpenHandCursor))
            event.accept()

    def mouseMoveEvent(self, event):
        if hasattr(self, 'm_flag') and self.m_flag:
            self.move(event.globalPos() - self.m_Position)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.m_flag = False
        self.setCursor(QtGui.QCursor(QtCore.Qt.ArrowCursor))

    def closewindow(self):
        self.close()


# ==================== 程序入口 ====================
if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = gaibanWindow()
    win.show()
    sys.exit(app.exec_())