import base64
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

PACK = os.path.join('dist', 'MisakaMikoto_Cursors')
hot = json.load(open('out/hotspots.json', encoding='utf-8'))['hotspots']
SIZES = [32, 48, 64, 96]
ANI_SIZES = [32, 48, 64]
ANI_MS = 100

ROLES = [
    ('arrow', '普通选择', 'Arrow', 'Normal Select'),
    ('help', '帮助选择', 'Help', 'Help Select'),
    ('appstarting', '后台工作', 'AppStarting', 'Working in Background'),
    ('busy', '忙碌', 'Wait', 'Busy'),
    ('crosshair', '精确选择', 'Crosshair', 'Precision Select'),
    ('ibeam', '文本选择', 'IBeam', 'Text Select'),
    ('nwpen', '手写', 'NWPen', 'Handwriting'),
    ('no', '不可用', 'No', 'Unavailable'),
    ('sizens', '垂直调整', 'SizeNS', 'Vertical Resize'),
    ('sizewe', '水平调整', 'SizeWE', 'Horizontal Resize'),
    ('sizenwse', '斜角调整 1', 'SizeNWSE', 'Diagonal Resize 1'),
    ('sizenesw', '斜角调整 2', 'SizeNESW', 'Diagonal Resize 2'),
    ('sizeall', '移动', 'SizeAll', 'Move'),
    ('uparrow', '候选选择', 'UpArrow', 'Alternate Select'),
    ('hand', '链接选择', 'Hand', 'Link Select'),
    ('pin', '位置选择', 'Pin', 'Location Select'),
    ('person', '人员选择', 'Person', 'Person Select'),
]


def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode('ascii')


cards = []
cursor_data = {}
for key, cn, role, en in ROLES:
    prev_png = os.path.join(PACK, 'preview', 'busy_0.png' if key == 'busy' else f'{key}.png')
    prev_uri = 'data:image/png;base64,' + b64(prev_png)
    if key == 'busy':
        frames = []
        for i in range(8):
            frames.append('data:image/png;base64,' + b64(os.path.join('out', 'prev64', f'busy_{i}.png')))
        frames_json = json.dumps(frames).replace('"', '&quot;')
        hx, hy = hot['busy']['64']
        hover = ('<div class="try" id="busyTry" data-key="busy" data-hot="%d,%d" data-frames=\'%s\'>'
                 '把鼠标移到这里试试 · 8 帧动画（固定 64px，动画只有 32 / 48 / 64 三档）</div>'
                 % (hx, hy, frames_json))
        badge = '<span class="badge anim">动态 · 8 帧</span>'
    else:
        sizes = {}
        for s in SIZES:
            p = os.path.join('out', f'prev{s}', f'{key}.png')
            if not os.path.exists(p):
                continue
            hx, hy = hot[key][str(s)]
            sizes[str(s)] = ['data:image/png;base64,' + b64(p), hx, hy]
        cursor_data[key] = sizes
        sinfo = json.dumps(sizes).replace('"', '&quot;')
        hover = ('<div class="try" data-key="' + key + '" data-sizes=\'' + sinfo +
                 '\'>把鼠标移到这里试试 · 热点 <span class="hs">—</span></div>')
        badge = ''
    cards.append(
        '\n    <article class="card">\n'
        '      <div class="pic"><img src="' + prev_uri + '" alt="' + cn + '"></div>\n'
        '      <div class="meta">\n'
        '        <h3>' + cn + ' ' + badge + '</h3>\n'
        '        <p>' + role + ' / ' + en + '</p>\n'
        '      </div>\n'
        '      ' + hover + '\n'
        '    </article>'
    )

