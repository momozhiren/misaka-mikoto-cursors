// Vector chibi Misaka Mikoto + cursor glyphs -> SVG strings
export const W = 512;

const C = {
  hair: '#B4754B', hairDark: '#8E5634', hairLine: '#7F4B30', hairLight: '#D59A6B',
  skin: '#FFE3CF', skinLine: '#D9A38C', skinShade: '#F6C6AE',
  blouse: '#FFFCF5', blouseLine: '#D8CDBE',
  vest: '#EACFA8', vestLine: '#B99262',
  ink: '#4A2711',
  blue: '#43BDF5', blueDark: '#1F7FC4', icon: process.env.ICON_COLOR || '#43BDF5',
  yellow: '#FFD35C', yellowDark: '#D9A21F',
  pink: '#FF97AE', red: '#FF6B7A', redDark: '#E04455',
  green: '#7CD9A4',
  white: '#FFFFFF',
};

function eye(cx, cy, type, side, idx) {
  const id = `eyeclip${idx}`;
  const lash = `<path d="M ${cx - 29} ${cy - 12} C ${cx - 25} ${cy - 40} ${cx + 25} ${cy - 40} ${cx + 29} ${cy - 12}" fill="none" stroke="${C.ink}" stroke-width="7" stroke-linecap="round"/>`;
  if (type === 'happy') {
    return `<path d="M ${cx - 26} ${cy + 6} Q ${cx} ${cy - 26} ${cx + 26} ${cy + 6}" fill="none" stroke="${C.ink}" stroke-width="7.5" stroke-linecap="round"/>`;
  }
  if (type === 'soft') {
    return `<path d="M ${cx - 26} ${cy - 4} Q ${cx} ${cy + 16} ${cx + 26} ${cy - 4}" fill="none" stroke="${C.ink}" stroke-width="7.5" stroke-linecap="round"/>`;
  }
  if (type === 'dizzy') {
    return `<path d="M ${cx - 17} ${cy - 17} L ${cx + 17} ${cy + 17} M ${cx + 17} ${cy - 17} L ${cx - 17} ${cy + 17}" stroke="${C.ink}" stroke-width="8" stroke-linecap="round"/>`;
  }
  if (type === 'shock') {
    return `<circle cx="${cx}" cy="${cy}" r="26" fill="#fff" stroke="${C.ink}" stroke-width="6"/><circle cx="${cx}" cy="${cy + 2}" r="6.5" fill="${C.ink}"/>`;
  }
  const sparkle = type === 'sparkle';
  return `
  <defs><clipPath id="${id}"><ellipse cx="${cx}" cy="${cy}" rx="25" ry="30"/></clipPath></defs>
  <ellipse cx="${cx}" cy="${cy}" rx="25" ry="30" fill="#3E1E0D"/>
  <g clip-path="url(#${id})">
    <ellipse cx="${cx}" cy="${cy + 24}" rx="23" ry="15" fill="#B5651F"/>
    <ellipse cx="${cx}" cy="${cy + 27}" rx="15" ry="9" fill="#E5A149"/>
    <ellipse cx="${cx}" cy="${cy - 4}" rx="12" ry="16" fill="#2A1207"/>
    ${sparkle
      ? `<path d="M ${cx - 10} ${cy - 24} l 3.4 7.8 7.8 3.4 -7.8 3.4 -3.4 7.8 -3.4 -7.8 -7.8 -3.4 7.8 -3.4 z" fill="#fff"/>`
      : `<circle cx="${cx - 10}" cy="${cy - 13}" r="9" fill="#fff"/>`}
    <circle cx="${cx + 9}" cy="${cy + 11}" r="4.5" fill="#fff"/>
  </g>
  ${lash}`;
}

