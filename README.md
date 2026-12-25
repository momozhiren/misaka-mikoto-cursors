# 御坂美琴 Q 版鼠标指针 · misaka-mikoto-cursors

Windows 用的**御坂美琴 Q 版鼠标指针皮肤**：17 个光标（16 个 `.cur` + 1 个 8 帧动态 `.ani`），
静态 `.cur` 内置 32 / 48 / 64 / 96 四种尺寸，动态 `busy.ani` 内置 32 / 48 / 64 三种尺寸（`ani` 单帧上限 64 KiB），
附安装/卸载脚本、可交互的网页预览，以及生成这套光标的源码。

> 非官方同人作品，与《魔法禁书目录》《某科学的超电磁炮》的版权方无关。仅供个人桌面美化使用，请勿商用。

## 效果

![全套 17 个光标预览](pack/preview-sheet.png)

## 包含的光标

| 文件 | 系统状态 |
|---|---|
| `arrow.cur` | 普通选择 (Arrow) |
| `help.cur` | 帮助选择 (Help Select) |
| `appstarting.cur` | 后台工作 (Working in Background) |
| `busy.ani` | 忙碌 (Busy) — 8 帧电光环绕动画 |
| `crosshair.cur` | 精确选择 (Precision Select) |
| `ibeam.cur` | 文本选择 (Text Select) |
| `nwpen.cur` | 手写 (Handwriting) |
| `no.cur` | 不可用 (Unavailable) |
| `sizens.cur` | 垂直调整 (SizeNS) |
| `sizewe.cur` | 水平调整 (SizeWE) |
| `sizenwse.cur` | 斜角调整 1 (SizeNWSE) |
| `sizenesw.cur` | 斜角调整 2 (SizeNESW) |
| `sizeall.cur` | 移动 (SizeAll) |
| `uparrow.cur` | 候选选择 (UpArrow) |
| `hand.cur` | 链接选择 (Hand) |
| `pin.cur` | 位置选择 (Pin) |
| `person.cur` | 人员选择 (Person) |

设计元素：棕短发、小白花发卡、常盘台校服（白衬衫 + 米色背带裙）、电光蓝点缀；
2D 平涂赛璐璐风格贴纸，白描边，小图标统一电光蓝描边。

每个状态配了不同表情的角色（`src/base/cut_*.png`）：

| 光标 | 表情 |
|---|---|
| 普通选择 / 链接选择 / 候选选择 / 人员选择 | 微笑（星星眼） |
| 帮助选择 | 疑惑 |
| 后台工作 | 困倦半睁眼 |
| 忙碌（动画） | 认真 / 电光眼 |
| 精确选择 / 文本选择 / 调整类 / 位置选择 | 专注 |
| 手写 | 眨眼 |
| 不可用 | 鼓脸 |

## 安装

1. 到 Releases 下载最新的 `misaka-mikoto-cursor.zip` 并解压。
2. 双击 `Install.bat`（不需要管理员，会先把当前指针设置备份到 `%LOCALAPPDATA%\MisakaMikotoackup-cursors.reg`）。
3. 如果没立刻生效：右键桌面 → 个性化 → 主题 → 鼠标光标 → 方案里选 **御坂美琴Q版** → 应用。

或者用 `install.inf`：右键 → 安装（需要管理员），然后到 鼠标属性 → 指针 里选择方案。

**卸载**：双击 `Uninstall.bat`，会先从备份恢复注册表、刷新系统指针，再删掉复制过去的文件。

## 预览

浏览器打开 `pack/preview.html`（单文件，可直接本地打开）。每张卡片都有「把鼠标移到这里试试」，
鼠标移上去就能看到实际的光标效果；顶部滑块可以切换 32 / 48 / 64 / 96 预览尺寸以及角色预览大小。
（网页里的滑块只是本地缩放预览，真正改桌面请用下面的控制面板。）

## 可选：用本地控制面板直接改桌面指针

`tools/` 里带了一个本地小服务，在预览页上点「应用到桌面」可以让改动直接生效：

- **光标大小**：32 / 48 / 64 / 96 px，写系统指针大小（`HKCU\Control Panel\Cursors\CursorBaseSize`）。
- **形象大小**：70% ~ 110%（超过 110% 时角色会被光标画布裁切，所以做了上限），会重新拼图生成一套新的 `.cur` / `.ani` 并替换。
- **图标颜色**：电光蓝 / 深蓝 / 暖金 / 浅白，重新拼图时改图标描边色（构建时也可用 `ICON_COLOR=#23375F node src/compose.mjs` 指定）。
- 设置会保存到 `tools/settings.json`；`reapply.py` 可以手动再应用一次（登录自启未内置）。

运行需要本机有 Node.js（先在仓库根目录 `npm ci` 装 sharp）和 Python 3 + Pillow（`pip install -r requirements.txt`）。
启动：`python tools/cursor-control-server.py`，然后浏览器打开 <http://127.0.0.1:8765>。

## 从源码重建

```bash
npm ci                # 安装 sharp（在仓库根目录执行）
pip install -r requirements.txt   # Pillow
npm run build         # 依次: compose.mjs -> render.mjs -> build.py -> build_preview.py
```

也可以分步：`cd src && node compose.mjs && node render.mjs && python build.py && python build_preview.py`。

`CHAR_SCALE=0.9 node compose.mjs` 可以调整角色在光标画面中的比例（默认 1.0，安全范围建议 0.70 ~ 1.10）；`ICON_COLOR=#23375F` 可改图标描边色（默认 `#43BDF5`）。
构建产物在 `src/dist/MisakaMikoto_Cursors/`（`cursors/` 里的 .cur / .ani、512px 预览图和 `preview.html`）。
发布前把 `cursors/`、`preview/`、`preview.html` 同步到 `pack/` 即可。

源码构成：

- `src/art.mjs`：小图标/箭头等矢量图形与角色调色板
- `src/compose.mjs`：把角色 + 小图标按每个状态的布局组合成 SVG（含 busy 的 8 帧动画）
- `src/render.mjs`：sharp 渲染 SVG
- `src/build.py` + `src/curlib.py`：白描边、多尺寸缩放、写 `.cur` / `.ani` 二进制（`busy.ani` 每帧都是带热点的 CUR）
- `src/build_preview.py`：生成可交互的 `preview.html`
- `src/base/cut_base.png`：角色抠图素材

## 反馈与建议

有问题、想法或者想要别的角色/表情，欢迎：

- 在 GitHub 提 [Issue](https://github.com/momozhiren/misaka-mikoto-cursors/issues)
- 或者发邮件到 **3194448694@qq.com**（QQ 同号）

## 许可与声明

- 代码部分（`src/`、`tools/`）：MIT，见 [LICENSE](LICENSE)。
- 光标素材与角色插画：同人二创，仅限个人非商业使用；御坂美琴及《某科学的超电磁炮》的角色版权属于原作者及版权方。
- 角色插画由 AI（Animagine XL 4.0）生成后手工抠图、补全头顶并拼装；如果你认为素材有问题，欢迎提 Issue。
