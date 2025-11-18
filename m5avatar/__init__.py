"""
M5Avatar Python Package
Avatar animation library with PySide6 rendering
"""

from .avatar import Avatar
from .face import Face
from .expression import Expression
from .color_palette import ColorPalette
from .face_templates import SimpleFace, OmegaFace, GirlyFace, PinkDemonFace, DoggyFace

__version__ = "1.0.0"
__all__ = [
    "Avatar",
    "Face",
    "Expression",
    "ColorPalette",
    "SimpleFace",
    "OmegaFace",
    "GirlyFace",
    "PinkDemonFace",
    "DoggyFace"
]