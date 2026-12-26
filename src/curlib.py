import struct
from PIL import Image, ImageFilter


def add_sticker_outline(img: Image.Image, radius: int = 12) -> Image.Image:
    """Add a white die-cut sticker outline around non-transparent pixels."""
    a = img.getchannel('A')
    w, h = a.size
    f = 2  # dilate at half resolution: visually identical, ~8x faster
    small = a.resize((max(1, w // f), max(1, h // f)), Image.LANCZOS)
    k = max(3, (radius * 2 // f) // 2 * 2 + 1)
    d = small.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(2))
    d = d.point(lambda v: 255 if v >= 40 else int(v * 255 / 40))
    d = d.resize((w, h), Image.LANCZOS)
    white = Image.new('RGBA', img.size, (255, 255, 255, 255))
    white.putalpha(d)
    out = Image.alpha_composite(white, img)
    return out


def trim(img: Image.Image):
    bbox = img.getchannel('A').getbbox()
    if bbox is None:
        return img, (0, 0)
    return img.crop(bbox), (bbox[0], bbox[1])


def fit(cur_area: Image.Image, size: int, pad_ratio: float = 0.02):
    """Scale content into a size×size canvas; return (canvas, scale, offx, offy)."""
    w, h = cur_area.size
    pad = max(1, round(size * pad_ratio))
    scale = (size - 2 * pad) / max(w, h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    if (nw, nh) != (w, h):
        cur_area = cur_area.resize((nw, nh), Image.LANCZOS)
    offx = (size - nw) // 2
    offy = (size - nh) // 2
    canvas = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    canvas.paste(cur_area, (offx, offy), cur_area)
    return canvas, scale, offx, offy


def _xor_and_mask(im: Image.Image):
    w, h = im.size
    px = im.load()
    rows = []
    for y in range(h - 1, -1, -1):
        row = bytearray()
        for x in range(w):
            r, g, b, a = px[x, y]
            row += bytes((b, g, r, a))
        rows.append(bytes(row))
    xor = b''.join(rows)

    row_bytes = ((w + 31) // 32) * 4
    mask_rows = []
    for y in range(h - 1, -1, -1):
        row = bytearray(row_bytes)
        for x in range(w):
            if px[x, y][3] < 128:
                row[x // 8] |= (0x80 >> (x % 8))
        mask_rows.append(bytes(row))
    andm = b''.join(mask_rows)
    return xor, andm


def _dib(im: Image.Image) -> bytes:
    w, h = im.size
    xor, andm = _xor_and_mask(im)
    bih = struct.pack('<IiiHHIIiiII', 40, w, h * 2, 1, 32, 0, len(xor) + len(andm), 0, 0, 0, 0)
    return bih + xor + andm


def make_cur(entries) -> bytes:
    """entries: [(PIL RGBA image, (hotx, hoty)), ...] -> .cur bytes"""
    dirs = b''
    blobs = b''
    offset = 6 + 16 * len(entries)
    for im, (hx, hy) in entries:
        w, h = im.size
        blob = _dib(im)
        dirs += struct.pack('<BBBBHHII', w if w < 256 else 0, h if h < 256 else 0, 0, 0, hx, hy, len(blob), offset)
        blobs += blob
        offset += len(blob)
    return struct.pack('<HHH', 0, 2, len(entries)) + dirs + blobs


def make_ico(entries) -> bytes:
    """entries: [PIL RGBA image, ...] -> .ico bytes (for ANI frames)"""
    dirs = b''
    blobs = b''
    offset = 6 + 16 * len(entries)
    for im in entries:
        w, h = im.size
        blob = _dib(im)
        dirs += struct.pack('<BBBBHHII', w if w < 256 else 0, h if h < 256 else 0, 0, 0, 1, 32, len(blob), offset)
        blobs += blob
        offset += len(blob)
    return struct.pack('<HHH', 0, 1, len(entries)) + dirs + blobs


def _chunk(fourcc: bytes, data: bytes) -> bytes:
    out = fourcc + struct.pack('<I', len(data)) + data
    if len(data) % 2:
        out += b'\x00'
    return out


def make_ani(frames_ico, jiffies_per_frame: int = 6) -> bytes:
    """frames_ico: list of bytes (.ico blob per frame); returns .ani bytes"""
    n = len(frames_ico)
    anih = struct.pack('<IIIIIIIII', 36, n, n, 0, 0, 0, 0, jiffies_per_frame, 0x1)
    fram = b''.join(_chunk(b'icon', b) for b in frames_ico)
    lst = b'LIST' + struct.pack('<I', len(fram) + 4) + b'fram' + fram
    body = b'ACON' + _chunk(b'anih', anih) + lst
    return b'RIFF' + struct.pack('<I', len(body)) + body
