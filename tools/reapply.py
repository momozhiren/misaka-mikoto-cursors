# -*- coding: utf-8 -*-
import json, os, ctypes

ROOT = os.path.dirname(os.path.abspath(__file__))
try:
    cfg = json.load(open(os.path.join(ROOT, 'settings.json'), encoding='utf-8'))
except Exception:
    cfg = {}
size = int(cfg.get('cursorSize', 32))

u = ctypes.windll.user32
u.SystemParametersInfoW(0x0057, 0, None, 0)
if size != 32:
    u.SystemParametersInfoW(0x2029, 0, ctypes.c_void_p(size), 1)