function brow(cx, cy, type, side) {
  if (type === 'none') return '';
  if (type === 'determined') {
    return side === 'L'
      ? `<path d="M ${cx - 30} ${cy - 76} L ${cx + 18} ${cy - 62}" stroke="#8A5B3D" stroke-width="6.5" stroke-linecap="round"/>`
      : `<path d="M ${cx + 30} ${cy - 76} L ${cx - 18} ${cy - 62}" stroke="#8A5B3D" stroke-width="6.5" stroke-linecap="round"/>`;
  }
  if (type === 'raised') {
    return `<path d="M ${cx - 24} ${cy - 78} Q ${cx} ${cy - 88} ${cx + 24} ${cy - 76}" fill="none" stroke="#8A5B3D" stroke-width="5.5" stroke-linecap="round"/>`;
  }
  if (type === 'worried') {
    return side === 'L'
      ? `<path d="M ${cx - 26} ${cy - 66} Q ${cx} ${cy - 76} ${cx + 22} ${cy - 72}" fill="none" stroke="#8A5B3D" stroke-width="5.5" stroke-linecap="round"/>`
      : `<path d="M ${cx + 26} ${cy - 66} Q ${cx} ${cy - 76} ${cx - 22} ${cy - 72}" fill="none" stroke="#8A5B3D" stroke-width="5.5" stroke-linecap="round"/>`;
  }
  return `<path d="M ${cx - 24} ${cy - 72} Q ${cx} ${cy - 80} ${cx + 24} ${cy - 70}" fill="none" stroke="#8A5B3D" stroke-width="5.5" stroke-linecap="round"/>`;
}

function mouth(type) {
  const y = 266;
  switch (type) {
    case 'open':
      return `<path d="M 238 ${y - 6} Q 256 ${y + 24} 274 ${y - 6} Z" fill="#93392F" stroke="#7A4032" stroke-width="4.5" stroke-linejoin="round"/>
              <path d="M 246 ${y + 4} Q 256 ${y + 15} 266 ${y + 4} Z" fill="#F07280"/>`;
    case 'o':
      return `<ellipse cx="256" cy="${y + 4}" rx="8.5" ry="10.5" fill="#93392F" stroke="#7A4032" stroke-width="4"/>`;
    case 'flat':
      return `<path d="M 246 ${y + 2} H 266" stroke="#7A4032" stroke-width="5.5" stroke-linecap="round"/>`;
    case 'wavy':
      return `<path d="M 241 ${y + 3} Q 248 ${y - 4} 255 ${y + 3} T 271 ${y + 3}" fill="none" stroke="#7A4032" stroke-width="5.5" stroke-linecap="round"/>`;
    case 'pout':
      return `<path d="M 248 ${y + 6} Q 256 ${y - 4} 264 ${y + 6}" fill="none" stroke="#7A4032" stroke-width="5.5" stroke-linecap="round"/>`;
    case 'tiny':
      return `<path d="M 250 ${y + 1} Q 256 ${y + 7} 262 ${y + 1}" fill="none" stroke="#7A4032" stroke-width="5" stroke-linecap="round"/>`;
    case 'cat':
      return `<path d="M 240 ${y + 1} Q 248 ${y + 10} 256 ${y + 1} Q 264 ${y + 10} 272 ${y + 1}" fill="none" stroke="#7A4032" stroke-width="5" stroke-linecap="round"/>`;
    default: // smile
      return `<path d="M 241 ${y - 2} Q 256 ${y + 12} 271 ${y - 2}" fill="none" stroke="#7A4032" stroke-width="5.5" stroke-linecap="round"/>`;
  }
}

function flower(x, y, s = 1) {
  let petals = '';
  for (let i = 0; i < 5; i++) {
    const a = (-90 + i * 72) * Math.PI / 180;
    petals += `<circle cx="${(Math.cos(a) * 11).toFixed(1)}" cy="${(Math.sin(a) * 11).toFixed(1)}" r="8.5" fill="#FFFDF8" stroke="#E0CDB8" stroke-width="2.5"/>`;
  }
  return `<g transform="translate(${x} ${y}) scale(${s})">${petals}<circle r="6" fill="${C.yellow}" stroke="${C.yellowDark}" stroke-width="2.5"/></g>`;
}

