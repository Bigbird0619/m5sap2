"""
Eye components
"""

import math
from PySide6.QtCore import QRectF, QPointF
from PySide6.QtGui import QPolygonF
from .drawable import Drawable
from .expression import Expression
from .drawing_utils import rotate_point_around, fill_rect_rotated_around
from .color_palette import ColorPalette


class BaseEye(Drawable):
    """Base eye class"""
    
    def __init__(self, width=36, height=70, is_left=False):
        self.width = width
        self.height = height
        self.is_left = is_left
        
        # Cache variables
        self.center_x = 0
        self.center_y = 0
        self.gaze = None
        self.primary_color = None
        self.secondary_color = None
        self.background_color = None
        self.shifted_x = 0
        self.shifted_y = 0
        self.open_ratio = 1.0
        self.expression = Expression.NEUTRAL
    
    def update(self, painter, rect, ctx):
        """Update cached drawing parameters"""
        self.center_x = rect.get_center_x() if rect.get_width() > 0 else rect.get_left()
        self.center_y = rect.get_center_y() if rect.get_height() > 0 else rect.get_top()
        
        self.gaze = ctx.get_left_gaze() if self.is_left else ctx.get_right_gaze()
        
        cp = ctx.get_color_palette()
        self.primary_color = cp.get(ColorPalette.COLOR_PRIMARY)
        self.secondary_color = cp.get(ColorPalette.COLOR_SECONDARY)
        self.background_color = cp.get(ColorPalette.COLOR_BACKGROUND)
        
        self.shifted_x = self.center_x + int(self.gaze.get_horizontal() * 8)
        self.shifted_y = self.center_y + int(self.gaze.get_vertical() * 5)
        
        self.open_ratio = ctx.get_left_eye_open_ratio() if self.is_left else ctx.get_right_eye_open_ratio()
        self.expression = ctx.get_expression()


class EllipseEye(BaseEye):
    """Ellipse-shaped eye"""
    
    def draw(self, painter, rect, ctx):
        """Draw ellipse eye"""
        self.update(painter, rect, ctx)
        
        if self.open_ratio == 0 or self.expression == Expression.SLEEPY:
            # Eye closed
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawRect(
                self.shifted_x - self.width // 2,
                self.shifted_y - 2 + self.height // 4,
                self.width, 4
            )
            return
        elif self.expression == Expression.HAPPY:
            # Happy wink
            wink_base_y = self.shifted_y + self.height // 4
            thickness = 4
            
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 2,
                    wink_base_y + self.height // 8 - self.height // 4 - thickness // 2,
                    self.width,
                    self.height // 2 + thickness
                )
            )
            
            # Mask
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - (self.width // 2 - thickness),
                    wink_base_y + self.height // 8 + thickness - self.height // 4 - thickness // 2,
                    self.width - 2 * thickness,
                    self.height // 2 + thickness
                )
            )
            painter.drawRect(
                self.shifted_x - self.width // 2,
                wink_base_y + thickness // 2,
                self.width + 1,
                self.height // 4 + 1
            )
            return
        
        # Draw main eye
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawEllipse(
            QRectF(
                self.shifted_x - self.width // 2,
                self.shifted_y - self.height // 2,
                self.width,
                self.height
            )
        )
        
        # Expression modifications
        if self.expression == Expression.ANGRY:
            x0 = self.shifted_x - self.width // 2
            y0 = self.shifted_y - self.height // 2
            x1 = self.shifted_x + self.width // 2
            y1 = y0
            x2 = x0 if self.is_left else x1
            y2 = self.shifted_y - self.height // 4
            
            polygon = QPolygonF([QPointF(x0, y0), QPointF(x1, y1), QPointF(x2, y2)])
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawPolygon(polygon)
            
        elif self.expression == Expression.SAD:
            x0 = self.shifted_x - self.width // 2
            y0 = self.shifted_y - self.height // 2
            x1 = self.shifted_x + self.width // 2
            y1 = y0
            x2 = x1 if self.is_left else x0
            y2 = self.shifted_y - self.height // 4
            
            polygon = QPolygonF([QPointF(x0, y0), QPointF(x1, y1), QPointF(x2, y2)])
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawPolygon(polygon)
            
        elif self.expression == Expression.DOUBT:
            x0 = self.shifted_x - self.width // 2
            y0 = self.shifted_y - self.height // 2
            x1 = self.shifted_x + self.width // 2
            y1 = self.shifted_y - self.height // 4
            
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawRect(x0, y0, x1 - x0, y1 - y0)