html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>御坂美琴 · Q版鼠标指针预览</title>
<style>
  :root { --ink:#3a4a5c; --soft:#6b7d90; --line:#dbe9f5; --blue:#43bdf5; --pink:#ff9ab1; --paper:#f6fbff; --char-h: 168px; }
  * { box-sizing: border-box; }
  body { margin:0; font-family: "PingFang SC","Microsoft YaHei","Segoe UI",system-ui,sans-serif; color:var(--ink);
         background: radial-gradient(1200px 600px at 15% -10%, #e3f5ff 0%, transparent 60%), radial-gradient(900px 500px at 100% 10%, #ffeef3 0%, transparent 55%), #fbfdff; }
  header { padding: 44px 24px 10px; text-align:center; }
  header h1 { font-size: 34px; margin: 0 0 8px; letter-spacing: .5px; }
  header h1 em { font-style: normal; color: var(--blue); }
  header p { margin: 4px 0; color: var(--soft); font-size: 14px; }
  .pills { display:flex; gap:8px; justify-content:center; flex-wrap:wrap; margin-top:14px; }
  .pill { background:#fff; border:1px solid var(--line); border-radius:999px; padding:6px 14px; font-size:13px; color:#4d6580; }
  .controls { display:flex; gap:26px; justify-content:center; flex-wrap:wrap; margin:22px auto 0; padding:14px 22px;
              background:#fff; border:1px solid var(--line); border-radius:16px; max-width:640px; box-shadow:0 8px 22px rgba(70,140,200,.08); }
  .ctl { display:flex; align-items:center; gap:10px; font-size:14px; color:#33506b; white-space:nowrap; }
  .ctl input[type=range] { width:180px; accent-color: var(--blue); }
  .ctl .val { min-width:50px; text-align:right; font-variant-numeric: tabular-nums; color:#3a97cc; font-weight:600; }
  .ctl select { border:1px solid var(--line); border-radius:8px; padding:5px 8px; font-size:13px; color:#33506b; background:#fff; }
  .apply { border:0; border-radius:10px; padding:9px 18px; font-size:14px; font-weight:600; color:#fff; background:linear-gradient(180deg,#5cc6ff,#2f9ce0); cursor:pointer; box-shadow:0 4px 12px rgba(67,189,245,.35); }
  .apply:disabled { opacity:.5; cursor:default; }
  .msg { font-size:12px; color:#3a97cc; max-width:280px; }
  main { max-width: 1180px; margin: 0 auto; padding: 18px 20px 60px; }
  .grid { display:grid; grid-template-columns: repeat(auto-fill, minmax(232px, 1fr)); gap: 16px; align-items:stretch; }
  .card { background:#fff; border:1px solid var(--line); border-radius:20px; padding:14px 14px 12px;
          box-shadow: 0 8px 22px rgba(70,140,200,.08); display:flex; flex-direction:column; }
  .pic { height: var(--char-h); min-height: 96px; display:flex; align-items:center; justify-content:center;
         background: linear-gradient(180deg,#f2fbff 0%, #ffffff 100%); border-radius:14px; overflow:hidden; transition: height .12s; }
  .pic img { max-height: calc(var(--char-h) - 8px); max-width: 100%; }
  .meta { padding: 10px 2px 8px; min-height: 58px; }
  .meta h3 { margin:0; font-size:16px; }
  .meta p { margin:4px 0 0; font-size:12px; color:var(--soft); }
  .badge { font-size:11px; font-weight:600; color:#fff; background:var(--pink); border-radius:999px; padding:2px 8px; margin-left:6px; vertical-align: 2px; }
  .try { margin-top:auto; border:2px dashed #9ad9ff; background:#f2fbff; border-radius:12px; text-align:center;
         padding: 11px 6px; font-size:13px; color:#3a97cc; cursor: pointer; user-select:none; }
  footer { max-width: 1180px; margin: 0 auto; padding: 0 20px 70px; color: var(--soft); font-size: 13px; line-height: 1.9; }
  footer h2 { font-size:16px; color: var(--ink); margin: 28px 0 6px; }
  footer code { background:#eef7ff; border:1px solid var(--line); border-radius:6px; padding:1px 6px; font-size:12px; }
</style>
</head>
<body>
<header>
  <h1>御坂美琴 · <em>Q版鼠标指针</em></h1>
  <p>圆润贴纸风 Q 版炮姐 — 棕短发、小白花发卡、常盘台校服、电光蓝点缀</p>
  <div class="pills">
    <span class="pill">17 个光标</span>
    <span class="pill">16 静态 CUR + 1 动态 ANI</span>
    <span class="pill">CUR 32 / 48 / 64 / 96 · ANI 32 / 48 / 64</span>
    <span class="pill">Windows 10 / 11</span>
  </div>
  <div class="controls">
    <label class="ctl">光标大小
      <input type="range" id="sizeRange" min="0" max="3" step="1" value="2">
      <span class="val" id="sizeVal">64 px</span>
    </label>
    <label class="ctl">形象大小
      <input type="range" id="charRange" min="120" max="185" step="1" value="168">
      <span class="val" id="charVal">100%</span>
    </label>
    <label class="ctl">图标颜色
      <select id="iconColor">
        <option value="#43BDF5">电光蓝</option>
        <option value="#23375F">深蓝</option>
        <option value="#FFC83D">暖金</option>
        <option value="#F2F6FF">浅白</option>
      </select>
    </label>
    <button id="applyBtn" class="apply">应用到桌面</button>
    <span id="applyMsg" class="msg"></span>
  </div>
</header>
<main>
  <div class="grid">__CARDS__
  </div>
</main>
<footer>
  <h2>怎么装</h2>
  解压后双击 <code>Install.bat</code> 即可（不需要管理员，会先备份当前指针方案，备份放在 <code>%LOCALAPPDATA%\MisakaMikoto\</code>）。<br>
  也可以在资源管理器右键 <code>install.inf</code> → 安装，再到 <b>鼠标属性 → 指针</b> 里选择「御坂美琴Q版」。<br>
  想恢复原样双击 <code>Uninstall.bat</code>。嫌光标小就在 <b>设置 → 鼠标 → 其他鼠标设置 → 指针</b> 里调「指针大小」（注意：Windows 自带的指针大小滑块在 96px 之外可能只做模糊放大，清晰度以 32/48/64/96 原图为准）。<br>
  <h2>在线微调（可选）</h2>
  形象大小滑块最大 110%，图标颜色可选电光蓝 / 深蓝 / 暖金 / 浅白。滑块和下拉框只是本页预览，真正应用到桌面请用 <code>tools/cursor-control-server.py</code> 启动的本地面板（默认 <code>http://127.0.0.1:8765</code>），点「应用到桌面」后会按当前 70%~110% 和所选颜色重新生成并替换桌面光标（本页预览图在重新生成前仍显示旧颜色）。
</footer>
<script>
(function () {
  var SIZES = [32, 48, 64, 96];
  var ANI_MS = __ANI_MS__;
  var cursorData = __CURSOR_JSON__;
  var sizeRange = document.getElementById('sizeRange');
  var charRange = document.getElementById('charRange');
  var sizeVal = document.getElementById('sizeVal');
  var charVal = document.getElementById('charVal');

  function applyCursorSize() {
    var s = SIZES[+sizeRange.value];
    sizeVal.textContent = s + ' px';
    document.querySelectorAll('.try[data-sizes]').forEach(function (el) {
      var entry = cursorData[el.dataset.key] && cursorData[el.dataset.key][String(s)];
      if (!entry) return;
      el.style.cursor = "url('" + entry[0] + "') " + entry[1] + ' ' + entry[2] + ', auto';
      var hs = el.querySelector('.hs');
      if (hs) hs.textContent = '(' + entry[1] + ', ' + entry[2] + ')';
    });
  }
  function applyCharSize() {
    var v = +charRange.value;
    charVal.textContent = Math.round(v / 168 * 100) + '%';
    document.documentElement.style.setProperty('--char-h', v + 'px');
  }
  sizeRange.addEventListener('input', applyCursorSize);
  charRange.addEventListener('input', applyCharSize);
  applyCursorSize();
  applyCharSize();

  var iconColor = document.getElementById('iconColor');
  var applyBtn = document.getElementById('applyBtn');
  var applyMsg = document.getElementById('applyMsg');
  if (location.protocol.indexOf('http') === 0) {
    fetch('/api/config').then(function (r) { return r.json(); }).then(function (j) {
      if (!j.ok) return;
      var si = SIZES.indexOf(j.cursorSize);
      if (si >= 0) sizeRange.value = si;
      charRange.value = Math.round(j.charScale * 168);
      if (j.iconColor) {
        var opt = Array.prototype.slice.call(iconColor.options).filter(function (o) { return o.value.toUpperCase() === j.iconColor.toUpperCase(); })[0];
        if (opt) iconColor.value = opt.value;
      }
      applyCursorSize();
      applyCharSize();
    }).catch(function () {});
  }
  if (location.protocol.indexOf('http') !== 0) {
    applyMsg.textContent = '桌面调整需通过控制面板打开：http://127.0.0.1:8765（先运行 tools/cursor-control-server.py）';
  }
  applyBtn.addEventListener('click', function () {
    if (location.protocol.indexOf('http') !== 0) return;
    applyMsg.textContent = '正在应用…（约 30 秒）';
    applyBtn.disabled = true;
    fetch('/api/apply', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ cursorSize: SIZES[+sizeRange.value], charScale: (+charRange.value) / 168, iconColor: iconColor.value })
    }).then(function (r) { return r.json(); }).then(function (j) {
      applyMsg.textContent = j.ok ? ('已应用到桌面：光标 ' + j.cursorSize + 'px，形象 ' + Math.round(j.charScale * 100) + '%，图标 ' + j.iconColor) : ('失败：' + j.error);
    }).catch(function (e) {
      applyMsg.textContent = '请求失败：' + e;
    }).finally(function () { applyBtn.disabled = false; });
  });

  var busyEl = document.getElementById('busyTry');
  if (busyEl) {
    var frames = JSON.parse(busyEl.dataset.frames);
    var hx = busyEl.dataset.hot.split(',')[0], hy = busyEl.dataset.hot.split(',')[1];
    var i = 0, timer = null;
    busyEl.addEventListener('mouseenter', function () {
      timer = setInterval(function () {
        busyEl.style.cursor = "url('" + frames[i] + "') " + hx + ' ' + hy + ', auto';
        i = (i + 1) % frames.length;
      }, ANI_MS);
    });
    busyEl.addEventListener('mouseleave', function () {
      clearInterval(timer); timer = null; busyEl.style.cursor = 'pointer';
    });
  }
})();
</script>
</body>
</html>
"""
html = (html.replace('__CARDS__', ''.join(cards))
            .replace('__CURSOR_JSON__', json.dumps(cursor_data))
            .replace('__ANI_MS__', str(ANI_MS)))
open(os.path.join(PACK, 'preview.html'), 'w', encoding='utf-8').write(html)
print('preview.html written; busy hotspot', hot['busy']['64'], 'interval', ANI_MS)

# contact sheet used by the README
from PIL import Image
names = ['arrow', 'help', 'appstarting', 'busy_0', 'crosshair', 'ibeam', 'nwpen', 'no',
         'sizens', 'sizewe', 'sizenwse', 'sizenesw', 'sizeall', 'uparrow', 'hand', 'pin', 'person']
tile, cols = 250, 5
rows = (len(names) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tile, rows * tile), (247, 251, 255))
for i, n in enumerate(names):
    im = Image.open(os.path.join(PACK, 'preview', n + '.png')).convert('RGBA').resize((tile - 16, tile - 16))
    cell = Image.new('RGBA', (tile, tile), (247, 251, 255, 255))
    cell.paste(im, ((tile - im.width) // 2, (tile - im.height) // 2), im)
    sheet.paste(cell.convert('RGB'), ((i % cols) * tile, (i // cols) * tile))
sheet.save(os.path.join(PACK, 'preview-sheet.png'))
print('preview-sheet.png written')
