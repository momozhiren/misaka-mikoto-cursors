# Changelog

## v1.3.0 — 2026-12-26

- 构建提速：`src/build.py` 各光标并行处理（16 进程）+ 描边在半分辨率计算，14.6s → ~1.0s；`src/render.mjs` 并行渲染 SVG，2.9s → ~0.55s；整套 `npm run build` 约 19s → 4s，输出像素差异 <0.4%。

## v1.2.0 — 2026-12-26

- 预览/控制面板页新增「图标颜色」下拉框（电光蓝 / 深蓝 / 暖金 / 浅白），点「应用到桌面」时一并重新生成；页面加载时从 `/api/config` 回填当前的光标大小、形象大小与图标颜色。
- `compose.mjs` 支持 `ICON_COLOR` 环境变量覆盖图标描边色。

## v1.1.1 — 2026-12-26

- 小图标描边按反馈换回电光蓝（`#43BDF5`），其余与 v1.1.0 相同。

## v1.1.0 — 2026-12-26

- 每个状态换成不同表情的角色：普通选择/链接选择等用微笑，帮助选择用疑惑，后台工作用困倦，忙碌用认真（配电光环绕），准星/文本/调整类用专注，不可用用鼓脸，手写用眨眼。
- 小图标统一改为深蓝描边（`#23375F`），与角色深棕描边更协调。
- `src/build_preview.py` 同步生成 README 用的 `preview-sheet.png`。

## v1.0.2 — 2026-12-25

- 修复 `busy.ani`：每帧改为带热点的 CUR（64px 热点 (32, 33)），预览页同步使用该热点、动画间隔改为 100 ms。
- 修复本地控制面板（`tools/cursor-control-server.py`）：路径/脚本名/输出目录一致，加入参数校验、Origin/Content-Type 校验，`/api/config` 返回当前设置，系统指针刷新与大小设置改为检查返回值。
- 修复 `Install.bat`/`Uninstall.bat` 脚本：写入 `Scheme` 方案名，备份移到 `%LOCALAPPDATA%\MisakaMikotoackup-cursors.reg` 并检查导出结果；卸载先恢复注册表再删文件并清理 `%windir%\Cursors\MisakaMikoto`。
- 修复 `package.json` 的 npm 脚本工作目录（`cd src && ...`），新增 `npm run build`；新增 `requirements.txt`；版本号 1.0.2。
- 新增 `src/build_preview.py` 重新生成 `preview.html`；形象大小滑块上限改为 110%（对应 `CHAR_SCALE` 的安全上限 1.10）。
- 删除仓库中误提交的旧构建目录 `src/dist4/`；文档同步 ANI 只有 32/48/64、release 资产名、备份位置等内容。

## v1.0.1 — 2026-12-25

- 修复角色上衣（背带裙）下半部分被抠图误删、出现白色方块的问题。

## v1.0.0 — 2026-12-25

- 首个版本：17 个光标（16 个 `.cur` + 1 个 8 帧动态 `busy.ani`），支持 32 / 48 / 64 / 96 多尺寸。
- 2D 平涂 Q 版御坂美琴角色（棕短发 + 小白花发卡 + 常盘台校服 + 电光蓝点缀），已补全头顶。
- 每个状态配对应的小图标；`busy` 为旋转电光动画。
- 附 `Install.bat` / `Uninstall.bat` / `install.inf`、可交互预览页 `preview.html`。
- 附本地控制面板（`tools/`）：预览页上可直接调整并应用桌面光标大小、角色占比。
