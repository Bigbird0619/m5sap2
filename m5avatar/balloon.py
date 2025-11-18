"""
Speech balloon component
"""

from PySide6.QtCore import QRectF, QPointF
from PySide6.QtGui import QPolygonF, QFont
from .drawable import Drawable
from .color_palette import ColorPalette


class Balloon(Drawable):
    """Speech balloon for text display"""
    
    def draw(self, painter, rect, ctx):
        """Draw speech balloon"""
        text = ctx.get_speech_text()
        if not text:
            return
        
        cp = ctx.get_color_palette()
        primary_color = cp.get(ColorPalette.COLOR_BALLOON_FOREGROUND)
        background_color = cp.get(ColorPalette.COLOR_BALLOON_BACKGROUND)
        
        cx = 240
        cy = 220
        
        # Calculate text size
        font = QFont("Arial", 16)
        painter.setFont(font)
        fm = painter.fontMetrics()
        text_width = fm.horizontalAdvance(text)
        text_height = fm.height()
        
        # Draw balloon ellipse
        painter.setBrush(primary_color)
        painter.setPen(primary_color)
        painter.drawEllipse(
            QRectF(cx - 20 - (text_width + 2) // 2, cy - text_height - 2,
                   text_width + 2, text_height * 2 + 4)
        )
        
        # Draw tail triangle
        tail = QPolygonF([
            QPointF(cx - 62, cy - 42),
            QPointF(cx - 8, cy - 10),
            QPointF(cx - 41, cy - 8)
        ])
        painter.drawPolygon(tail)
        
        # Draw inner balloon
        painter.setBrush(background_color)
        painter.setPen(background_color)
        painter.drawEllipse(
            QRectF(cx - 20 - text_width // 2, cy - text_height,
                   text_width, text_height * 2)
        )
        
        # Draw inner tail
        inner_tail = QPolygonF([
            QPointF(cx - 60, cy - 40),
            QPointF(cx - 10, cy - 10),
            QPointF(cx - 40, cy - 10)
        ])
        painter.drawPolygon(inner_tail)
        
        # Draw text
        painter.setPen(primary_color)
        painter.drawText(
            QRectF(cx - 20 - text_width // 2, cy - text_height // 2,
                   text_width * 2, text_height),
            text
        )