// Full-body chibi in 512 coordinate space; head center (256, 200)
export function chibi(o = {}) {
  const eyesType = o.eyes || 'open';
  let leftType = Array.isArray(eyesType) ? eyesType[0] : eyesType;
  let rightType = Array.isArray(eyesType) ? eyesType[1] : eyesType;
  if (eyesType === 'wink') { leftType = 'open'; rightType = 'happy'; }
  const browT = o.brows || 'normal';
  const mouthT = o.mouth || 'smile';
  const blush = o.blush !== false;
  const hairpin = o.hairpin !== false;

  return `
  <!-- chibi -->
  <!-- back hair -->
  <path d="M 256 46 C 146 46 82 128 90 232 C 93 268 104 298 120 320 C 130 300 142 288 156 286 L 356 286 C 370 288 382 300 392 320 C 408 298 419 268 422 232 C 430 128 366 46 256 46 Z" fill="${C.hair}" stroke="${C.hairLine}" stroke-width="4" stroke-linejoin="round"/>
  <!-- neck -->
  <path d="M 237 276 L 275 276 L 273 312 L 239 312 Z" fill="${C.skinShade}" stroke="${C.skinLine}" stroke-width="3.5"/>
  <!-- legs + shoes -->
  <rect x="228" y="452" width="26" height="44" rx="11" fill="${C.skin}" stroke="${C.skinLine}" stroke-width="3.5"/>
  <rect x="262" y="452" width="26" height="44" rx="11" fill="${C.skin}" stroke="${C.skinLine}" stroke-width="3.5"/>
  <rect x="228" y="470" width="26" height="20" rx="4" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="3"/>
  <rect x="262" y="470" width="26" height="20" rx="4" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="3"/>
  <ellipse cx="240" cy="498" rx="19" ry="12" fill="#9C6B48" stroke="#6E4529" stroke-width="3.5"/>
  <ellipse cx="276" cy="498" rx="19" ry="12" fill="#9C6B48" stroke="#6E4529" stroke-width="3.5"/>
  <!-- blouse sleeves -->
  <ellipse cx="178" cy="350" rx="27" ry="31" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="4"/>
  <ellipse cx="334" cy="350" rx="27" ry="31" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="4"/>
  <!-- arms -->
  <rect x="164" y="360" width="28" height="52" rx="14" fill="${C.skin}" stroke="${C.skinLine}" stroke-width="3.5"/>
  <rect x="320" y="360" width="28" height="52" rx="14" fill="${C.skin}" stroke="${C.skinLine}" stroke-width="3.5"/>
  <!-- skirt -->
  <path d="M 176 414 C 212 428 300 428 336 414 L 354 464 C 304 480 208 480 158 464 Z" fill="${C.vest}" stroke="${C.vestLine}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M 210 424 L 202 470 M 256 428 V 474 M 302 424 L 310 470" stroke="#C9A472" stroke-width="3" opacity="0.75" fill="none"/>
  <!-- vest torso -->
  <path d="M 196 328 C 208 308 228 300 256 300 C 284 300 304 308 316 328 L 336 420 C 300 434 212 434 176 420 Z" fill="${C.vest}" stroke="${C.vestLine}" stroke-width="4" stroke-linejoin="round"/>
  <!-- white blouse V opening -->
  <path d="M 256 300 L 212 320 L 256 376 L 300 320 Z" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M 256 302 L 224 320 L 245 338 Z" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M 256 302 L 288 320 L 267 338 Z" fill="${C.blouse}" stroke="${C.blouseLine}" stroke-width="3" stroke-linejoin="round"/>
  <!-- crest -->
  <circle cx="210" cy="374" r="9" fill="${C.yellow}" stroke="${C.yellowDark}" stroke-width="3"/>
  <!-- face -->
  <ellipse cx="256" cy="206" rx="106" ry="98" fill="${C.skin}" stroke="${C.skinLine}" stroke-width="4"/>
  ${blush ? `<ellipse cx="184" cy="252" rx="21" ry="11" fill="#FF9AA8" opacity="0.5"/><ellipse cx="328" cy="252" rx="21" ry="11" fill="#FF9AA8" opacity="0.5"/>` : ''}
  ${mouth(mouthT)}
  ${eye(208, 210, leftType, 'L', 1)}
  ${eye(304, 210, rightType, 'R', 2)}
  ${brow(208, 210, browT, 'L')}
  ${brow(304, 210, browT, 'R')}
  <!-- front hair -->
  <path d="M 148 216 C 134 130 176 44 256 44 C 336 44 378 130 364 216 C 356 182 344 158 330 142 C 322 162 306 174 284 178 C 290 160 290 148 286 136 C 258 162 222 172 190 164 C 196 178 196 190 188 200 C 172 198 158 204 148 216 Z" fill="${C.hair}" stroke="${C.hairLine}" stroke-width="4" stroke-linejoin="round"/>
  <!-- side locks -->
  <path d="M 152 176 C 136 214 134 262 150 302 C 150 272 160 246 178 226 C 168 212 158 196 152 176 Z" fill="${C.hair}" stroke="${C.hairLine}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M 360 176 C 376 214 378 262 362 302 C 362 272 352 246 334 226 C 344 212 354 196 360 176 Z" fill="${C.hair}" stroke="${C.hairLine}" stroke-width="4" stroke-linejoin="round"/>
  <!-- hair shine -->
  <path d="M 190 116 C 212 88 254 74 296 80 C 322 84 342 98 352 114 C 322 98 292 92 260 96 C 232 100 208 108 190 116 Z" fill="${C.hairLight}" opacity="0.9"/>
  ${hairpin ? flower(356, 128, 1) : ''}
  `;
}

