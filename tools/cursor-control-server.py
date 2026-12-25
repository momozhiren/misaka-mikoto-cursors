# -*- coding: utf-8 -*-
"""Local control panel for the Misaka Mikoto chibi cursor pack.

Serves ../pack/preview.html and lets the page rebuild + apply the cursor set
(cursor size + character scale) on this Windows machine.
"""
import ctypes
import http.server
import json
import os
import shutil
import subprocess
import sys
import threading
import winreg

ROOT = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(ROOT, '..', 'src')
PAGE = os.path.join(ROOT, '..', 'pack', 'preview.html')
SETTINGS = os.path.join(ROOT, 'settings.json')
CUR_DST = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows', 'Cursors', 'MisakaMikoto')
SRC_CURS = os.path.join(BUILD, 'dist', 'MisakaMikoto_Cursors', 'cursors')
PY = sys.executable

ALLOWED_SIZES = (32, 48, 64, 96)
CHAR_SCALE_MIN, CHAR_SCALE_MAX = 0.70, 1.10
DEFAULT_ICON_COLOR = '#43BDF5'
LOCK = threading.Lock()


def load_settings():
    try:
        with open(SETTINGS, encoding='utf-8') as f:
            s = json.load(f)
        return {'cursorSize': int(s.get('cursorSize', 32)),
                'charScale': float(s.get('charScale', 1.0)),
                'iconColor': normalize_color(s.get('iconColor', DEFAULT_ICON_COLOR))}
    except Exception:
        return {'cursorSize': 32, 'charScale': 1.0, 'iconColor': DEFAULT_ICON_COLOR}


def normalize_color(value):
    if not isinstance(value, str) or len(value) != 7 or not value.startswith('#'):
        raise ValueError('iconColor must look like #RRGGBB')
    int(value[1:], 16)
    return value.upper()


def check_build_env():
    for f in ('compose.mjs', 'render.mjs', 'build.py'):
        if not os.path.exists(os.path.join(BUILD, f)):
            raise RuntimeError('missing src/' + f)
    if shutil.which('node') is None:
        raise RuntimeError('Node.js not found in PATH')
    try:
        import PIL  # noqa: F401
    except Exception:
        raise RuntimeError('Python Pillow not installed (pip install pillow)')


def apply(cursor_size, char_scale, icon_color=DEFAULT_ICON_COLOR):
    cursor_size = int(cursor_size)
    if cursor_size not in ALLOWED_SIZES:
        raise ValueError('cursorSize must be one of %s' % (ALLOWED_SIZES,))
    char_scale = max(CHAR_SCALE_MIN, min(CHAR_SCALE_MAX, float(char_scale)))
    icon_color = normalize_color(icon_color)
    check_build_env()

    env = dict(os.environ, CHAR_SCALE=str(char_scale), ICON_COLOR=icon_color)
    for cmd in (['node', 'compose.mjs'], ['node', 'render.mjs'], [PY, 'build.py']):
        r = subprocess.run(cmd, cwd=BUILD, env=env, capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout or '')[-800:])

    os.makedirs(CUR_DST, exist_ok=True)
    for f in os.listdir(SRC_CURS):
        shutil.copy2(os.path.join(SRC_CURS, f), os.path.join(CUR_DST, f))

    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Control Panel\Cursors', 0, winreg.KEY_SET_VALUE)
    winreg.SetValueEx(key, 'CursorBaseSize', 0, winreg.REG_DWORD, cursor_size)
    winreg.CloseKey(key)

    user32 = ctypes.windll.user32
    user32.SystemParametersInfoW(0x0057, 0, None, 0)  # reload cursor scheme
    ok = user32.SystemParametersInfoW(0x2029, 0, ctypes.c_void_p(cursor_size), 1)  # live cursor size
    if not ok:
        raise RuntimeError('SystemParametersInfo(0x2029) failed')

    with open(SETTINGS, 'w', encoding='utf-8') as fh:
        json.dump({'cursorSize': cursor_size, 'charScale': char_scale, 'iconColor': icon_color}, fh)
    return {'ok': True, 'cursorSize': cursor_size, 'charScale': char_scale, 'iconColor': icon_color}


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code, ctype, body):
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def _same_origin(self):
        origin = self.headers.get('Origin')
        if origin is None:
            return True  # same-origin fetch omits Origin only in a few older clients; we still require JSON below
        return origin in ('http://127.0.0.1:8765', 'http://localhost:8765')

    def do_GET(self):
        if self.path in ('/', '/index.html', '/preview.html'):
            with open(PAGE, 'rb') as f:
                self._send(200, 'text/html; charset=utf-8', f.read())
        elif self.path == '/api/config':
            cfg = load_settings()
            self._send(200, 'application/json; charset=utf-8',
                       json.dumps({'ok': True, **cfg}).encode())
        else:
            self._send(404, 'text/plain; charset=utf-8', b'not found')

    def do_POST(self):
        if self.path != '/api/apply':
            self._send(404, 'text/plain; charset=utf-8', b'not found')
            return
        if not self._same_origin() or 'application/json' not in (self.headers.get('Content-Type') or ''):
            self._send(403, 'application/json; charset=utf-8',
                       json.dumps({'ok': False, 'error': 'forbidden'}).encode())
            return
        try:
            n = int(self.headers.get('Content-Length', 0))
            if n > 4096:
                raise ValueError('request too large')
            data = json.loads(self.rfile.read(n) or b'{}')
            with LOCK:
                res = apply(data.get('cursorSize', 64), data.get('charScale', 1.0), data.get('iconColor', DEFAULT_ICON_COLOR))
            self._send(200, 'application/json; charset=utf-8', json.dumps(res).encode())
        except Exception as e:  # noqa
            self._send(500, 'application/json; charset=utf-8',
                       json.dumps({'ok': False, 'error': str(e)}).encode())


if __name__ == '__main__':
    port = int(os.environ.get('MISAKA_PORT', '8765'))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler)
    print('listening on http://127.0.0.1:%d/' % port, flush=True)
    srv.serve_forever()
