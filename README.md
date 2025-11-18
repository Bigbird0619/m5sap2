# M5Avatar Python

A Python port of the M5Avatar library with PySide6 UI for PC-based avatar animation.

## Overview

M5Avatar Python is a complete Python implementation of the popular M5Avatar library originally designed for M5Stack devices. This version uses PySide6 for rendering, allowing you to run avatar animations on your PC with full interactive control.

## Features

- **Multiple Face Styles**: SimpleFace, OmegaFace, GirlyFace, PinkDemonFace, DoggyFace
- **Rich Expressions**: Neutral, Happy, Angry, Sad, Doubt, Sleepy
- **Eye Control**: Independent left/right eye control, auto-blink, gaze tracking
- **Mouth Animation**: Adjustable open ratio for speaking effects
- **Visual Effects**: Automatic effects based on expressions (hearts, anger marks, sweat drops, etc.)
- **Smooth Animation**: ~30fps with breathing and saccadic eye movements
- **Transform Controls**: Scale and rotation support
- **Color Customization**: Customizable color palettes

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from PySide6.QtWidgets import QApplication
from m5avatar import Avatar, SimpleFace, Expression
import sys

app = QApplication(sys.argv)

# Create avatar
avatar = Avatar(SimpleFace())
avatar.start()

# Control the avatar
avatar.set_expression(Expression.HAPPY)
avatar.set_scale(1.5)

app.exec()
```

## Running the Demo

```bash
python main.py
```

The demo application provides a full UI with controls for:
- Face style selection
- Expression buttons
- Eye open ratio slider
- Auto-blink toggle
- Gaze control (horizontal/vertical)
- Mouth open ratio
- Scale and rotation controls
- Real-time FPS display

## Usage Examples

### Basic Avatar Setup

```python
from m5avatar import Avatar, OmegaFace, Expression

# Create avatar with Omega face
avatar = Avatar(OmegaFace())
avatar.start()

# Change expression
avatar.set_expression(Expression.HAPPY)

# Control eyes
avatar.set_eye_open_ratio(0.8)
avatar.set_gaze(0.5, -0.3)  # Look up and left

# Control mouth
avatar.set_mouth_open_ratio(0.5)

# Transform
avatar.set_scale(1.2)
avatar.set_rotation(0.1)  # radians
```

### Custom Color Palette

```python
from m5avatar import ColorPalette
from PySide6.QtGui import QColor

palette = ColorPalette()
palette.set(ColorPalette.COLOR_PRIMARY, QColor(255, 100, 100))
palette.set(ColorPalette.COLOR_BACKGROUND, QColor(0, 0, 50))

avatar.set_color_palette(palette)
```

### Auto-Blink Control

```python
# Disable auto-blink for manual control
avatar.set_is_auto_blink(False)

# Manually control eyes
avatar.set_left_eye_open_ratio(0.0)  # Close left eye
avatar.set_right_eye_open_ratio(1.0)  # Open right eye
```

## API Reference

### Avatar Class

**Main Methods:**
- `start(color_depth=16)`: Start animation
- `stop()`: Stop animation
- `set_expression(expr)`: Set facial expression
- `set_face(face)`: Change face style
- `set_gaze(vertical, horizontal)`: Set both eyes gaze direction
- `set_eye_open_ratio(ratio)`: Set both eyes open ratio (0.0-1.0)
- `set_mouth_open_ratio(ratio)`: Set mouth open ratio (0.0-1.0)
- `set_scale(scale)`: Set display scale
- `set_rotation(radians)`: Set rotation angle
- `set_is_auto_blink(enabled)`: Enable/disable auto-blink

### Face Templates

- **SimpleFace**: Basic face with ellipse eyes (o_o)
- **OmegaFace**: Face with omega-shaped mouth (OωO)
- **GirlyFace**: Anime-style face with detailed eyes
- **PinkDemonFace**: Pink demon character style
- **DoggyFace**: Cute dog-style face

### Expressions

- `Expression.NEUTRAL`: Default neutral expression
- `Expression.HAPPY`: Happy with smile
- `Expression.ANGRY`: Angry with furrowed brows
- `Expression.SAD`: Sad expression
- `Expression.DOUBT`: Doubtful with sweat drop
- `Expression.SLEEPY`: Sleepy with bubbles

## Architecture

The library is organized into modular components:

```
m5avatar/
├── avatar.py          # Main Avatar controller
├── face.py            # Face composition
├── eyes.py            # Eye components (Ellipse, Girly, etc.)
├── eyebrows.py        # Eyebrow components
├── mouths.py          # Mouth components
├── expression.py      # Expression enum
├── gaze.py           # Gaze direction
├── color_palette.py  # Color management
├── draw_context.py   # Drawing state
├── drawable.py       # Base drawable interface
├── drawing_utils.py  # Geometry utilities
├── balloon.py        # Speech balloon
├── effect.py         # Visual effects
├── battery_icon.py   # Battery icon
├── canvas.py         # PySide6 rendering
└── face_templates.py # Pre-configured faces
```

## Performance

- Target: 30 FPS
- Typical performance on modern PC: 30-60 FPS
- Smooth animation with breathing and eye movements
- Efficient rendering using PySide6's hardware acceleration

## Differences from Original C++ Version

- **Platform**: PC instead of M5Stack embedded device
- **Rendering**: PySide6/Qt instead of M5GFX/LovyanGFX
- **Threading**: QTimer instead of FreeRTOS tasks
- **No TTS**: Text-to-speech features not included (PC version)
- **Battery Icon**: Not functional in PC version (kept for API compatibility)

## Requirements

- Python 3.8+
- PySide6 6.6.0+
- NumPy 1.24.0+ (for geometry calculations)

## License

This project maintains the same MIT license as the original M5Avatar library.

## Credits

Original M5Avatar library by Shinya Ishikawa (meganetaaan)
Python port with PySide6 adaptation

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## Changelog

### Version 1.0.0
- Initial Python port
- All face styles implemented
- All expressions working
- Interactive demo application
- Complete API compatibility with original