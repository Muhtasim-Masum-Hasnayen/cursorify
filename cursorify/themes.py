"""Procedurally generated cursor themes.

Every .cur file is built in pure Python (no image libraries), so the
application never downloads or ships binary assets.
"""
import os
import struct

SIZE = 32
HOTSPOT = (0, 0)

# Arrow outline on a 32x32 grid, as (x, y) points.
_ARROW = [(0, 0), (0, 22), (6, 17), (10, 26), (14, 24), (10, 15), (17, 15)]

# Windows cursor role -> registry value name in HKCU\Control Panel\Cursors.
ROLES = {
    "Normal Select": "Arrow",
    "Help Select": "Help",
    "Working in Background": "AppStarting",
    "Busy": "Wait",
    "Precision Select": "Crosshair",
    "Text Select": "IBeam",
    "Handwriting": "NWPen",
    "Unavailable": "No",
    "Vertical Resize": "SizeNS",
    "Horizontal Resize": "SizeWE",
    "Diagonal Resize 1": "SizeNWSE",
    "Diagonal Resize 2": "SizeNESW",
    "Move": "SizeAll",
    "Alternate Select": "UpArrow",
    "Link Select": "Hand",
    "Location Select": "Pin",
    "Person Select": "Person",
}

THEMES = {
    "Midnight": {"fill": (24, 24, 36), "outline": (230, 230, 255)},
    "Minimal White": {"fill": (255, 255, 255), "outline": (40, 40, 40)},
    "Neon": {"fill": (0, 255, 200), "outline": (255, 0, 200)},
    "Pixel": {"fill": (255, 220, 0), "outline": (0, 0, 0)},
    "Bangladesh Edition": {"fill": (0, 106, 78), "outline": (244, 42, 65)},
}


def theme_names():
    return list(THEMES)


def _inside(x, y, poly):
    """Point-in-polygon test using the pixel center."""
    px, py = x + 0.5, y + 0.5
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def _pixels(theme):
    colors = THEMES[theme]
    grid = [[None] * SIZE for _ in range(SIZE)]
    for y in range(SIZE):
        for x in range(SIZE):
            if _inside(x, y, _ARROW):
                edge = any(not _inside(x + dx, y + dy, _ARROW)
                           for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                grid[y][x] = colors["outline"] if edge else colors["fill"]
    return grid


def preview_rgba(theme):
    """Return raw RGBA bytes (top-down) for a Qt QImage preview."""
    out = bytearray()
    for row in _pixels(theme):
        for c in row:
            r, g, b = c if c else (0, 0, 0)
            out += bytes((r, g, b, 255 if c else 0))
    return bytes(out)


def _cur_bytes(theme):
    grid = _pixels(theme)
    w = h = SIZE
    and_row = ((w + 31) // 32) * 4
    image_size = 40 + w * h * 4 + and_row * h
    out = bytearray(struct.pack("<HHH", 0, 2, 1))  # ICONDIR: type 2 = cursor
    out += struct.pack("<BBBBHHII", w, h, 0, 0, HOTSPOT[0], HOTSPOT[1],
                       image_size, 6 + 16)
    out += struct.pack("<IiiHHIIiiII", 40, w, h * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    for y in reversed(range(h)):  # BMP rows are bottom-up, BGRA
        for c in grid[y]:
            r, g, b = c if c else (0, 0, 0)
            out += bytes((b, g, r, 255 if c else 0))
    out += bytes(and_row * h)  # AND mask (unused with alpha)
    return bytes(out)


def write_theme(theme, folder):
    """Write one .cur per Windows role. Returns {registry_value: path}."""
    os.makedirs(folder, exist_ok=True)
    data = _cur_bytes(theme)
    paths = {}
    for reg_name in ROLES.values():
        path = os.path.join(folder, reg_name + ".cur")
        with open(path, "wb") as f:
            f.write(data)
        validate_cur(path)
        paths[reg_name] = path
    return paths


def validate_cur(path):
    """Raise ValueError if the file is not a structurally valid .cur."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 22:
        raise ValueError(f"{path} is too short to be a cursor")
    reserved, ctype, count = struct.unpack_from("<HHH", data, 0)
    if reserved != 0 or ctype != 2 or count < 1:
        raise ValueError(f"{path} is not a valid .cur file")
    w, h, _, _, hx, hy, size, offset = struct.unpack_from("<BBBBHHII", data, 6)
    if size < 40 or offset + size > len(data):
        raise ValueError(f"{path} is truncated")
    if hx >= w or hy >= h:
        raise ValueError(f"{path} has a hotspot outside the image")
    return True
