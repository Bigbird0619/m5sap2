"""
Face class - Composite face with all drawable components
"""

from PySide6.QtGui import QPainter, QPixmap, QTransform
from PySide6.QtCore import Qt
from .bounding_rect import BoundingRect
from .mouths import RectMouth
from .eyes import EllipseEye
from .eyebrows import EllipseEyebrow
from .balloon import Balloon
from .effect import Effect
from .battery_icon import BatteryIcon


class Face:
    """Face composed of drawable parts"""
    
    def __init__(self, mouth=None, mouth_pos=None, 
                 eye_r=None, eye_r_pos=None,
                 eye_l=None, eye_l_pos=None,
                 eyebrow_r=None, eyebrow_r_pos=None,
                 eyebrow_l=None, eyebrow_l_pos=None,
                 bounding_rect=None):
        
        # Default components if not provided
        self.mouth = mouth if mouth is not None else RectMouth(50, 90, 4, 60)
        self.mouth_pos = mouth_pos if mouth_pos is not None else BoundingRect(148, 163, 0, 0)
        
        self.eye_r = eye_r if eye_r is not None else EllipseEye(16, 16, False)
        self.eye_r_pos = eye_r_pos if eye_r_pos is not None else BoundingRect(93, 90, 0, 0)
        
        self.eye_l = eye_l if eye_l is not None else EllipseEye(16, 16, True)
        self.eye_l_pos = eye_l_pos if eye_l_pos is not None else BoundingRect(96, 230, 0, 0)
        
        self.eyebrow_r = eyebrow_r if eyebrow_r is not None else EllipseEyebrow(32, 0, False)
        self.eyebrow_r_pos = eyebrow_r_pos if eyebrow_r_pos is not None else BoundingRect(67, 96, 0, 0)
        
        self.eyebrow_l = eyebrow_l if eyebrow_l is not None else EllipseEyebrow(32, 0, True)
        self.eyebrow_l_pos = eyebrow_l_pos if eyebrow_l_pos is not None else BoundingRect(72, 230, 0, 0)
        
        self.bounding_rect = bounding_rect if bounding_rect is not None else BoundingRect(0, 0, 320, 240)
        
        # Additional components
        self.balloon = Balloon()
        self.effect = Effect()
        self.battery_icon = BatteryIcon()
    
    def set_mouth(self, mouth):
        """Set mouth component"""
        self.mouth = mouth
    
    def set_left_eye(self, eye):
        """Set left eye component"""
        self.eye_l = eye
    
    def set_right_eye(self, eye):
        """Set right eye component"""
        self.eye_r = eye
    
    def get_mouth(self):
        """Get mouth component"""
        return self.mouth
    
    def get_left_eye(self):
        """Get left eye component"""
        return self.eye_l
    
    def get_right_eye(self):
        """Get right eye component"""
        return self.eye_r
    
    def get_bounding_rect(self):
        """Get bounding rectangle"""
        return self.bounding_rect
    
    def draw(self, painter, width, height, ctx):
        """Draw the complete face"""
        breath = min(1.0, ctx.get_breath())
        
        # Draw each component with breath offset
        # Mouth
        rect = BoundingRect(
            self.mouth_pos.get_top() + int(breath * 3),
            self.mouth_pos.get_left(),
            0, 0
        )
        self.mouth.draw(painter, rect, ctx)
        
        # Right eye
        rect = BoundingRect(
            self.eye_r_pos.get_top() + int(breath * 3),
            self.eye_r_pos.get_left(),
            0, 0
        )
        self.eye_r.draw(painter, rect, ctx)
        
        # Left eye
        rect = BoundingRect(
            self.eye_l_pos.get_top() + int(breath * 3),
            self.eye_l_pos.get_left(),
            0, 0
        )
        self.eye_l.draw(painter, rect, ctx)
        
        # Right eyebrow
        rect = BoundingRect(
            self.eyebrow_r_pos.get_top() + int(breath * 3),
            self.eyebrow_r_pos.get_left(),
            0, 0
        )
        self.eyebrow_r.draw(painter, rect, ctx)
        
        # Left eyebrow
        rect = BoundingRect(
            self.eyebrow_l_pos.get_top() + int(breath * 3),
            self.eyebrow_l_pos.get_left(),
            0, 0
        )
        self.eyebrow_l.draw(painter, rect, ctx)
        
        # Balloon (speech)
        self.balloon.draw(painter, BoundingRect(), ctx)
        
        # Effect
        self.effect.draw(painter, BoundingRect(), ctx)
        
        # Battery icon
        self.battery_icon.draw(painter, BoundingRect(), ctx)