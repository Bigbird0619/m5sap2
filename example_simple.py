"""
Simple example of M5Avatar Python usage
"""

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
import sys

from m5avatar import Avatar, SimpleFace, Expression


def main():
    app = QApplication(sys.argv)
    
    # Create avatar
    from m5avatar.canvas import AvatarCanvas
    avatar = Avatar(SimpleFace())
    
    # Create canvas window
    canvas = AvatarCanvas(avatar, width=320, height=240)
    canvas.setWindowTitle("M5Avatar Python - Simple Example")
    canvas.show()
    
    # Start avatar
    avatar.start()
    
    # Cycle through expressions every 3 seconds
    expressions = [
        Expression.NEUTRAL,
        Expression.HAPPY,
        Expression.ANGRY,
        Expression.SAD,
        Expression.DOUBT,
        Expression.SLEEPY
    ]
    current_expr = 0
    
    def change_expression():
        nonlocal current_expr
        avatar.set_expression(expressions[current_expr])
        print(f"Expression: {expressions[current_expr].value}")
        current_expr = (current_expr + 1) % len(expressions)
    
    timer = QTimer()
    timer.timeout.connect(change_expression)
    timer.start(3000)
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()