/* ---------------- glyph helpers ---------------- */

function dbl(d, { fill = '#fff', stroke = C.icon, sw = 9, ol = 22 } = {}) {
  return `<path d="${d}" fill="#fff" stroke="#fff" stroke-width="${sw + ol}" stroke-linejoin="round" stroke-linecap="round"/>
          <path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>`;
}
function dblPoly(points, { fill = '#fff', stroke = C.icon, sw = 9, ol = 22 } = {}) {
  return `<polygon points="${points}" fill="#fff" stroke="#fff" stroke-width="${sw + ol}" stroke-linejoin="round" stroke-linecap="round"/>
          <polygon points="${points}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>`;
}
export function star(x, y, r, fill = C.yellow, stroke = C.yellowDark) {
  const pts = [];
  for (let i = 0; i < 8; i++) {
    const a = (-90 + i * 45) * Math.PI / 180;
    const rr = i % 2 === 0 ? r : r * 0.42;
    pts.push(`${(x + Math.cos(a) * rr).toFixed(1)},${(y + Math.sin(a) * rr).toFixed(1)}`);
  }
  return `<polygon points="${pts.join(' ')}" fill="${fill}" stroke="${stroke}" stroke-width="3.5" stroke-linejoin="round"/>`;
}

// classic pointer arrow, tip at (x, y), s scales unit path (unit ~33x52)
export function arrowGlyph(x, y, s = 5.2) {
  const pts = [[0, 0], [0, 44], [11, 34], [18.5, 51], [26.5, 47.5], [19, 31], [32, 30]]
    .map(([px, py]) => `${(x + px * s).toFixed(1)},${(y + py * s).toFixed(1)}`).join(' ');
  return { svg: dblPoly(pts, { sw: 8, ol: 20 }), tip: [x, y] };
}

export function questionGlyph(x, y, s = 1, color = C.icon) {
  const d = `M ${x - 16 * s} ${y - 16 * s} C ${x - 16 * s} ${y - 40 * s} ${x + 20 * s} ${y - 42 * s} ${x + 20 * s} ${y - 12 * s} C ${x + 20 * s} ${y + 4 * s} ${x} ${y + 6 * s} ${x} ${y + 26 * s}`;
  return `<g>
    <path d="${d}" fill="none" stroke="#fff" stroke-width="${20 * s + 20}" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="${x}" cy="${y + 46 * s}" r="${9 * s}" fill="#fff" stroke="#fff" stroke-width="${20}"/>
    <path d="${d}" fill="none" stroke="${color}" stroke-width="${15 * s}" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="${x}" cy="${y + 46 * s}" r="${9 * s}" fill="${color}"/>
  </g>`;
}

