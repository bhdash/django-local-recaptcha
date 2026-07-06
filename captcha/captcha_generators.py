import random

# ── Math Captcha ──────────────────────────────────────────────

OPS = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
}


def generate_math_captcha():
    op_sym = random.choice(list(OPS.keys()))
    fn = OPS[op_sym]
    if op_sym == '*':
        a = random.randint(2, 12)
        b = random.randint(2, 9)
    elif op_sym == '-':
        a = random.randint(10, 50)
        b = random.randint(1, a)
    else:
        a = random.randint(10, 99)
        b = random.randint(1, 99)
    answer = fn(a, b)
    display = f"{a} {op_sym} {b} = ?"
    return display, answer


# ── Image Captcha (SVG shapes) ────────────────────────────────

SHAPES = ['circle', 'rect', 'triangle']
COLORS = ['red', 'blue', 'green', 'gold']


def _svg_shape(shape, color, size=80):
    center = size // 2
    if shape == 'circle':
        r = size // 3
        return f'<circle cx="{center}" cy="{center}" r="{r}" fill="{color}" stroke="#333" stroke-width="2"/>'
    elif shape == 'rect':
        m = size // 4
        return f'<rect x="{m}" y="{m}" width="{size - 2 * m}" height="{size - 2 * m}" fill="{color}" stroke="#333" stroke-width="2"/>'
    elif shape == 'triangle':
        return f'<polygon points="{center},{size // 5} {size // 5},{size - size // 5} {size - size // 5},{size - size // 5}" fill="{color}" stroke="#333" stroke-width="2"/>'


def _svg_image(shape, color, size=80):
    svg = _svg_shape(shape, color, size)
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
        f'xmlns="http://www.w3.org/2000/svg">{svg}</svg>'
    )


def generate_image_captcha():
    target_shape = random.choice(SHAPES)
    target_color = random.choice(COLORS)
    images = []
    correct_indices = []
    for i in range(9):
        shape = random.choice(SHAPES)
        color = random.choice(COLORS)
        svg = _svg_image(shape, color)
        images.append({'svg': svg, 'shape': shape, 'color': color})
        if shape == target_shape and color == target_color:
            correct_indices.append(str(i))
    if len(correct_indices) < 2:
        return generate_image_captcha()
    challenge_text = f"Select all images containing a {target_color} {target_shape}"
    return images, challenge_text, correct_indices


# ── Word Captcha (reversed word) ──────────────────────────────

WORD_LIST = [
    "python", "django", "captcha", "server", "secure",
    "verify", "human", "input", "safety", "access",
    "bridge", "castle", "desert", "forest", "garden",
    "harbor", "island", "jungle", "knight", "lighthouse",
]


def generate_word_captcha():
    word = random.choice(WORD_LIST)
    display = word[::-1]
    return display, word
