import fs from 'fs';
import path from 'path';
import {
  arrowGlyph, questionGlyph, iBeamGlyph, crosshairGlyph, prohibitGlyph,
  doubleArrow, fourWay, upArrowGlyph, pinGlyph, penGlyph, handGlyph, bolt, dotsRing, star,
} from './art.mjs';

const CS = parseFloat(process.env.CHAR_SCALE || '1');
const V2 = path.resolve('./base');
fs.mkdirSync('out/svg', { recursive: true });

const dims = JSON.parse(fs.readFileSync(path.join(V2, 'cut_dims.json'), 'utf8'));

function chibi(variant, { hTarget = 400, bottom = 505, xRight = 504, center = false } = {}) {
  const p = path.join(V2, `cut_${variant}.png`);
  const uri = 'data:image/png;base64,' + fs.readFileSync(p).toString('base64');
  const [w, h] = dims[variant];
  const hT = hTarget * CS;
  const scale = hT / h;
  const w2 = w * scale;
  let x, y;
  if (center) {
    x = 256 - w2 / 2;
    y = 256 - hT / 2;
  } else {
    x = xRight - w2;
    y = bottom - hT;
  }
  return `<image href="${uri}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w2.toFixed(1)}" height="${hT}" preserveAspectRatio="none"/>`;
}

const svgDoc = (inner) =>
  `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="512" height="512" viewBox="0 0 512 512">${inner}</svg>`;

const AR = { x: 16, y: 12, s: 4.8 };
const states = {};
const writeState = (name, inner, hot) => {
  fs.writeFileSync(`out/svg/${name}.svg`, svgDoc(inner));
  states[name] = { hot };
};

// 1 Normal
writeState('arrow',
  chibi('smile') + arrowGlyph(AR.x, AR.y, AR.s).svg,
  [AR.x, AR.y]);

// 2 Help
writeState('help',
  chibi('help') + questionGlyph(206, 92, 0.6) + arrowGlyph(AR.x, AR.y, AR.s).svg,
  [AR.x, AR.y]);

// 3 AppStarting
writeState('appstarting',
  chibi('sleepy') + dotsRing(204, 96, 26, 3, -90, 9.5) + arrowGlyph(AR.x, AR.y, AR.s).svg,
  [AR.x, AR.y]);

// 4 Busy: 8 frames, rotating electric ring around electric chibi
const busyFrames = [];
for (let f = 0; f < 8; f++) {
  const cx = 256, cy = 262, R = 214;
  let ring = '';
  for (let i = 0; i < 8; i++) {
    const aDeg = f * 45 + i * 45;
    const a = aDeg * Math.PI / 180;
    const x = cx + Math.cos(a) * R, y = cy + Math.sin(a) * R;
    ring += bolt(x, y, aDeg + 90, 0.86, i % 2 === 0 ? '#FFD35C' : '#8EDCFF');
  }
  for (let k = 0; k < 2; k++) {
    const a = ((f * 30 + k * 180 + 60) * Math.PI) / 180;
    ring += star(cx + Math.cos(a) * 175, cy + Math.sin(a) * 175, 13, '#FFD35C', '#E3A91E');
  }
  fs.writeFileSync(`out/svg/busy_${f}.svg`, svgDoc(chibi('electric', { hTarget: 380, bottom: 470, center: true }) + ring));
  busyFrames.push(`out/svg/busy_${f}.svg`);
}

// helper for glyph states
const RIGHT = { hTarget: 400, bottom: 505, xRight: 504 };

// 5 Crosshair
writeState('crosshair', chibi('focused', RIGHT) + crosshairGlyph(168, 172, 0.95), [168, 172]);

// 6 IBeam
writeState('ibeam', chibi('focused', RIGHT) + iBeamGlyph(142, 186, 0.95), [142, 186]);

// 7 NWPen
writeState('nwpen', chibi('wink', RIGHT) + penGlyph(92, 300, 0.9, 42).svg, [92, 300]);

// 8 No
writeState('no', chibi('pout', RIGHT) + prohibitGlyph(166, 168, 70), [256, 256]);

// 9-13 resize / move with electric chibi
writeState('sizens', chibi('focused', RIGHT) + doubleArrow(160, 224, 0, 215), [160, 224]);
writeState('sizewe', chibi('focused', RIGHT) + doubleArrow(154, 210, 90, 228), [154, 210]);
writeState('sizenwse', chibi('focused', RIGHT) + doubleArrow(166, 224, -45, 228), [166, 224]);
writeState('sizenesw', chibi('focused', RIGHT) + doubleArrow(166, 224, 45, 228), [166, 224]);
writeState('sizeall', chibi('electric', RIGHT) + fourWay(166, 224, 234), [166, 224]);

// 14 Alternate
writeState('uparrow', chibi('smile', RIGHT) + upArrowGlyph(142, 208, 0.95), [142, 208]);

// 15 Hand / link
writeState('hand', chibi('smile', RIGHT) + handGlyph(104, 86, 0.9).svg, [104, 86]);

// 16 Pin
writeState('pin', chibi('focused', RIGHT) + pinGlyph(140, 332, 0.94).svg, [140, 332]);

// 17 Person
writeState('person', chibi('smile', { hTarget: 452, center: true }), [256, 256]);

const manifest = { states, busy: { frames: busyFrames, hot: [256, 262] } };
fs.writeFileSync('out/svg/manifest.json', JSON.stringify(manifest, null, 2));
console.log('composed', Object.keys(states).length, 'states +', busyFrames.length, 'frames');
