"""
ColorPalette class for managing colors
"""

from PySide6.QtGui import QColor


class ColorPalette:
    """Color palette for avatar"""
    
    COLOR_PRIMARY = "primary"
    COLOR_SECONDARY = "secondary"
    COLOR_BACKGROUND = "background"
    COLOR_BALLOON_FOREGROUND = "balloon_f"
    COLOR_BALLOON_BACKGROUND = "balloon_b"
    
    def __init__(self):
        self.colors = {
            self.COLOR_PRIMARY: QColor(255, 255, 255),
            self.COLOR_SECONDARY: QColor(0, 0, 0),
            self.COLOR_BACKGROUND: QColor(0, 0, 0),
            self.COLOR_BALLOON_FOREGROUND: QColor(0, 0, 0),
            self.COLOR_BALLOON_BACKGROUND: QColor(255, 255, 255)
        }
    
    def get(self, key):
        """Get color by key"""
        return self.colors.get(key, QColor(0, 0, 0))
    
    def set(self, key, color):
        """Set color by key"""
        self.colors[key] = color
    
    def clear(self):
        """Clear all colors"""
        self.colors.clear()