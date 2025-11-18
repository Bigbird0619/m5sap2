"""
Drawing utility functions
"""

import math
from PySide6.QtCore import QPointF
from PySide6.QtGui import QPolygonF


def rotate_point(x, y, angle):
    """Rotate point around origin"""
    tmp_x = x * math.cos(angle) - y * math.sin(angle)
    tmp_y = x * math.sin(angle) + y * math.cos(angle)
    return tmp_x, tmp_y


def rotate_point_around(x, y, angle, cx, cy):
    """Rotate point around center point"""
    tmp_x = x - cx
    tmp_y = y - cy
    tmp_x, tmp_y = rotate_point(tmp_x, tmp_y, angle)
    return tmp_x + cx, tmp_y + cy


def fill_rotated_rect(painter, cx, cy, w, h, angle, color):
    """Draw filled rotated rectangle"""
    top_left_x = cx - w / 2
    top_left_y = cy - h / 2
    top_right_x = cx + w / 2
    top_right_y = cy - h / 2
    bottom_left_x = cx - w / 2
    bottom_left_y = cy + h / 2
    bottom_right_x = cx + w / 2
    bottom_right_y = cy + h / 2
    
    # Rotate vertices
    top_left_x, top_left_y = rotate_point_around(top_left_x, top_left_y, angle, cx, cy)
    top_right_x, top_right_y = rotate_point_around(top_right_x, top_right_y, angle, cx, cy)
    bottom_left_x, bottom_left_y = rotate_point_around(bottom_left_x, bottom_left_y, angle, cx, cy)
    bottom_right_x, bottom_right_y = rotate_point_around(bottom_right_x, bottom_right_y, angle, cx, cy)
    
    # Draw polygon
    polygon = QPolygonF([
        QPointF(top_left_x, top_left_y),
        QPointF(top_right_x, top_right_y),
        QPointF(bottom_right_x, bottom_right_y),
        QPointF(bottom_left_x, bottom_left_y)
    ])
    
    painter.setBrush(color)
    painter.setPen(color)
    painter.drawPolygon(polygon)


def fill_rect_rotated_around(painter, top_left_x, top_left_y, 
                             bottom_right_x, bottom_right_y,
                             angle, cx, cy, color):
    """Draw filled rectangle rotated around center"""
    top_right_x = bottom_right_x
    top_right_y = top_left_y
    bottom_left_x = top_left_x
    bottom_left_y = bottom_right_y
    
    # Rotate vertices
    top_left_x, top_left_y = rotate_point_around(top_left_x, top_left_y, angle, cx, cy)
    top_right_x, top_right_y = rotate_point_around(top_right_x, top_right_y, angle, cx, cy)
    bottom_left_x, bottom_left_y = rotate_point_around(bottom_left_x, bottom_left_y, angle, cx, cy)
    bottom_right_x, bottom_right_y = rotate_point_around(bottom_right_x, bottom_right_y, angle, cx, cy)
    
    # Draw polygon
    polygon = QPolygonF([
        QPointF(top_left_x, top_left_y),
        QPointF(top_right_x, top_right_y),
        QPointF(bottom_right_x, bottom_right_y),
        QPointF(bottom_left_x, bottom_left_y)
    ])
    
    painter.setBrush(color)
    painter.setPen(color)
    painter.drawPolygon(polygon)