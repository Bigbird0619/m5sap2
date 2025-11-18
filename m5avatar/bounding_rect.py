"""
BoundingRect class for positioning and sizing
"""


class BoundingRect:
    """Rectangle for bounding and positioning"""
    
    def __init__(self, top=0, left=0, width=0, height=0):
        self.top = top
        self.left = left
        self.width = width
        self.height = height
    
    def get_top(self):
        return self.top
    
    def get_left(self):
        return self.left
    
    def get_right(self):
        return self.left + self.width
    
    def get_bottom(self):
        return self.top + self.height
    
    def get_center_x(self):
        return self.left + self.width // 2
    
    def get_center_y(self):
        return self.top + self.height // 2
    
    def get_width(self):
        return self.width
    
    def get_height(self):
        return self.height
    
    def set_position(self, top, left):
        self.top = top
        self.left = left
    
    def set_size(self, width, height):
        self.width = width
        self.height = height