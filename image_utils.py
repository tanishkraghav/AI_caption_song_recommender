from PIL import Image
import numpy as np
from collections import Counter

def dominant_color(image: Image.Image):
    arr = np.array(image.convert("RGB"))
    small = arr[::10, ::10, :]
    pixels = small.reshape(-1, 3)
    tuples = [tuple(p) for p in pixels]
    most = Counter(tuples).most_common(1)
    return most[0][0] if most else (128, 128, 128)

def rgb_to_mood(rgb):
    r, g, b = rgb
    lum = 0.2126*r + 0.7152*g + 0.0722*b
    if lum > 200:
        return "bright, cheerful"
    if lum < 40:
        return "moody, dramatic"
    if r > g and r > b:
        return "warm, passionate"
    if b > r and b > g:
        return "calm, melancholic"
    if g > r and g > b:
        return "fresh, natural"
    return "pleasant, neutral"
