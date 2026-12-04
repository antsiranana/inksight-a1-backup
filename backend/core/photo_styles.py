"""Server-side photo presets producing the existing e-ink color indices."""
from PIL import Image, ImageOps
from . import native_dither
from .config import EINK_4COLOR_PALETTE


def prepare_photo_style(image: Image.Image, style: str) -> Image.Image:
    if style == "sepia":
        return ImageOps.colorize(image.convert("L"), (0, 0, 0), (255, 255, 255),
                                mid=(205, 115, 35), midpoint=145)
    if style != "natural":
        return image
    # Blend cool colors toward luminance while preserving original warm colors.
    # Pillow channel operations keep this preparation out of Python pixel loops.
    hue = image.convert("HSV").getchannel("H")
    warmth = hue.point([
        round(255 * max(0, 1 - min(abs(h - 21), 256 - abs(h - 21)) / 64))
        for h in range(256)
    ])
    cool = Image.blend(image, image.convert("L").convert("RGB"), 0.45)
    return Image.composite(image, cool, warmth)


def quantize_gray(image: Image.Image, colors: int, style: str) -> Image.Image:
    gray = ImageOps.autocontrast(image.convert("L"), cutoff=0.5)
    mono = (native_dither.atkinson_bw(gray) if style == "gray_atkinson"
            else gray.convert("1", dither=Image.Dither.FLOYDSTEINBERG))
    if colors < 3:
        return mono
    # Explicit 0/1 indices prevent a later RGB quantization from adding red/yellow.
    indices = mono.convert("L").point([0] * 128 + [1] * 128)
    result = Image.frombytes("P", mono.size, indices.tobytes())
    result.putpalette(EINK_4COLOR_PALETTE + [0] * (768 - len(EINK_4COLOR_PALETTE)))
    return result
