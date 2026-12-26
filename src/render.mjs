import sharp from 'sharp';
import fs from 'fs';
import path from 'path';

fs.mkdirSync('out/png', { recursive: true });
const manifest = JSON.parse(fs.readFileSync('out/svg/manifest.json', 'utf8'));

const jobs = [];
for (const [name, _] of Object.entries(manifest.states)) jobs.push(name);
manifest.busy.frames.forEach((f) => jobs.push(path.basename(f, '.svg')));

let next = 0;
const worker = async () => {
  while (next < jobs.length) {
    const name = jobs[next++];
    const svg = fs.readFileSync(`out/svg/${name}.svg`);
    await sharp(svg, { density: 144 }).resize(1024, 1024, { fit: 'fill' }).png().toFile(`out/png/${name}.png`);
  }
};
await Promise.all(Array.from({ length: 8 }, worker));
console.log('rendered', jobs.length);
