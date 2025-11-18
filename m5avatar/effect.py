"""
Visual effects (sweat, anger marks, hearts, etc.)
"""

import math
from PySide6.QtCore import QRectF, QPointF
from PySide6.QtGui import QPolygonF
from .drawable import Drawable
from .expression import Expression
from .color_palette import ColorPalette


class Effect(Drawable):
    """Visual effects based on expression"""
    
    def draw(self, painter, rect, ctx):
        """Draw effect"""
        cp = ctx.get_color_palette()
        primary_color = cp.get(ColorPalette.COLOR_PRIMARY)
        bg_color = cp.get(ColorPalette.COLOR_BACKGROUND)
        offset = ctx.get_breath()
        exp = ctx.get_expression()
        
        if exp == Expression.DOUBT:
            self.draw_sweat_mark(painter, 290, 110, 7, primary_color, -offset)
        elif exp == Expression.ANGRY:
            self.draw_anger_mark(painter, 280, 50, 12, primary_color, bg_color, offset)
        elif exp == Expression.HAPPY:
            self.draw_heart_mark(painter, 280, 50, 12, primary_color, offset)
        elif exp == Expression.SAD:
            self.draw_chill_mark(painter, 270, 0, 30, primary_color, offset)
        elif exp == Expression.SLEEPY:
            self.draw_bubble_mark(painter, 290, 40, 10, primary_color, offset)
            self.draw_bubble_mark(painter, 270, 52, 6, primary_color, -offset)
    
    def draw_bubble_mark(self, painter, x, y, r, color, offset=0):
        """Draw bubble (zzz)"""
        r = r + int(r * 0.2 * offset)
        painter.setBrush(color)
        painter.setPen(color)
        painter.drawEllipse(QRectF(x - r, y - r, r * 2, r * 2))
        painter.drawEllipse(QRectF(x - r // 4 - r, y - r // 4 - r, r // 2, r // 2))
    
    def draw_sweat_mark(self, painter, x, y, r, color, offset=0):
        """Draw sweat drop"""
        y = y + int(5 * offset)
        r = r + int(r * 0.2 * offset)
        
        painter.setBrush(color)
        painter.setPen(color)
        painter.drawEllipse(QRectF(x - r, y - r, r * 2, r * 2))
        
        # Triangle tail
        a = int((math.sqrt(3) * r) / 2)
        triangle = QPolygonF([
            QPointF(x, y - r * 2),
            QPointF(x - a, y - r * 0.5),
            QPointF(x + a, y - r * 0.5)
        ])
        painter.drawPolygon(triangle)
    
    def draw_chill_mark(self, painter, x, y, r, color, offset=0):
        """Draw chill/cold marks"""
        h = r + int(abs(r * 0.2 * offset))
        
        painter.setBrush(color)
        painter.setPen(color)
        painter.drawRect(x - r // 2, y, 3, h // 2)
        painter.drawRect(x, y, 3, h * 3 // 4)
        painter.drawRect(x + r // 2, y, 3, h)
    
    def draw_anger_mark(self, painter, x, y, r, color, bg_color, offset=0):
        """Draw anger cross mark"""
        r = r + int(abs(r * 0.4 * offset))
        
        # Outer cross
        painter.setBrush(color)
        painter.setPen(color)
        painter.drawRect(x - r // 3, y - r, (r * 2) // 3, r * 2)
        painter.drawRect(x - r, y - r // 3, r * 2, (r * 2) // 3)
        
        # Inner cross (to create outline effect)
        painter.setBrush(bg_color)
        painter.drawRect(x - r // 3 + 2, y - r, ((r * 2) // 3) - 4, r * 2)
        painter.drawRect(x - r, y - r // 3 + 2, r * 2, ((r * 2) // 3) - 4)
    
    def draw_heart_mark(self, painter, x, y, r, color, offset=0):
        """Draw heart"""
        r = r + int(r * 0.4 * offset)
        
        painter.setBrush(color)
        painter.setPen(color)
        
        # Two circles
        painter.drawEllipse(QRectF(x - r // 2 - r // 2, y - r // 2, r, r))
        painter.drawEllipse(QRectF(x + r // 2 - r // 2, y - r // 2, r, r))
        
        # Triangle bottom
        a = int((math.sqrt(2) * r) / 4.0)
        triangle1 = QPolygonF([
            QPointF(x, y),
            QPointF(x - r // 2 - a, y + a),
            QPointF(x + r // 2 + a, y + a)
        ])
        painter.drawPolygon(triangle1)
        
        triangle2 = QPolygonF([
            QPointF(x, y + r // 2 + 2 * a),
            QPointF(x - r // 2 - a, y + a),
            QPointF(x + r // 2 + a, y + a)
        ])
        painter.drawPolygon(triangle2)