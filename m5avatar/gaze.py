"""
Gaze class for eye direction
"""


class Gaze:
    """Eye gaze direction"""
    
    def __init__(self, vertical=0.0, horizontal=0.0):
        self.v = vertical
        self.h = horizontal
    
    def get_vertical(self):
        return self.v
    
    def get_horizontal(self):
        return self.h