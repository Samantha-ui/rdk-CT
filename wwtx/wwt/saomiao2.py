import sys
import random
import time
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from PyQt5.QtCore import QTimer, QRect, Qt
from PyQt5.QtGui import QPixmap, QColor, QPainter, QPen
from PyQt5.QtMultimedia import QSound


class ScanEffectWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # 可以设置固定大小，避免窗口缩放
        self.setFixedSize(600, 600)  # 或根据你的 frame_116 大小调整

        # 创建 QLabel 来显示图片
        self.label = QLabel(self)
        self.pixmap = QPixmap("pictures/xiong.jpg")
        if self.pixmap.isNull():
            print("警告：图片加载失败，请检查路径")
        self.pixmap = self.darken_pixmap(self.pixmap, 0.6)
        self.label.setPixmap(self.pixmap)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setGeometry(0, 0, 600, 600)  # 调整为固定

        # 初始化扫描区域
        self.scan_height = 20
        self.trail_length = 5
        self.scan_areas = [QLabel(self) for _ in range(self.trail_length)]
        for i, scan_area in enumerate(self.scan_areas):
            opacity = int(255 * (1 - i / self.trail_length))
            scan_area.setStyleSheet(f"background-color: rgba(0, 0, 139, {opacity});")
            scan_area.setGeometry(0, 0, self.pixmap.width(), self.scan_height)

        # 布局
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)
        self.setLayout(layout)

        # 定时器控制扫描
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scan_area)

        # 红点定时器（不立即启动！）
        self.red_dot_timer = QTimer(self)
        self.red_dot_timer.setSingleShot(True)
        self.red_dot_timer.timeout.connect(self.show_red_dots)

        # 初始化状态（关键！）
        self.reset()  # 第一次也调用 reset，确保状态干净

    def reset(self):
        """重置所有状态，用于每次重新开始扫描"""
        # 停止可能正在运行的定时器
        self.timer.stop()
        self.red_dot_timer.stop()

        # 重置扫描位置和方向
        self.scan_pos_y = 0
        self.direction = 1  # 向下

        # 清除红点（恢复原始变暗的图片）
        self.label.setPixmap(self.pixmap)

        # 随机生成新的红点位置
        self.generate_random_red_dots()

        # 重新启动扫描动画
        self.timer.start(30)

    def generate_random_red_dots(self):
        """随机生成 4 个红点的位置"""
        # 设置随机种子，确保每次不同
        random.seed(time.time() + id(self))

        width = self.pixmap.width()
        height = self.pixmap.height()

        # 避免靠边，留出 margin
        margin = 50
        self.red_dots = [
            (random.randint(margin, width - margin), random.randint(margin, height - margin))
            for _ in range(4)
        ]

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
        pixmap_width = self.label.width()
        for scan_area in self.scan_areas:
            scan_area.setGeometry(0, self.scan_pos_y, pixmap_width, self.scan_height)

    def update_scan_area(self):
        pixmap_height = self.label.height()
        pixmap_width = self.label.width()

        self.scan_pos_y += 8 * self.direction

        if self.scan_pos_y + self.scan_height >= pixmap_height or self.scan_pos_y <= 0:
            self.direction *= -1

        x_offset = 10
        width_offset = 10

        for i, scan_area in enumerate(self.scan_areas):
            offset = i * self.scan_height
            y = self.scan_pos_y - offset if self.direction == 1 else self.scan_pos_y + offset
            scan_area.setGeometry(
                QRect(x_offset, y, pixmap_width - x_offset + width_offset, self.scan_height)
            )

    def show_red_dots_after_delay(self, delay_ms=4000):
        """外部调用：延迟显示红点"""
        self.red_dot_timer.stop()  # 防止重复
        self.red_dot_timer.start(delay_ms)

    def show_red_dots(self):
        """显示红点并播放声音"""
        sound = QSound("C:\\Users\\26539\\PycharmProjects\\pythonProject9\\Windows Ding.wav")
        sound.play()
        self.update_red_dots()

    def update_red_dots(self):
        image = self.pixmap.toImage()  # 从原始变暗图开始
        painter = QPainter(image)

        pen = QPen(QColor(139, 0, 0), 2)
        painter.setPen(pen)
        painter.setBrush(QColor(139, 0, 0))

        radius = 10
        for dot in self.red_dots:
            painter.drawEllipse(dot[0] - radius, dot[1] - radius, radius * 2, radius * 2)

        painter.end()
        self.label.setPixmap(QPixmap.fromImage(image))


# ========================
# 使用示例（在主窗口中）
# ========================
def handle_pushButton_35(self):
    """处理 pushButton_35 的点击事件"""
    self.ui.stackedWidget.setCurrentIndex(3)

    # 每次都重新创建或重置 scan_widget
    if not hasattr(self, 'scan_widget'):
        self.scan_widget = ScanEffectWidget(self.ui.frame_116)
        self.ui.frame_116.layout().addWidget(self.scan_widget)  # 确保添加到布局
    else:
        self.scan_widget.reset()  # 重用但重置状态

    self.scan_widget.show()

    # 延迟 4 秒显示红点
    self.scan_widget.show_red_dots_after_delay(4000)

    # 其他任务
    QTimer.singleShot(5000, self.execute_additional_tasks)