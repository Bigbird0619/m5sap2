"""
Example showing random expression changes
ランダムに表情を変更する例
"""

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QSpinBox, QHBoxLayout
from PySide6.QtCore import QTimer
import sys
import random

from m5avatar import Avatar, SimpleFace, Expression
from m5avatar.canvas import AvatarCanvas


class RandomExpressionDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("M5Avatar - Random Expression Demo")
        self.setGeometry(100, 100, 600, 500)
        
        # Create avatar
        self.avatar = Avatar(SimpleFace())
        
        # All expressions
        self.expressions = [
            Expression.NEUTRAL,
            Expression.HAPPY,
            Expression.ANGRY,
            Expression.SAD,
            Expression.DOUBT,
            Expression.SLEEPY
        ]
        
        # Expression names in Japanese
        self.expression_names = {
            Expression.NEUTRAL: "通常 (Neutral)",
            Expression.HAPPY: "嬉しい (Happy)",
            Expression.ANGRY: "怒り (Angry)",
            Expression.SAD: "悲しい (Sad)",
            Expression.DOUBT: "疑問 (Doubt)",
            Expression.SLEEPY: "眠い (Sleepy)"
        }
        
        # Setup UI
        self.setup_ui()
        
        # Random timer
        self.random_timer = QTimer()
        self.random_timer.timeout.connect(self.change_random_expression)
        
        # Start avatar
        self.avatar.start()
        
    def setup_ui(self):
        """Setup user interface"""
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Canvas
        self.canvas = AvatarCanvas(self.avatar, 400, 300)
        layout.addWidget(self.canvas)
        
        # Current expression label
        self.expr_label = QLabel("現在の表情: 通常 (Neutral)")
        self.expr_label.setStyleSheet("QLabel { font-size: 16px; font-weight: bold; color: #0066cc; }")
        layout.addWidget(self.expr_label)
        
        # Interval control
        interval_layout = QHBoxLayout()
        interval_layout.addWidget(QLabel("変更間隔 (秒):"))
        self.interval_spin = QSpinBox()
        self.interval_spin.setMinimum(1)
        self.interval_spin.setMaximum(10)
        self.interval_spin.setValue(2)
        interval_layout.addWidget(self.interval_spin)
        interval_layout.addStretch()
        layout.addLayout(interval_layout)
        
        # Control buttons
        btn_layout = QHBoxLayout()
        
        self.start_btn = QPushButton("ランダム表情開始")
        self.start_btn.clicked.connect(self.start_random)
        btn_layout.addWidget(self.start_btn)
        
        self.stop_btn = QPushButton("停止")
        self.stop_btn.clicked.connect(self.stop_random)
        self.stop_btn.setEnabled(False)
        btn_layout.addWidget(self.stop_btn)
        
        random_now_btn = QPushButton("今すぐランダム")
        random_now_btn.clicked.connect(self.change_random_expression)
        btn_layout.addWidget(random_now_btn)
        
        layout.addLayout(btn_layout)
        
    def start_random(self):
        """Start random expression changes"""
        interval = self.interval_spin.value() * 1000
        self.random_timer.start(interval)
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        print(f"ランダム表情を開始しました (間隔: {self.interval_spin.value()}秒)")
        
    def stop_random(self):
        """Stop random expression changes"""
        self.random_timer.stop()
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        print("ランダム表情を停止しました")
        
    def change_random_expression(self):
        """Change to random expression"""
        expr = random.choice(self.expressions)
        self.avatar.set_expression(expr)
        
        # Update label
        expr_name = self.expression_names[expr]
        self.expr_label.setText(f"現在の表情: {expr_name}")
        print(f"表情変更: {expr_name}")


def main():
    app = QApplication(sys.argv)
    window = RandomExpressionDemo()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()