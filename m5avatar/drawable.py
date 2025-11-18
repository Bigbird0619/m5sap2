"""
Drawable base class
"""

from abc import ABC, abstractmethod


class Drawable(ABC):
    """Base class for all drawable components"""
    
    @abstractmethod
    def draw(self, painter, rect, ctx):
        """Draw the component"""
        pass