export function iBeamGlyph(cx, cy, s = 1, color = C.icon) {
  const h = 96 * s, w = 26 * s;
  const d = `M ${cx - w} ${cy - h} H ${cx + w} M ${cx - w} ${cy + h} H ${cx + w} M ${cx} ${cy - h} V ${cy + h}`;
  return `<g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="${d}" stroke="#fff" stroke-width="${22 * s + 20}"/>
    <path d="${d}" stroke="${color}" stroke-width="${22 * s}"/>
  </g>`;
}

export function crosshairGlyph(cx, cy, s = 1, color = C.icon) {
  const r = 40 * s, arm = 86 * s;
  const d = `M ${cx - arm} ${cy} H ${cx + arm} M ${cx} ${cy - arm} V ${cy + arm}`;
  return `<g fill="none" stroke-linecap="round">
    <circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" fill-opacity="0" stroke="#fff" stroke-width="${12 * s + 20}"/>
    <path d="${d}" stroke="#fff" stroke-width="${12 * s + 20}"/>
    <circle cx="${cx}" cy="${cy}" r="${r}" stroke="${color}" stroke-width="${12 * s}"/>
    <path d="${d}" stroke="${color}" stroke-width="${12 * s}"/>
  </g>`;
}

export function prohibitGlyph(cx, cy, r = 74) {
  return `<g>
    <circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#fff" stroke-width="38"/>
    <path d="M ${cx - r * 0.7} ${cy - r * 0.7} L ${cx + r * 0.7} ${cy + r * 0.7}" stroke="#fff" stroke-width="38" stroke-linecap="round"/>
    <circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" fill-opacity="0.28" stroke="${C.red}" stroke-width="17"/>
    <path d="M ${cx - r * 0.7} ${cy - r * 0.7} L ${cx + r * 0.7} ${cy + r * 0.7}" stroke="${C.red}" stroke-width="17" stroke-linecap="round"/>
  </g>`;
}

// double-headed arrow centered at (cx, cy), angle in degrees, total length L
export function doubleArrow(cx, cy, angle, L = 180, color = C.icon) {
  const r = L / 2, hw = 24, hl = 42, sw = 13;
  const pts = [
    [0, -r], [hw, -r + hl], [hw * 0.38, -r + hl], [hw * 0.38, r - hl], [hw, r - hl], [0, r],
    [-hw, r - hl], [-hw * 0.38, r - hl], [-hw * 0.38, -r + hl], [-hw, -r + hl],
  ];
  const p = pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
  return `<g transform="translate(${cx} ${cy}) rotate(${angle})">
    <polygon points="${p}" fill="#fff" stroke="#fff" stroke-width="${sw + 22}" stroke-linejoin="round"/>
    <polygon points="${p}" fill="#fff" stroke="${color}" stroke-width="${sw}" stroke-linejoin="round"/>
  </g>`;
}

export function fourWay(cx, cy, L = 250, color = C.icon) {
  return `<g>${doubleArrow(cx, cy, 0, L, color)}${doubleArrow(cx, cy, 90, L, color)}</g>`;
}

export function upArrowGlyph(cx, cy, s = 1, color = C.icon) {
  const h = 86 * s, hw = 40 * s, hw2 = 16 * s;
  const pts = [[0, -h], [hw, 6 * s], [hw2, 6 * s], [hw2, h], [-hw2, h], [-hw2, 6 * s], [-hw, 6 * s]]
    .map(([x, y]) => `${(cx + x).toFixed(1)},${(cy + y).toFixed(1)}`).join(' ');
  return dblPoly(pts, { sw: 9, ol: 22 });
}

export function pinGlyph(x, y, s = 1, color = C.icon) {
  // tip at (x, y); head above
  const r = 46 * s, cy = y - 118 * s;
  const d = `M ${x} ${y} C ${x - 16 * s} ${y - 34 * s} ${x - r} ${cy + 30 * s} ${x - r} ${cy} A ${r} ${r} 0 1 1 ${x + r} ${cy} C ${x + r} ${cy + 30 * s} ${x + 16 * s} ${y - 34 * s} ${x} ${y} Z`;
  return { svg: `<g>${dbl(d, { fill: '#fff', stroke: color, sw: 8.5, ol: 20 })}<circle cx="${x}" cy="${cy}" r="${16 * s}" fill="${color}" stroke="#fff" stroke-width="5"/></g>`, tip: [x, y] };
}

