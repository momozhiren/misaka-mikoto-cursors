# -*- coding: utf-8 -*-
"""Local control panel for the Misaka Mikoto chibi cursor pack."""
import http.server
import json
import os
import shutil
import subprocess
import sys
import threading
import ctypes
import winreg

HOME = os.path.expanduser('~')
BUILD = os.path.join(ROOT, '..', 'src')
ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(ROOT, '..', 'pack', 'preview.html')
CUR_DST = os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows', 'Cursors', 'MisakaMikoto')
SRC_CURS = os.path.join(BUILD, 'dist', 'MisakaMikoto_Cursors', 'cursors')
PY = sys.executable

LOCK = threading.Lock()


def apply(cursor_size, char_scale):
    cursor_size = int(cursor_size)
    char_scale = max(0.70, min(1.25, float(char_scale)))
    env = dict(os.environ, CHAR_SCALE=str(char_scale))
    for cmd in (['node', 'compose4.mjs'], ['node', 'render4.mjs'], [PY, 'build4.py']):
        r = subprocess.run(cmd, cwd=BUILD, env=env, capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout or '')[-800:])
    os.makedirs(CUR_DST, exist_ok=True)
    for f in os.listdir(SRC_CURS):
        shutil.copy2(os.path.join(SRC_CURS, f), os.path.join(CUR_DST, f))
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Control Panel\Cursors', 0, winreg.KEY_SET_VALUE)
    winreg.SetValueEx(key, 'CursorBaseSize', 0, winreg.REG_DWORD, cursor_size)
    winreg.CloseKey(key)
    ctypes.windll.user32.SystemParametersInfoW(0x0057, 0, None, 3)
    # undocumented SPI that actually resizes the live cursors (0x2029, pvParam=cursor size)
    ctypes.windll.user32.SystemParametersInfoW(0x2029, 0, ctypes.c_void_p(cursor_size), 1)
    with open(os.path.join(ROOT, 'settings.json'), 'w', encoding='utf-8') as fh:
        json.dump({'cursorSize': cursor_size, 'charScale': char_scale}, fh)
    return {'ok': True, 'cursorSize': cursor_size, 'charScale': char_scale}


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

    def do_GET(self):
        if self.path in ('/', '/index.html', '/preview.html'):
            with open(PAGE, 'rb') as f:
                self._send(200, 'text/html; charset=utf-8', f.read())
        elif self.path == '/api/config':
            self._send(200, 'application/json; charset=utf-8', json.dumps({'ok': True}).encode())
        else:
            self._send(404, 'text/plain; charset=utf-8', b'not found')

    def do_POST(self):
        if self.path != '/api/apply':
            self._send(404, 'text/plain; charset=utf-8', b'not found')
            return
        try:
            n = int(self.headers.get('Content-Length', 0))
            data = json.loads(self.rfile.read(n) or b'{}')
            with LOCK:
                res = apply(data.get('cursorSize', 64), data.get('charScale', 1.0))
            self._send(200, 'application/json; charset=utf-8', json.dumps(res).encode())
        except Exception as e:  # noqa
            self._send(500, 'application/json; charset=utf-8', json.dumps({'ok': False, 'error': str(e)}).encode())


if __name__ == '__main__':
    port = int(os.environ.get('MISAKA_PORT', '8765'))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler)
    print('listening on http://127.0.0.1:%d/' % port, flush=True)
    srv.serve_forever()
