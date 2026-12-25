import json, os
from PIL import Image
from curlib import add_sticker_outline, trim, fit, make_cur, make_ani

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

manifest = json.load(open('out/svg/manifest.json', encoding='utf-8'))

DIST = 'dist'
CURDIR = os.path.join(DIST, 'MisakaMikoto_Cursors', 'cursors')
os.makedirs(CURDIR, exist_ok=True)
PREV = os.path.join(DIST, 'MisakaMikoto_Cursors', 'preview')
os.makedirs(PREV, exist_ok=True)
P64 = os.path.join('out', 'prev64')
os.makedirs(P64, exist_ok=True)

SIZES = [32, 48, 64, 96]
NAME_MAP = {
    'arrow': 'arrow.cur', 'help': 'help.cur', 'appstarting': 'appstarting.cur',
    'crosshair': 'crosshair.cur', 'ibeam': 'ibeam.cur', 'nwpen': 'nwpen.cur',
    'no': 'no.cur', 'sizens': 'sizens.cur', 'sizewe': 'sizewe.cur',
    'sizenwse': 'sizenwse.cur', 'sizenesw': 'sizenesw.cur', 'sizeall': 'sizeall.cur',
    'uparrow': 'uparrow.cur', 'hand': 'hand.cur', 'pin': 'pin.cur', 'person': 'person.cur',
}
ORDER = ['arrow', 'help', 'appstarting', 'crosshair', 'ibeam', 'nwpen', 'no',
         'sizens', 'sizewe', 'sizenwse', 'sizenesw', 'sizeall', 'uparrow', 'hand', 'pin', 'person']

ANISIZES = [32, 48, 64]
ANI_FRAME_LIMIT = 65536  # ANI icon chunk offsets are 16-bit; keep each frame well below 64 KiB


def prep(name, out_png_name=None):
    img = Image.open(f'out/png/{name}.png').convert('RGBA')
    img = add_sticker_outline(img)
    area, (x0, y0) = trim(img)
    if out_png_name:
        canvas, scale, offx, offy = fit(area, 512, pad_ratio=0.03)
        canvas.save(os.path.join(PREV, out_png_name))
    return area, (x0, y0)


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


# ---- static cursors ----
hotspots = {}
for name in ORDER:
    st = manifest['states'][name]
    hx, hy = st['hot'][0] * 2, st['hot'][1] * 2
    area, (x0, y0) = prep(name, f'{name}.png')
    entries = []
    hs = {}
    for size in SIZES:
        canvas, scale, offx, offy = fit(area, size)
        hx_t = clamp(round(offx + (hx - x0) * scale), 0, size - 1)
        hy_t = clamp(round(offy + (hy - y0) * scale), 0, size - 1)
        entries.append((canvas, (hx_t, hy_t)))
        hs[size] = (hx_t, hy_t)
        d = os.path.join('out', f'prev{size}')
        os.makedirs(d, exist_ok=True)
        canvas.save(os.path.join(d, f'{name}.png'))
    blob = make_cur(entries)
    open(os.path.join(CURDIR, NAME_MAP[name]), 'wb').write(blob)
    _, pscale, pox, poy = fit(area, 512, pad_ratio=0.03)
    hs['preview'] = [round(pox + (hx - x0) * pscale), round(poy + (hy - y0) * pscale)]
    hotspots[name] = hs
    print('cur', NAME_MAP[name], len(blob), 'bytes; hotspot@96', hs[96])

# ---- busy animation: each frame is a CUR blob with its own hotspot ----
busy = manifest['busy']
hx, hy = busy['hot'][0] * 2, busy['hot'][1] * 2
frames_cur = []
busy_hs = {}
for i, fpath in enumerate(busy['frames']):
    fname = os.path.basename(fpath)[:-4]
    area, (x0, y0) = prep(fname, f'{fname}.png')
    entries = []
    for size in ANISIZES:
        canvas, scale, offx, offy = fit(area, size)
        hx_t = clamp(round(offx + (hx - x0) * scale), 0, size - 1)
        hy_t = clamp(round(offy + (hy - y0) * scale), 0, size - 1)
        entries.append((canvas, (hx_t, hy_t)))
        busy_hs[size] = (hx_t, hy_t)
        if size == 64:
            canvas.save(os.path.join(P64, f'{fname}.png'))
    blob = make_cur(entries)
    assert len(blob) < ANI_FRAME_LIMIT, f'{fname}: frame is {len(blob)} bytes, ANI limit is 64 KiB'
    frames_cur.append(blob)

ani = make_ani(frames_cur, jiffies_per_frame=6)  # 60/6 = 10 fps, 100 ms per frame
open(os.path.join(CURDIR, 'busy.ani'), 'wb').write(ani)
hotspots['busy'] = busy_hs
print('ani busy.ani', len(ani), 'bytes,', len(frames_cur), 'frames; hotspot@64', busy_hs[64])

json.dump({'hotspots': hotspots, 'sizes': SIZES, 'ani_sizes': ANISIZES,
           'ani_jiffies_per_frame': 6},
          open('out/hotspots.json', 'w'), indent=1)
print('done')
