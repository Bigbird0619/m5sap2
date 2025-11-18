"""
Eyebrow components
"""

import math
from PySide6.QtCore import QRectF
from .drawable import Drawable
from .expression import Expression
from .drawing_utils import fill_rotated_rect
from .color_palette import ColorPalette


class BaseEyebrow(Drawable):
    """Base eyebrow class"""
    
    def __init__(self, width=30, height=20, is_left=False):
        self.width = width
        self.height = height
        self.is_left = is_left
        
        # Cache variables
        self.primary_color = None
        self.secondary_color = None
        self.background_color = None
        self.center_x = 0
        self.center_y = 0
        self.expression = Expression.NEUTRAL
    
    def update(self, painter, rect, ctx):
        """Update cached drawing parameters"""
        cp = ctx.get_color_palette()
        self.primary_color = cp.get(ColorPalette.COLOR_PRIMARY)
        self.secondary_color = cp.get(ColorPalette.COLOR_SECONDARY)
        self.background_color = cp.get(ColorPalette.COLOR_BACKGROUND)
        
        self.center_x = rect.get_center_x() if rect.get_width() > 0 else rect.get_left()
        self.center_y = rect.get_center_y() if rect.get_height() > 0 else rect.get_top()
        self.expression = ctx.get_expression()


class EllipseEyebrow(BaseEyebrow):
    """Ellipse-shaped eyebrow"""
    
    def draw(self, painter, rect, ctx):
        """Draw ellipse eyebrow"""
        self.update(painter, rect, ctx)
        
        if self.width == 0 or self.height == 0:
            return
        
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawEllipse(
            QRectF(
                self.center_x - self.width // 2,
                self.center_y - self.height // 2,
                self.width,
                self.height
            )
        )


class BowEyebrow(BaseEyebrow):
    """Bow-shaped eyebrow (arc)"""
    
    def draw(self, painter, rect, ctx):
        """Draw bow eyebrow"""
        self.update(painter, rect, ctx)
        
        thickness = 4
        angle0 = (180.0 + 35.0) if self.is_left else (180.0 + 45.0)
        stroke_angle = 100.0
        
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        
        # Outer arc
        painter.drawPie(
            QRectF(
                self.center_x - self.width // 2,
                self.center_y - self.width // 2,
                self.width,
                self.width
            ),
            int(angle0 * 16),
            int(stroke_angle * 16)
        )
        
        # Inner arc (to create thickness)
        painter.setBrush(self.background_color)
        painter.drawPie(
            QRectF(
                self.center_x - (self.width // 2 - thickness),
                self.center_y - (self.width // 2 - thickness),
                self.width - 2 * thickness,
                self.width - 2 * thickness
            ),
            int(angle0 * 16),
            int(stroke_angle * 16)
        )


class RectEyebrow(BaseEyebrow):
    """Rectangular eyebrow"""
    
    def draw(self, painter, rect, ctx):
        """Draw rect eyebrow"""
        self.update(painter, rect, ctx)
        
        if self.width == 0 or self.height == 0:
            return
        
        angle = 0.0
        if self.expression == Expression.ANGRY:
            angle = -math.pi / 6.0 if self.is_left else math.pi / 6.0
        elif self.expression == Expression.SAD:
            angle = math.pi / 6.0 if self.is_left else -math.pi / 6.0
        
        fill_rotated_rect(painter, self.center_x, self.center_y, 
                         self.width, self.height, angle, self.primary_color)