import json, os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from curlib import add_sticker_outline, trim, fit, make_cur, make_ani

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = 'dist'
PREV = os.path.join(DIST, 'MisakaMikoto_Cursors', 'preview')
P64 = os.path.join('out', 'prev64')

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


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def make_job(args):
    """Outline, scale and pack one cursor (or one busy frame); runs in a worker process."""
    kind, name, hot, sizes = args
    img = Image.open(f'out/png/{name}.png').convert('RGBA')
    img = add_sticker_outline(img)
    area, (x0, y0) = trim(img)
    hx, hy = hot[0] * 2, hot[1] * 2
    entries = []
    hs = {}
    for size in sizes:
        canvas, scale, offx, offy = fit(area, size)
        hx_t = clamp(round(offx + (hx - x0) * scale), 0, size - 1)
        hy_t = clamp(round(offy + (hy - y0) * scale), 0, size - 1)
        entries.append((canvas, (hx_t, hy_t)))
        hs[size] = (hx_t, hy_t)
        d = os.path.join('out', f'prev{size}')
        os.makedirs(d, exist_ok=True)
        canvas.save(os.path.join(d, f'{name}.png'))
        if kind == 'busy' and size == 64:
            os.makedirs(P64, exist_ok=True)
            canvas.save(os.path.join(P64, f'{name}.png'))
    if kind == 'static':
        preview, pscale, pox, poy = fit(area, 512, pad_ratio=0.03)
        preview.save(os.path.join(PREV, f'{name}.png'))
        hs['preview'] = [round(pox + (hx - x0) * pscale), round(poy + (hy - y0) * pscale)]
    blob = make_cur(entries)
    return kind, name, blob, hs, dict(hs)


def main():
    os.chdir(ROOT)
    manifest = json.load(open('out/svg/manifest.json', encoding='utf-8'))
    os.makedirs(PREV, exist_ok=True)
    os.makedirs(os.path.join(DIST, 'MisakaMikoto_Cursors', 'cursors'), exist_ok=True)
    curdir = os.path.join(DIST, 'MisakaMikoto_Cursors', 'cursors')

    jobs = [('static', name, manifest['states'][name]['hot'], SIZES) for name in ORDER]
    busy = manifest['busy']
    for fpath in busy['frames']:
        jobs.append(('busy', os.path.basename(fpath)[:-4], busy['hot'], ANISIZES))

    hotspots = {}
    frames_cur = []
    with ProcessPoolExecutor(max_workers=min(16, os.cpu_count() or 4)) as ex:
        for kind, name, blob, hs, _ in ex.map(make_job, jobs):
            if kind == 'static':
                open(os.path.join(curdir, NAME_MAP[name]), 'wb').write(blob)
                hotspots[name] = {str(k) if k != 'preview' else k: v for k, v in hs.items()}
                print('cur', NAME_MAP[name], len(blob), 'bytes; hotspot@96', hs[96])
            else:
                assert len(blob) < ANI_FRAME_LIMIT, f'{name}: frame is {len(blob)} bytes, ANI limit is 64 KiB'
                frames_cur.append((name, blob))
                hotspots['busy'] = {str(k): v for k, v in hs.items()}

    frames_cur.sort(key=lambda x: int(x[0].split('_')[-1]))
    ani = make_ani([b for _, b in frames_cur], jiffies_per_frame=6)  # 60/6 = 10 fps, 100 ms per frame
    open(os.path.join(curdir, 'busy.ani'), 'wb').write(ani)
    print('ani busy.ani', len(ani), 'bytes,', len(frames_cur), 'frames; hotspot@64', hotspots['busy']['64'])

    json.dump({'hotspots': hotspots, 'sizes': SIZES, 'ani_sizes': ANISIZES,
               'ani_jiffies_per_frame': 6},
              open('out/hotspots.json', 'w'), indent=1)
    print('done')


if __name__ == '__main__':
    main()
