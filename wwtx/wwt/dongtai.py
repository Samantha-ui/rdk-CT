import random
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton
from PyQt5.QtCore import QTimer, Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class TransparentFigureCanvas(FigureCanvas):
    def __init__(self, figure):
        super().__init__(figure)
        self.setStyleSheet("background: transparent; border: 2px solid white;")  # 设置背景透明和白色边框
        #self.setStyleSheet("background: transparent;")  # 使 FigureCanvas 背景透明
        self.setAttribute(Qt.WA_TranslucentBackground)  # 确保 Canvas 背景透明

class AnimatedBarChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        # 设置窗口背景透明
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint)

        # 设置样式表，背景透明，并添加白色边框
        self.setStyleSheet("background: transparent; border: 2px solid white;")
        layout = QVBoxLayout(self)

        # 创建图表并使其透明
        self.figure = Figure(figsize=(10, 6), dpi=100)
        self.canvas = TransparentFigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        # 设置按钮
        self.update_button = QPushButton('更新数据')
        self.update_button.clicked.connect(self.start_animation)
        layout.addWidget(self.update_button)

        self.ax = self.figure.add_subplot(111)
        self.bars = None
        self.target_heights = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_chart)

        # 设置边框
        self.setStyleSheet("QWidget { border: 2px solid white; }")

        # 初始设置图表背景透明
        self.figure.patch.set_alpha(0)  # 图表的背景透明
        self.ax.patch.set_alpha(0)  # 坐标系背景透明

    def start_animation(self):
        categories = [i * 40 for i in range(25)]  # 将类别改为0到1000毫米的范围
        self.target_heights = [random.randint(1, 80) for _ in range(25)]  # 目标高度改为0到80

        self.ax.clear()  # 清除之前的图形

        # 设置柱状图颜色为 rgb(55, 164, 203)
        color = '#37a4cb'
        self.bars = self.ax.bar(categories, [0] * 25, width=20, color=color)  # 将柱子的宽度调整为20毫米，设置颜色

        self.ax.set_ylim(0, 80)  # 纵坐标范围设置为0到80
        self.ax.set_xlim(0, 1000)  # 横坐标范围设置为0到1000毫米
        self.ax.set_title('Double lung density analysis', color='white')
        self.ax.set_xlabel('CT value', color='white')  # 横坐标最左边标出CT值
        self.ax.set_ylabel('LS_density', color='white')

        # 重新设置背景透明
        self.figure.patch.set_alpha(0)  # 确保图表背景透明
        self.ax.patch.set_alpha(0)  # 确保坐标系背景透明

        self.current_heights = [0] * 25
        self.timer.start(50)  # 每50毫秒更新一次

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
# 示例：如何在现有窗口中使用这个小部件
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout(self)

        # 你的其他窗口组件代码...

        # 添加动态柱状图小部件
        self.bar_chart = AnimatedBarChartWidget(self)
        layout.addWidget(self.bar_chart)

        # 你的其他窗口组件代码...

        self.setLayout(layout)
        self.setWindowTitle('主窗口')
        self.setGeometry(100, 100, 800, 600)


# 如果你想单独测试这个小部件
if __name__ == '__main__':
    import sys
    from PyQt5.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())