from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import QTimer

class DynamicTextFrame(QWidget):
    next_version = 0  # 类变量，记录下一次该显示哪个版本

    def __init__(self, parent=None):
        super().__init__(parent)
        self.full_text = ""
        self.current_text = ""
        self.text_index = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_text)
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout(self)
        self.label = QLabel("", self)

        font = self.label.font()
        font.setPointSize(20)
        self.label.setFont(font)
        layout.addWidget(self.label)
        self.setLayout(layout)
        # 定义两个版本的文本
        self.text_version_0 = """对于上传的CT影像的智能分析：
1. 左肺微小结节（左肺下叶后基底段，实性，约
2.2mm×2.1mm），考虑良性病变可能（如炎性增
殖灶、陈旧性病变等）；
2. 胸廓、纵隔、心影及双侧胸膜未见明显异常。
3. 有9%患支气管肺炎，有16%患支原体肺炎，
有3％患肺癌。"""
        self.text_version_1 = """对于上传的CT影像的智能分析：
1. 左肺检测到多个小结节，最大直径约8.2mm，
总体积为1985000.00 mm³，肿瘤负荷为4.5%，
低度恶性风险。
2. 胸廓、心影及双侧胸膜未见明显异常但双肺
纹理走行较紊乱，存在明显问题。
3. 有45%患支气管肺炎，有59%患支原体肺炎，
有37％患肺癌。建议结合血液肿瘤标志物评估。"""
    def refresh_content(self):
        """每次进入页面时调用此方法，刷新内容并切换版本"""
        # 根据当前版本选择文本
        if DynamicTextFrame.next_version == 0:
            self.full_text = self.text_version_0
        else:
            self.full_text = self.text_version_1

        # 切换下一次要显示的版本
        DynamicTextFrame.next_version = 1 - DynamicTextFrame.next_version

        # 重置动画状态
        self.current_text = ""
        self.text_index = 0
        self.label.setText(self.current_text)

    def start_text_animation(self):
        """开始逐字显示动画"""
        self.timer.start(50)  # 每50ms显示一个字符

    def update_text(self):
        if self.text_index < len(self.full_text):
            self.current_text += self.full_text[self.text_index]
            self.label.setText(self.current_text)
            self.text_index += 1
        else:
            self.timer.stop()