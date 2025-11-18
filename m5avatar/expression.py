"""
Expression enum
"""

from enum import Enum


class Expression(Enum):
    """Facial expressions"""
    HAPPY = "happy"
    ANGRY = "angry"
    SAD = "sad"
    DOUBT = "doubt"
    SLEEPY = "sleepy"
    NEUTRAL = "neutral"