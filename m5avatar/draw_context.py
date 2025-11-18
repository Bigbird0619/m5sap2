"""
DrawContext class - Contains all drawing state
"""

from .expression import Expression
from .gaze import Gaze


class DrawContext:
    """Context containing all drawing parameters"""
    
    def __init__(self, expression=Expression.NEUTRAL, breath=0.0, palette=None,
                 right_gaze=None, right_eye_open_ratio=1.0,
                 left_gaze=None, left_eye_open_ratio=1.0,
                 mouth_open_ratio=0.0, speech_text="",
                 rotation=0.0, scale=1.0, color_depth=16):
        
        self.expression = expression
        self.breath = breath
        self.palette = palette
        self.right_gaze = right_gaze if right_gaze is not None else Gaze()
        self.right_eye_open_ratio = right_eye_open_ratio
        self.left_gaze = left_gaze if left_gaze is not None else Gaze()
        self.left_eye_open_ratio = left_eye_open_ratio
        self.mouth_open_ratio = mouth_open_ratio
        self.speech_text = speech_text
        self.rotation = rotation
        self.scale = scale
        self.color_depth = color_depth
    
    def get_expression(self):
        return self.expression
    
    def get_breath(self):
        return self.breath
    
    def get_color_palette(self):
        return self.palette
    
    def get_right_gaze(self):
        return self.right_gaze
    
    def get_right_eye_open_ratio(self):
        return self.right_eye_open_ratio
    
    def get_left_gaze(self):
        return self.left_gaze
    
    def get_left_eye_open_ratio(self):
        return self.left_eye_open_ratio
    
    def get_mouth_open_ratio(self):
        return self.mouth_open_ratio
    
    def get_speech_text(self):
        return self.speech_text
    
    def get_rotation(self):
        return self.rotation
    
    def get_scale(self):
        return self.scale
    
    def get_color_depth(self):
        return self.color_depth