class GirlyEye(BaseEye):
    """Girly anime-style eye"""
    
    def __init__(self, width=84, height=84, is_left=False):
        super().__init__(width, height, is_left)
    
    def draw(self, painter, rect, ctx):
        """Draw girly eye"""
        self.update(painter, rect, ctx)
        self.overwrite_open_ratio()
        
        wink_base_y = self.shifted_y + int((1.0 - self.open_ratio) * self.height / 4)
        thickness = 4
        
        if self.expression == Expression.HAPPY:
            # Happy wink
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 2,
                    wink_base_y + self.height // 8 - self.height // 4,
                    self.width,
                    self.height // 2 + thickness * 2
                )
            )
            
            # Mask
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - (self.width // 2 - thickness),
                    wink_base_y + self.height // 8 + thickness - self.height // 4,
                    self.width - 2 * thickness,
                    self.height // 2 + thickness * 2
                )
            )
            painter.drawRect(
                self.shifted_x - self.width // 2,
                wink_base_y + thickness // 2,
                self.width,
                self.height // 4
            )
            return
        
        # Main eye
        if self.open_ratio > 0.1:
            # Background
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 2,
                    self.shifted_y - self.height // 2,
                    self.width,
                    self.height
                )
            )
            
            # Accent color (simplified - using a slightly different shade)
            painter.setBrush(self.primary_color)
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 2 + thickness,
                    self.shifted_y - self.height // 2 + thickness,
                    self.width - 2 * thickness,
                    self.height - 2 * thickness
                )
            )
            
            # Upper half
            painter.setBrush(self.primary_color)
            painter.drawPie(
                QRectF(
                    self.shifted_x - self.width // 2,
                    self.shifted_y - self.height // 2,
                    self.width,
                    self.height
                ),
                180 * 16, 180 * 16
            )
            
            # Pupil
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 4,
                    self.shifted_y - self.height // 4,
                    self.width // 2,
                    self.height // 2
                )
            )
            
            # Highlight
            from PySide6.QtGui import QColor
            painter.setBrush(QColor(255, 255, 255))
            painter.drawEllipse(
                QRectF(
                    self.shifted_x - self.width // 6 - self.width // 8,
                    self.shifted_y - self.height // 6 - self.height // 8,
                    self.width // 4,
                    self.height // 4
                )
            )
        
        self.draw_eyelid(painter)
    
    def draw_eyelid(self, painter):
        """Draw eyelid"""
        upper_eyelid_y = self.shifted_y - 0.8 * self.height / 2 + (1.0 - self.open_ratio) * self.height * 0.6
        
        # Simplified eyelid
        if self.open_ratio < 0.99:
            mask_top_left_x = self.shifted_x - self.width // 2
            mask_top_left_y = self.shifted_y - 0.75 * self.height
            mask_width = self.width
            mask_height = upper_eyelid_y - mask_top_left_y
            
            painter.setBrush(self.background_color)
            painter.setPen(self.background_color)
            painter.drawRect(
                QRectF(mask_top_left_x, mask_top_left_y, mask_width, mask_height)
            )
            
            # Eyelid line
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawRect(
                QRectF(
                    self.shifted_x - self.width // 2,
                    upper_eyelid_y - 4,
                    self.width,
                    4
                )
            )
    
    def overwrite_open_ratio(self):
        """Modify open ratio based on expression"""
        if self.expression == Expression.DOUBT:
            self.open_ratio = 0.6
        elif self.expression == Expression.SLEEPY:
            self.open_ratio = 0.0


class PinkDemonEye(GirlyEye):
    """Pink demon style eye"""
    pass


class DoggyEye(BaseEye):
    """Doggy style eye"""
    
    def draw(self, painter, rect, ctx):
        """Draw doggy eye"""
        self.update(painter, rect, ctx)
        
        if self.open_ratio == 0:
            # Eye closed
            painter.setBrush(self.primary_color)
            painter.setPen(self.primary_color)
            painter.drawRect(self.center_x - 15, self.center_y - 2, 30, 4)
            return
        
        # Outer eye
        painter.setBrush(self.primary_color)
        painter.setPen(self.primary_color)
        painter.drawEllipse(
            QRectF(self.center_x - 30, self.center_y - 25, 60, 50)
        )
        
        painter.setBrush(self.background_color)
        painter.drawEllipse(
            QRectF(self.center_x - 28, self.center_y - 23, 56, 46)
        )
        
        # Pupil
        painter.setBrush(self.primary_color)
        painter.drawEllipse(
            QRectF(self.shifted_x - 18, self.shifted_y - 18, 36, 36)
        )
        
        # Highlight
        painter.setBrush(self.background_color)
        painter.drawEllipse(
            QRectF(self.shifted_x - 6, self.shifted_y - 6, 6, 6)
        )