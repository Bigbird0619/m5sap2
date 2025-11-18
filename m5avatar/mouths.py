"""
Mouth components
"""

from PySide6.QtCore import QRectF, QPointF
from PySide6.QtGui import QPolygonF, QColor
from .drawable import Drawable
from .color_palette import ColorPalette


class BaseMouth(Drawable):
    """Base mouth class"""
    
    def __init__(self, min_width=80, max_width=80, min_height=15, max_height=30):
        self.min_width = min_width
        self.max_width = max_width
        self.min_height = min_height
        self.max_height = max_height
        
        # Cache variables
        self.primary_color = None
        self.background_color = None
        self.secondary_color = None
        self.center_x = 0
        self.center_y = 0
        self.open_ratio = 0.0
        self.breath = 0.0
    
    def update(self, painter, rect, ctx):
        """Update cached drawing parameters"""
        cp = ctx.get_color_palette()
        self.primary_color = cp.get(ColorPalette.COLOR_PRIMARY)
        self.secondary_color = cp.get(ColorPalette.COLOR_SECONDARY)
        self.background_color = cp.get(ColorPalette.COLOR_BACKGROUND)
        
        self.center_x = rect.get_center_x() if rect.get_width() > 0 else rect.get_left()
        self.center_y = rect.get_center_y() if rect.get_height() > 0 else rect.get_top()
        self.open_ratio = ctx.get_mouth_open_ratio()
        self.breath = min(1.0, ctx.get_breath())


class RectMouth(BaseMouth):
    """Rectangular mouth"""
    
    def draw(self, painter, rect, ctx):
        """Draw rect mouth"""
        self.update(painter, rect, ctx)
        
        h = int(self.min_height + (self.max_height - self.min_height) * self.open_ratio)
        w = int(self.min_width + (self.max_width - self.min_width) * (1 - self.open_ratio))
        
        top_left_x = rect.get_left() - w // 2
        top_left_y = rect.get_top() - h // 2 + int(self.breath * 2)
        
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawRect(top_left_x, top_left_y, w, h)


class OmegaMouth(BaseMouth):
    """Omega-shaped mouth (OωO)"""
    
    def draw(self, painter, rect, ctx):
        """Draw omega mouth"""
        self.update(painter, rect, ctx)
        
        h = int(self.min_height + (self.max_height - self.min_height) * self.open_ratio)
        w = int(self.min_width + (self.max_width - self.min_width) * (1 - self.open_ratio))
        
        # Inner mouth
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawEllipse(
            QRectF(
                self.center_x - self.max_width // 4,
                self.center_y - self.max_height // 2 - int(self.max_height * self.open_ratio),
                self.max_width // 2,
                int(self.max_height * self.open_ratio * 2)
            )
        )
        
        # Omega shape
        painter.drawEllipse(QRectF(self.center_x - 36, self.center_y - self.max_height // 2 - 15, 40, 30))
        painter.drawEllipse(QRectF(self.center_x - 4, self.center_y - self.max_height // 2 - 15, 40, 30))
        
        painter.setBrush(self.background_color)
        painter.drawEllipse(QRectF(self.center_x - 34, self.center_y - self.max_height // 2 - 13, 36, 26))
        painter.drawEllipse(QRectF(self.center_x - 2, self.center_y - self.max_height // 2 - 13, 36, 26))
        
        # Mask
        painter.drawRect(
            self.center_x - self.max_width // 2,
            self.center_y - int(self.max_height * 1.5),
            self.max_width,
            self.max_height
        )
        
        # Cheeks
        painter.setBrush(self.secondary_color)
        painter.drawEllipse(QRectF(self.center_x - 156, self.center_y - 33, 48, 20))
        painter.drawEllipse(QRectF(self.center_x + 108, self.center_y - 33, 48, 20))


class UShapeMouth(BaseMouth):
    """U-shaped mouth"""
    
    def draw(self, painter, rect, ctx):
        """Draw U-shape mouth"""
        self.update(painter, rect, ctx)
        
        h = int(self.min_height + (self.max_height - self.min_height) * self.open_ratio)
        w = int(self.min_width + (self.max_width - self.min_width) * (1 - self.open_ratio))
        
        ellipse_center_y = self.center_y - self.max_height // 2
        thickness = 6
        
        # Back
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawEllipse(
            QRectF(
                self.center_x - self.max_width // 2,
                ellipse_center_y - self.max_height,
                self.max_width,
                self.max_height * 2
            )
        )
        
        # Rect mask
        painter.setBrush(self.background_color)
        painter.drawRect(
            self.center_x - self.max_width // 2,
            ellipse_center_y - self.max_height,
            self.max_width + 1,
            self.max_height
        )
        
        # Inner mouth
        painter.drawEllipse(
            QRectF(
                self.center_x - self.max_width // 2 + thickness,
                ellipse_center_y - int((self.max_height - thickness) * (1.0 - self.open_ratio)),
                self.max_width - 2 * thickness,
                int((self.max_height - thickness) * (1.0 - self.open_ratio) * 2)
            )
        )
        
        # Cheeks
        painter.setBrush(self.secondary_color)
        painter.drawEllipse(QRectF(self.center_x - 156, self.center_y - 33, 48, 20))
        painter.drawEllipse(QRectF(self.center_x + 108, self.center_y - 33, 48, 20))


class DoggyMouth(BaseMouth):
    """Doggy style mouth"""
    
    def draw(self, painter, rect, ctx):
        """Draw doggy mouth"""
        self.update(painter, rect, ctx)
        
        h = int(self.min_height + (self.max_height - self.min_height) * self.open_ratio)
        w = int(self.min_width + (self.max_width - self.min_width) * (1 - self.open_ratio))
        
        if h > self.min_height:
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawEllipse(
                QRectF(self.center_x - w // 2, self.center_y - h // 2, w, h)
            )
            
            painter.setBrush(QColor(255, 0, 0))
            painter.drawEllipse(
                QRectF(self.center_x - w // 2 + 4, self.center_y - h // 2 + 4, w - 8, h - 8)
            )
            
            painter.setBrush(self.background_color)
            painter.drawRect(
                self.center_x - w // 2,
                self.center_y - h // 2,
                w,
                h // 2
            )
        
        # Nose and nostrils
        painter.setBrush(self.primary_color)
        painter.drawEllipse(QRectF(self.center_x - 10, self.center_y - 21, 20, 12))
        painter.drawEllipse(QRectF(self.center_x - 58, self.center_y - 15, 60, 30))
        painter.drawEllipse(QRectF(self.center_x - 2, self.center_y - 15, 60, 30))
        
        painter.setBrush(self.background_color)
        painter.drawEllipse(QRectF(self.center_x - 57, self.center_y - 19, 54, 30))
        painter.drawEllipse(QRectF(self.center_x + 3, self.center_y - 19, 54, 30))