export function penGlyph(x, y, s = 1, rot = 40) {
  // pen pointing down-left; local coords: tip at (0,0), body extends up-right along +y axis rotated
  const g = `
    <g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">
      <path d="M 0 0 L -18 -42 L 18 -42 Z" fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round"/>
      <path d="M 0 0 L -18 -42 L 18 -42 Z" fill="${C.yellow}" stroke="${C.iconDark}" stroke-width="7" stroke-linejoin="round"/>
      <rect x="-20" y="-128" width="40" height="88" rx="14" fill="#fff" stroke="#fff" stroke-width="20"/>
      <rect x="-20" y="-128" width="40" height="88" rx="14" fill="#fff" stroke="${C.icon}" stroke-width="8"/>
      <rect x="-20" y="-128" width="40" height="30" rx="14" fill="${C.pink}" stroke="${C.icon}" stroke-width="8"/>
      <path d="M -14 -42 H 14" stroke="${C.iconDark}" stroke-width="7" stroke-linecap="round"/>
    </g>`;
  return { svg: g, tip: [x, y] };
}

export function handGlyph(x, y, s = 1, color = C.icon) {
  // fingertip at (x, y); standard pointing hand silhouette below-right
  const pts = `M 0 0
    C 10 0 16 7 16 18 L 16 66
    L 30 52 C 36 47 46 48 50 56 C 53 62 50 68 50 68
    L 52 68 C 58 62 68 62 72 70 C 75 76 72 82 72 82
    L 76 82 C 82 74 96 74 100 84 C 104 94 100 100 100 100
    C 104 110 100 132 88 146 C 76 160 58 164 44 164
    C 24 164 6 152 2 134 L 0 112 Z`;
  return {
    svg: `<g transform="translate(${x} ${y}) scale(${s})">
      <path d="${pts}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/>
      <path d="${pts}" fill="#fff" stroke="${color}" stroke-width="9" stroke-linejoin="round"/>
    </g>`,
    tip: [x, y],
  };
}

export function bolt(cx, cy, rot = 0, s = 1, fill = C.yellow) {
  const pts = [[2, -30], [12, -8], [3, -4], [15, 30], [-7, 4], [2, 0], [-12, -14]]
    .map(([x, y]) => `${(x * s).toFixed(1)},${(y * s).toFixed(1)}`).join(' ');
  return `<g transform="translate(${cx} ${cy}) rotate(${rot})">
    <polygon points="${pts}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/>
    <polygon points="${pts}" fill="${fill}" stroke="${C.icon}" stroke-width="7" stroke-linejoin="round"/>
  </g>`;
}

export function zzz(x, y, s = 1, color = C.icon) {
  const t = (txt, tx, ty, fs) => `<text x="${tx}" y="${ty}" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-size="${fs}" fill="${color}" stroke="#fff" stroke-width="14" paint-order="stroke" stroke-linejoin="round">${txt}</text>`;
  return `<g transform="translate(${x} ${y}) scale(${s})">${t('z', 0, 0, 40)}${t('z', 26, -32, 54)}${t('Z', 66, -74, 74)}</g>`;
}

export function dotsRing(cx, cy, r, n, rot = 0, dot = 11) {
  let out = '';
  for (let i = 0; i < n; i++) {
    const a = (rot + i * 360 / n) * Math.PI / 180;
    const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
    out += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${dot}" fill="#fff" stroke="#fff" stroke-width="16"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${dot}" fill="${C.icon}"/>`;
  }
  return out;
}

/** Compose a full 512 svg doc */
export function svgDoc(inner, defs = '') {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">${defs ? `<defs>${defs}</defs>` : ''}${inner}</svg>`;
}

/** Place chibi via transform */
export function placedChibi(o, { x = 0, y = 0, s = 1, rot = 0 } = {}) {
  return `<g transform="translate(${x} ${y}) rotate(${rot} 256 280) scale(${s})">${chibi(o)}</g>`;
}
