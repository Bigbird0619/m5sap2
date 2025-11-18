"""
Battery icon component
"""

from PySide6.QtCore import QRectF
from .drawable import Drawable
from .color_palette import ColorPalette


class BatteryIcon(Drawable):
    """Battery status icon"""
    
    def draw(self, painter, rect, ctx):
        """Draw battery icon (currently not used in PC version)"""
        # This is kept for API compatibility but typically not displayed on PC
        pass