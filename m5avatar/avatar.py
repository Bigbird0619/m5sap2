"""
Avatar class - Main controller for avatar animation
"""

import random
import math
from PySide6.QtCore import QTimer, QObject, Signal
from .expression import Expression
from .face import Face
from .draw_context import DrawContext
from .gaze import Gaze
from .color_palette import ColorPalette


class Avatar(QObject):
    """Main Avatar controller"""
    
    drawing_updated = Signal()  # Signal emitted when drawing needs update
    
    def __init__(self, face=None):
        super().__init__()
        self.face = face if face is not None else Face()
        self._is_drawing = False
        self.expression = Expression.NEUTRAL
        self.breath = 0.0
        
        # Eye parameters
        self.left_eye_open_ratio = 1.0
        self.left_gaze_v = 0.0
        self.left_gaze_h = 0.0
        
        self.right_eye_open_ratio = 1.0
        self.right_gaze_v = 0.0
        self.right_gaze_h = 0.0
        
        self.is_auto_blink = True
        
        # Mouth parameters
        self.mouth_open_ratio = 0.0
        
        # Transform parameters
        self.rotation = 0.0
        self.scale = 1.0
        
        # Color palette
        self.palette = ColorPalette()
        
        # Speech
        self.speech_text = ""
        
        # Display parameters
        self.color_depth = 16
        
        # Battery (not used in PC version, but kept for compatibility)
        self.battery_icon_status = 0  # invisible
        self.battery_level = 0
        
        # Timers for animation
        self.facial_timer = QTimer()
        self.facial_timer.timeout.connect(self._facial_loop)
        
        # Animation state
        self.last_saccade_time = 0
        self.last_blink_time = 0
        self.saccade_interval = 1000
        self.blink_interval = 1000
        self.eye_open = True
        self.breath_count = 0
        
    def set_face(self, face):
        """Set the face object"""
        self.face = face
        self.drawing_updated.emit()
    
    def get_face(self):
        """Get the face object"""
        return self.face
    
    def set_expression(self, expression):
        """Set facial expression"""
        self.expression = expression
        self.drawing_updated.emit()
    
    def get_expression(self):
        """Get current expression"""
        return self.expression
    
    def set_breath(self, breath):
        """Set breath value (-1.0 to 1.0)"""
        self.breath = breath
        self.drawing_updated.emit()
    
    def get_breath(self):
        """Get current breath value"""
        return self.breath
    
    def set_rotation(self, radian):
        """Set rotation in radians"""
        self.rotation = radian
        self.drawing_updated.emit()
    
    def set_scale(self, scale):
        """Set scale factor"""
        self.scale = scale
        self.drawing_updated.emit()
    
    def set_position(self, top, left):
        """Set avatar position"""
        self.face.get_bounding_rect().set_position(top, left)
        self.drawing_updated.emit()
    
    def set_color_palette(self, palette):
        """Set color palette"""
        self.palette = palette
        self.drawing_updated.emit()
    
    def get_color_palette(self):
        """Get color palette"""
        return self.palette
    
    def set_mouth_open_ratio(self, ratio):
        """Set mouth open ratio (0.0 to 1.0)"""
        self.mouth_open_ratio = max(0.0, min(1.0, ratio))
        self.drawing_updated.emit()
    
    def set_eye_open_ratio(self, ratio):
        """Set both eyes open ratio"""
        self.set_right_eye_open_ratio(ratio)
        self.set_left_eye_open_ratio(ratio)
    
    def set_left_eye_open_ratio(self, ratio):
        """Set left eye open ratio"""
        self.left_eye_open_ratio = max(0.0, min(1.0, ratio))
        self.drawing_updated.emit()
    
    def get_left_eye_open_ratio(self):
        """Get left eye open ratio"""
        return self.left_eye_open_ratio
    
    def set_right_eye_open_ratio(self, ratio):
        """Set right eye open ratio"""
        self.right_eye_open_ratio = max(0.0, min(1.0, ratio))
        self.drawing_updated.emit()
    
    def get_right_eye_open_ratio(self):
        """Get right eye open ratio"""
        return self.right_eye_open_ratio
    
    def set_is_auto_blink(self, auto_blink):
        """Enable/disable auto blink"""
        self.is_auto_blink = auto_blink
    
    def get_is_auto_blink(self):
        """Get auto blink status"""
        return self.is_auto_blink
    
    def set_right_gaze(self, vertical, horizontal):
        """Set right eye gaze"""
        self.right_gaze_v = max(-1.0, min(1.0, vertical))
        self.right_gaze_h = max(-1.0, min(1.0, horizontal))
        self.drawing_updated.emit()
    
    def get_right_gaze(self):
        """Get right eye gaze"""
        return (self.right_gaze_v, self.right_gaze_h)
    
    def set_left_gaze(self, vertical, horizontal):
        """Set left eye gaze"""
        self.left_gaze_v = max(-1.0, min(1.0, vertical))
        self.left_gaze_h = max(-1.0, min(1.0, horizontal))
        self.drawing_updated.emit()
    
    def get_left_gaze(self):
        """Get left eye gaze"""
        return (self.left_gaze_v, self.left_gaze_h)
    
    def set_gaze(self, vertical, horizontal):
        """Set both eyes gaze"""
        self.set_right_gaze(vertical, horizontal)
        self.set_left_gaze(vertical, horizontal)
    
    def get_gaze(self):
        """Get average gaze"""
        v = (self.left_gaze_v + self.right_gaze_v) * 0.5
        h = (self.left_gaze_h + self.right_gaze_h) * 0.5
        return (v, h)
    
    def set_speech_text(self, text):
        """Set speech text"""
        self.speech_text = text
        self.drawing_updated.emit()
    
    def start(self, color_depth=16):
        """Start avatar animation"""
        if self._is_drawing:
            return
        
        self._is_drawing = True
        self.color_depth = color_depth
        
        # Start facial animation timer (approx 30fps)
        self.facial_timer.start(33)
    
    def stop(self):
        """Stop avatar animation"""
        self._is_drawing = False
        self.facial_timer.stop()
    
    def is_drawing(self):
        """Check if avatar is drawing"""
        return self._is_drawing
    
    def draw(self, painter, width, height):
        """Draw the avatar"""
        if not self._is_drawing:
            return
        
        # Create draw context
        right_gaze = Gaze(self.right_gaze_v, self.right_gaze_h)
        left_gaze = Gaze(self.left_gaze_v, self.left_gaze_h)
        
        ctx = DrawContext(
            expression=self.expression,
            breath=self.breath,
            palette=self.palette,
            right_gaze=right_gaze,
            right_eye_open_ratio=self.right_eye_open_ratio,
            left_gaze=left_gaze,
            left_eye_open_ratio=self.left_eye_open_ratio,
            mouth_open_ratio=self.mouth_open_ratio,
            speech_text=self.speech_text,
            rotation=self.rotation,
            scale=self.scale,
            color_depth=self.color_depth
        )
        
        # Draw face
        self.face.draw(painter, width, height, ctx)
    
    def _facial_loop(self):
        """Facial animation loop"""
        from PySide6.QtCore import QDateTime
        
        current_time = QDateTime.currentMSecsSinceEpoch()
        
        # Saccadic eye movements
        if current_time - self.last_saccade_time > self.saccade_interval:
            vertical = random.random() * 2 - 1
            horizontal = random.random() * 2 - 1
            self.set_right_gaze(vertical, horizontal)
            self.set_left_gaze(vertical, horizontal)
            self.saccade_interval = 500 + random.randint(0, 2000)
            self.last_saccade_time = current_time
        
        # Auto blink
        if self.is_auto_blink:
            if current_time - self.last_blink_time > self.blink_interval:
                if self.eye_open:
                    self.set_eye_open_ratio(1.0)
                    self.blink_interval = 2500 + random.randint(0, 2000)
                else:
                    self.set_eye_open_ratio(0.0)
                    self.blink_interval = 300 + random.randint(0, 200)
                self.eye_open = not self.eye_open
                self.last_blink_time = current_time
        
        # Breathing animation
        self.breath_count = (self.breath_count + 1) % 100
        breath = math.sin(self.breath_count * 2 * math.pi / 100.0)
        self.set_breath(breath)