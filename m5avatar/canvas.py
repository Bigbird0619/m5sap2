"""
PySide6 canvas for avatar rendering
"""

from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPixmap, QTransform
from PySide6.QtCore import Qt, QTimer, Signal
import time


class AvatarCanvas(QWidget):
    """Canvas widget for rendering avatar"""
    
    fps_updated = Signal(float)
    
    def __init__(self, avatar, width=320, height=240, parent=None):
        super().__init__(parent)
        self.avatar = avatar
        self.canvas_width = width
        self.canvas_height = height
        
        self.setMinimumSize(width, height)
        
        # FPS tracking
        self.frame_count = 0
        self.last_fps_time = time.time()
        self.fps = 0.0
        
        # Connect to avatar's drawing signal
        self.avatar.drawing_updated.connect(self.update)
        
        # Setup refresh timer
        self.refresh_timer = QTimer()
        self.refresh_timer.timeout.connect(self.update)
        self.refresh_timer.start(33)  # ~30fps
    
    def paintEvent(self, event):
        """Paint the avatar"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Fill background
        painter.fillRect(self.rect(), self.avatar.palette.get("background"))
        
        # Create pixmap for avatar
        pixmap = QPixmap(self.canvas_width, self.canvas_height)
        pixmap.fill(self.avatar.palette.get("background"))
        
        pixmap_painter = QPainter(pixmap)
        pixmap_painter.setRenderHint(QPainter.Antialiasing)
        
        # Apply transformations
        transform = QTransform()
        transform.translate(self.canvas_width / 2, self.canvas_height / 2)
        transform.rotate(self.avatar.rotation * 180 / 3.14159)
        transform.scale(self.avatar.scale, self.avatar.scale)
        transform.translate(-self.canvas_width / 2, -self.canvas_height / 2)
        
        pixmap_painter.setTransform(transform)
        
        # Draw avatar
        self.avatar.draw(pixmap_painter, self.canvas_width, self.canvas_height)
        
        pixmap_painter.end()
        
        # Scale to widget size
        scaled_pixmap = pixmap.scaled(
            self.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        
        # Center in widget
        x = (self.width() - scaled_pixmap.width()) // 2
        y = (self.height() - scaled_pixmap.height()) // 2
        painter.drawPixmap(x, y, scaled_pixmap)
        
        # Update FPS
        self.update_fps()
    
    def update_fps(self):
        """Calculate and emit FPS"""
        self.frame_count += 1
        current_time = time.time()
        elapsed = current_time - self.last_fps_time
        
        if elapsed >= 1.0:
            self.fps = self.frame_count / elapsed
            self.fps_updated.emit(self.fps)
            self.frame_count = 0
            self.last_fps_time = current_time