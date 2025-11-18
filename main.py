"""
M5Avatar Python Demo Application
PySide6-based avatar animation viewer with interactive controls
"""

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QPushButton, QSlider, QLabel, 
                               QComboBox, QCheckBox, QGroupBox, QSpinBox)
from PySide6.QtCore import Qt, QTimer
import sys
import random

from m5avatar.avatar import Avatar
from m5avatar.face_templates import SimpleFace, OmegaFace, GirlyFace, PinkDemonFace, DoggyFace
from m5avatar.expression import Expression
from m5avatar.color_palette import ColorPalette
from m5avatar.canvas import AvatarCanvas


class AvatarWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("M5Avatar Python Demo")
        self.setGeometry(100, 100, 800, 600)
        
        # Create avatar with default face
        self.avatar = Avatar(SimpleFace())
        
        # Random expression timer
        self.random_expr_timer = QTimer()
        self.random_expr_timer.timeout.connect(self.set_random_expression)
        self.random_expr_enabled = False
        
        # All available expressions
        self.all_expressions = [
            Expression.NEUTRAL,
            Expression.HAPPY,
            Expression.ANGRY,
            Expression.SAD,
            Expression.DOUBT,
            Expression.SLEEPY
        ]
        
        # Setup UI
        self.setup_ui()
        
        # Start avatar animation
        self.avatar.start()
        
    def setup_ui(self):
        """Setup the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        
        # Left side: Avatar canvas
        self.canvas = AvatarCanvas(self.avatar, width=320, height=240)
        main_layout.addWidget(self.canvas, stretch=2)
        
        # Right side: Controls
        control_panel = self.create_control_panel()
        main_layout.addWidget(control_panel, stretch=1)
        
    def create_control_panel(self):
        """Create control panel with all interactive elements"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # Face selection
        face_group = QGroupBox("Face Style")
        face_layout = QVBoxLayout(face_group)
        
        self.face_combo = QComboBox()
        self.face_combo.addItems(["Simple", "Omega", "Girly", "Pink Demon", "Doggy"])
        self.face_combo.currentTextChanged.connect(self.change_face)
        face_layout.addWidget(self.face_combo)
        
        layout.addWidget(face_group)
        
        # Expression selection
        expr_group = QGroupBox("Expression")
        expr_layout = QVBoxLayout(expr_group)
        
        expressions = ["Neutral", "Happy", "Angry", "Sad", "Doubt", "Sleepy"]
        for expr in expressions:
            btn = QPushButton(expr)
            btn.clicked.connect(lambda checked, e=expr: self.change_expression(e))
            expr_layout.addWidget(btn)
        
        layout.addWidget(expr_group)
        
        # Random Expression Controls
        random_expr_group = QGroupBox("Random Expression")
        random_expr_layout = QVBoxLayout(random_expr_group)
        
        # Enable/Disable checkbox
        self.random_expr_check = QCheckBox("Enable Random Expression")
        self.random_expr_check.stateChanged.connect(self.toggle_random_expression)
        random_expr_layout.addWidget(self.random_expr_check)
        
        # Interval control
        interval_layout = QHBoxLayout()
        interval_layout.addWidget(QLabel("Interval (sec):"))
        self.interval_spin = QSpinBox()
        self.interval_spin.setMinimum(1)
        self.interval_spin.setMaximum(30)
        self.interval_spin.setValue(3)
        self.interval_spin.valueChanged.connect(self.update_random_interval)
        interval_layout.addWidget(self.interval_spin)
        random_expr_layout.addLayout(interval_layout)
        
        # Manual random button
        random_now_btn = QPushButton("Random Now!")
        random_now_btn.clicked.connect(self.set_random_expression)
        random_expr_layout.addWidget(random_now_btn)
        
        # Current expression display
        self.current_expr_label = QLabel("Current: Neutral")
        self.current_expr_label.setStyleSheet("QLabel { font-weight: bold; color: #0066cc; }")
        random_expr_layout.addWidget(self.current_expr_label)
        
        layout.addWidget(random_expr_group)
        
        # Eye controls
        eye_group = QGroupBox("Eye Controls")
        eye_layout = QVBoxLayout(eye_group)
        
        # Eye open ratio
        eye_layout.addWidget(QLabel("Eye Open:"))
        self.eye_slider = QSlider(Qt.Horizontal)
        self.eye_slider.setMinimum(0)
        self.eye_slider.setMaximum(100)
        self.eye_slider.setValue(100)
        self.eye_slider.valueChanged.connect(self.change_eye_open)
        eye_layout.addWidget(self.eye_slider)
        
        # Auto blink
        self.auto_blink_check = QCheckBox("Auto Blink")
        self.auto_blink_check.setChecked(True)
        self.auto_blink_check.stateChanged.connect(self.toggle_auto_blink)
        eye_layout.addWidget(self.auto_blink_check)
        
        layout.addWidget(eye_group)
        
        # Gaze controls
        gaze_group = QGroupBox("Gaze")
        gaze_layout = QVBoxLayout(gaze_group)
        
        gaze_layout.addWidget(QLabel("Horizontal:"))
        self.gaze_h_slider = QSlider(Qt.Horizontal)
        self.gaze_h_slider.setMinimum(-100)
        self.gaze_h_slider.setMaximum(100)
        self.gaze_h_slider.setValue(0)
        self.gaze_h_slider.valueChanged.connect(self.change_gaze)
        gaze_layout.addWidget(self.gaze_h_slider)
        
        gaze_layout.addWidget(QLabel("Vertical:"))
        self.gaze_v_slider = QSlider(Qt.Horizontal)
        self.gaze_v_slider.setMinimum(-100)
        self.gaze_v_slider.setMaximum(100)
        self.gaze_v_slider.setValue(0)
        self.gaze_v_slider.valueChanged.connect(self.change_gaze)
        gaze_layout.addWidget(self.gaze_v_slider)
        
        layout.addWidget(gaze_group)
        
        # Mouth control
        mouth_group = QGroupBox("Mouth")
        mouth_layout = QVBoxLayout(mouth_group)
        
        mouth_layout.addWidget(QLabel("Open Ratio:"))
        self.mouth_slider = QSlider(Qt.Horizontal)
        self.mouth_slider.setMinimum(0)
        self.mouth_slider.setMaximum(100)
        self.mouth_slider.setValue(0)
        self.mouth_slider.valueChanged.connect(self.change_mouth_open)
        mouth_layout.addWidget(self.mouth_slider)
        
        layout.addWidget(mouth_group)
        
        # Transform controls
        transform_group = QGroupBox("Transform")
        transform_layout = QVBoxLayout(transform_group)
        
        transform_layout.addWidget(QLabel("Scale:"))
        self.scale_slider = QSlider(Qt.Horizontal)
        self.scale_slider.setMinimum(50)
        self.scale_slider.setMaximum(200)
        self.scale_slider.setValue(100)
        self.scale_slider.valueChanged.connect(self.change_scale)
        transform_layout.addWidget(self.scale_slider)
        
        transform_layout.addWidget(QLabel("Rotation:"))
        self.rotation_slider = QSlider(Qt.Horizontal)
        self.rotation_slider.setMinimum(-180)
        self.rotation_slider.setMaximum(180)
        self.rotation_slider.setValue(0)
        self.rotation_slider.valueChanged.connect(self.change_rotation)
        transform_layout.addWidget(self.rotation_slider)
        
        layout.addWidget(transform_group)
        
        # FPS display
        self.fps_label = QLabel("FPS: --")
        layout.addWidget(self.fps_label)
        
        # Connect canvas FPS signal
        self.canvas.fps_updated.connect(lambda fps: self.fps_label.setText(f"FPS: {fps:.1f}"))
        
        layout.addStretch()
        
        return panel
    
    def change_face(self, face_name):
        """Change avatar face style"""
        face_map = {
            "Simple": SimpleFace(),
            "Omega": OmegaFace(),
            "Girly": GirlyFace(),
            "Pink Demon": PinkDemonFace(),
            "Doggy": DoggyFace()
        }
        if face_name in face_map:
            self.avatar.set_face(face_map[face_name])
    
    def change_expression(self, expr_name):
        """Change avatar expression"""
        expr_map = {
            "Neutral": Expression.NEUTRAL,
            "Happy": Expression.HAPPY,
            "Angry": Expression.ANGRY,
            "Sad": Expression.SAD,
            "Doubt": Expression.DOUBT,
            "Sleepy": Expression.SLEEPY
        }
        if expr_name in expr_map:
            self.avatar.set_expression(expr_map[expr_name])
            self.current_expr_label.setText(f"Current: {expr_name}")
    
    def set_random_expression(self):
        """Set a random expression"""
        random_expr = random.choice(self.all_expressions)
        self.avatar.set_expression(random_expr)
        
        # Update label
        expr_name = random_expr.value.capitalize()
        self.current_expr_label.setText(f"Current: {expr_name}")
        print(f"Random expression set: {expr_name}")
    
    def toggle_random_expression(self, state):
        """Toggle random expression timer"""
        self.random_expr_enabled = (state == Qt.Checked)
        
        if self.random_expr_enabled:
            interval = self.interval_spin.value() * 1000  # Convert to milliseconds
            self.random_expr_timer.start(interval)
            print(f"Random expression enabled (interval: {self.interval_spin.value()}s)")
        else:
            self.random_expr_timer.stop()
            print("Random expression disabled")
    
    def update_random_interval(self, value):
        """Update random expression interval"""
        if self.random_expr_enabled:
            interval = value * 1000  # Convert to milliseconds
            self.random_expr_timer.start(interval)
            print(f"Random expression interval updated: {value}s")
    
    def change_eye_open(self, value):
        """Change eye open ratio"""
        ratio = value / 100.0
        self.avatar.set_eye_open_ratio(ratio)
    
    def toggle_auto_blink(self, state):
        """Toggle auto blink"""
        self.avatar.set_is_auto_blink(state == Qt.Checked)
    
    def change_gaze(self):
        """Change gaze direction"""
        h = self.gaze_h_slider.value() / 100.0
        v = self.gaze_v_slider.value() / 100.0
        self.avatar.set_gaze(v, h)
    
    def change_mouth_open(self, value):
        """Change mouth open ratio"""
        ratio = value / 100.0
        self.avatar.set_mouth_open_ratio(ratio)
    
    def change_scale(self, value):
        """Change avatar scale"""
        scale = value / 100.0
        self.avatar.set_scale(scale)
    
    def change_rotation(self, value):
        """Change avatar rotation"""
        rotation = value * 3.14159 / 180.0  # Convert to radians
        self.avatar.set_rotation(rotation)


def main():
    app = QApplication(sys.argv)
    window = AvatarWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()