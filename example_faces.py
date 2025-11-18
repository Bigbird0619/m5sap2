"""
Example showing all face styles
"""

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton
import sys

from m5avatar import Avatar, SimpleFace, OmegaFace, GirlyFace, PinkDemonFace, DoggyFace
from m5avatar.canvas import AvatarCanvas


class FaceGallery(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("M5Avatar - Face Gallery")
        
        # Create avatar with simple face
        self.avatar = Avatar(SimpleFace())
        
        # Setup UI
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Canvas
        self.canvas = AvatarCanvas(self.avatar, 320, 240)
        layout.addWidget(self.canvas)
        
        # Face buttons
        faces = [
            ("Simple Face", SimpleFace),
            ("Omega Face", OmegaFace),
            ("Girly Face", GirlyFace),
            ("Pink Demon Face", PinkDemonFace),
            ("Doggy Face", DoggyFace)
        ]
        
        for name, face_class in faces:
            btn = QPushButton(name)
            btn.clicked.connect(lambda checked, fc=face_class: self.change_face(fc))
            layout.addWidget(btn)
        
        # Start avatar
        self.avatar.start()
    
    def change_face(self, face_class):
        self.avatar.set_face(face_class())


def main():
    app = QApplication(sys.argv)
    window = FaceGallery()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()