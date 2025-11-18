"""
Pre-configured face templates
"""

from .face import Face
from .mouths import RectMouth, OmegaMouth, UShapeMouth, DoggyMouth
from .eyes import EllipseEye, GirlyEye, PinkDemonEye, DoggyEye
from .eyebrows import EllipseEyebrow, BowEyebrow, RectEyebrow
from .bounding_rect import BoundingRect


class SimpleFace(Face):
    """Simple face (o_o)"""
    
    def __init__(self):
        super().__init__(
            mouth=RectMouth(50, 90, 4, 60),
            mouth_pos=BoundingRect(148, 163, 0, 0),
            eye_r=EllipseEye(16, 16, False),
            eye_r_pos=BoundingRect(93, 90, 0, 0),
            eye_l=EllipseEye(16, 16, True),
            eye_l_pos=BoundingRect(96, 230, 0, 0),
            eyebrow_r=EllipseEyebrow(0, 0, False),
            eyebrow_r_pos=BoundingRect(67, 96, 0, 0),
            eyebrow_l=EllipseEyebrow(0, 0, True),
            eyebrow_l_pos=BoundingRect(72, 230, 0, 0),
            bounding_rect=BoundingRect(0, 0, 320, 240)
        )


class OmegaFace(Face):
    """Omega face (OωO)"""
    
    def __init__(self):
        super().__init__(
            mouth=OmegaMouth(),
            mouth_pos=BoundingRect(225, 160, 0, 0),
            eye_r=EllipseEye(36, 70, False),
            eye_r_pos=BoundingRect(165, 84, 0, 0),
            eye_l=EllipseEye(36, 70, True),
            eye_l_pos=BoundingRect(165, 238, 0, 0),
            eyebrow_r=EllipseEyebrow(0, 0, False),
            eyebrow_r_pos=BoundingRect(67, 96, 0, 0),
            eyebrow_l=EllipseEyebrow(0, 0, True),
            eyebrow_l_pos=BoundingRect(72, 230, 0, 0),
            bounding_rect=BoundingRect(0, 0, 320, 240)
        )


class GirlyFace(Face):
    """Girly anime-style face"""
    
    def __init__(self):
        super().__init__(
            mouth=UShapeMouth(44, 44, 0, 16),
            mouth_pos=BoundingRect(222, 160, 0, 0),
            eye_r=GirlyEye(84, 84, False),
            eye_r_pos=BoundingRect(163, 64, 0, 0),
            eye_l=GirlyEye(84, 84, True),
            eye_l_pos=BoundingRect(163, 256, 0, 0),
            eyebrow_r=EllipseEyebrow(36, 20, False),
            eyebrow_r_pos=BoundingRect(107, 102, 0, 0),
            eyebrow_l=EllipseEyebrow(36, 20, True),
            eyebrow_l_pos=BoundingRect(107, 218, 0, 0),
            bounding_rect=BoundingRect(0, 0, 320, 240)
        )


class PinkDemonFace(Face):
    """Pink demon style face"""
    
    def __init__(self):
        super().__init__(
            mouth=UShapeMouth(64, 64, 0, 16),
            mouth_pos=BoundingRect(214, 160, 0, 0),
            eye_r=PinkDemonEye(52, 134, False),
            eye_r_pos=BoundingRect(134, 106, 0, 0),
            eye_l=PinkDemonEye(52, 134, True),
            eye_l_pos=BoundingRect(134, 218, 0, 0),
            eyebrow_r=EllipseEyebrow(15, 0, False),
            eyebrow_r_pos=BoundingRect(67, 96, 0, 0),
            eyebrow_l=EllipseEyebrow(15, 0, True),
            eyebrow_l_pos=BoundingRect(72, 230, 0, 0),
            bounding_rect=BoundingRect(0, 0, 320, 240)
        )


class DoggyFace(Face):
    """Doggy style face"""
    
    def __init__(self):
        super().__init__(
            mouth=DoggyMouth(50, 90, 4, 60),
            mouth_pos=BoundingRect(168, 163, 0, 0),
            eye_r=DoggyEye(36, 70, False),
            eye_r_pos=BoundingRect(103, 80, 0, 0),
            eye_l=DoggyEye(36, 70, True),
            eye_l_pos=BoundingRect(106, 240, 0, 0),
            eyebrow_r=RectEyebrow(15, 2, False),
            eyebrow_r_pos=BoundingRect(67, 96, 0, 0),
            eyebrow_l=RectEyebrow(15, 2, True),
            eyebrow_l_pos=BoundingRect(72, 230, 0, 0),
            bounding_rect=BoundingRect(0, 0, 320, 240)
        )