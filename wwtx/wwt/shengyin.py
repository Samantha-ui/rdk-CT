import sys
from PyQt5.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout
from PyQt5.QtMultimedia import QSoundEffect
from PyQt5.QtCore import QUrl


class SoundApp(QWidget):
    def __init__(self):
        super().__init__()

        # 设置窗口
        self.setWindowTitle("播放声音示例")
        self.setGeometry(100, 100, 300, 200)

        # 设置布局
        layout = QVBoxLayout()

        # 添加按钮
        self.button = QPushButton("播放声音")
        self.button.clicked.connect(self.play_sound)  # 点击按钮时播放声音
        layout.addWidget(self.button)

        # 设置窗口的布局
        self.setLayout(layout)

        # 初始化 QSoundEffect
        self.sound = QSoundEffect()
        self.sound.setSource(QUrl.fromLocalFile(r"C:\Users\26539\PycharmProjects\pythonProject9\Windows Ding.wav"))
        self.sound.setVolume(1.0)  # 设置音量为最大

    def play_sound(self):
        """播放声音"""
        self.sound.play()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 创建并显示窗口
    window = SoundApp()
    window.show()

    sys.exit(app.exec_())
