// Turns the Blender PNGs into web images:  node scripts/images.mjs <render folder>
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';
import { clean as cleanFrom } from './clean.mjs';

const src = process.argv[2];
const clean = (file, spin) => cleanFrom(src, file, spin);
const has = (n) => fs.existsSync(path.join(src, n));
for (const d of ['public/img', 'public/frames/l', 'public/frames/s']) fs.mkdirSync(d, { recursive: true });
const GUTTER = 16; // extra picture around each wheel area, so neighbours do not bleed in; same as in RickshawScroll.tsx
const SPINS = 6; // --wheels value of the key renders; same as in RickshawScroll.tsx

const todo = [];
const sheets = {};
for (const f of fs.readdirSync(src).filter((n) => /^[fd]\d+\.png$/.test(n)))
  todo.push(async () => {
    const c = await clean(f), n = f.replace('.png', '.avif'); // AVIF keeps the soft shadow free of bands at half the size
    await c.img().avif({ quality: 48, effort: 5 }).toFile(`public/frames/l/${n}`);
    await c.img().resize(640).avif({ quality: 46, effort: 5 }).toFile(`public/frames/s/${n}`);
  });
for (const n of ['hero', 'motor', 'battery', 'chassis', 'cabin', 'ready'])
  if (has(`key-${n}.png`)) todo.push(async () => {
    const c = await clean(`key-${n}.png`);
    await c.img().webp({ quality: 82, effort: 6 }).toFile(`public/img/scene-${n}.webp`);
    await c.img().resize(800).webp({ quality: 78, effort: 6 }).toFile(`public/img/scene-${n}-s.webp`);
    // One sheet per key picture: a row per wheel area, a column per spin angle
    if (!has(`key-${n}.json`)) return;
    const boxes = JSON.parse(fs.readFileSync(path.join(src, `key-${n}.json`)));
    const layers = [];
    for (let p = 1; p < SPINS; p++) {
      const png = await (await clean(`key-${n}.png`, p)).img().png({ compressionLevel: 1 }).toBuffer();
      let top = 0;
      for (const [left, y, width, height] of boxes) {
        layers.push({ input: await sharp(png).extract({ left: left - GUTTER, top: y - GUTTER, width: width + 2 * GUTTER, height: height + 2 * GUTTER }).png().toBuffer(), left: (p - 1) * (width + 2 * GUTTER), top });
        top += height + 2 * GUTTER;
      }
    }
    const width = (Math.max(...boxes.map((b) => b[2])) + 2 * GUTTER) * (SPINS - 1), height = boxes.reduce((s, b) => s + b[3] + 2 * GUTTER, 0);
    const sheet = await sharp({ create: { width, height, channels: 4, background: '#0000' } }).composite(layers).png().toBuffer();
    await sharp(sheet).webp({ quality: 80, effort: 6 }).toFile(`public/frames/l/w-${n}.webp`);
    await sharp(sheet).resize(width * 0.625).webp({ quality: 76, effort: 6 }).toFile(`public/frames/s/w-${n}.webp`);
    sheets[n] = boxes;
  });
const items = { // e-rickshaw cards are photos now: scripts/catalog.mjs
  move: 'move-scooter', easy: 'easy-scooter', moon: 'moon-scooter' };
for (const [out, n] of Object.entries(items))
  if (has(`${n}.png`)) todo.push(async () => {
    const c = await clean(`${n}.png`);
    // crop to the vehicle with a margin, at 4:3
    const cw = Math.min(c.w, Math.round(Math.max((c.x1 - c.x0) * 1.2, (c.y1 - c.y0) * 1.24 * 4 / 3))), ch = Math.round(cw * 0.75);
    const left = Math.round(Math.min(c.w - cw, Math.max(0, (c.x0 + c.x1) / 2 - cw / 2))), top = Math.round(Math.min(c.h - ch, Math.max(0, (c.y0 + c.y1) / 2 - ch / 2)));
    c.vignette(left, top, cw, ch);
    await c.img().extract({ left, top, width: cw, height: Math.min(ch, c.h - top) }).resize(1000, 750).webp({ quality: 80, effort: 6 }).toFile(`public/img/${out}.webp`);
  });
// close-ups for the battery EV section, on light grey
for (const n of ['plug', 'battery', 'motor', 'wheel'])
  if (has(`part-${n}.png`)) todo.push(() => sharp(path.join(src, `part-${n}.png`)).resize(480, 360).flatten({ background: '#dfe2e5' }).webp({ quality: 82 }).toFile(`public/img/part-${n}.webp`));
if (has('key-hero.png')) todo.push(async () => {
  const c = await clean('key-hero.png');
  const bg = Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><defs><radialGradient id="g" cx="62%" cy="42%" r="75%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#bfc4c9"/></radialGradient></defs><rect width="1200" height="630" fill="url(#g)"/></svg>');
  await sharp(bg).composite([{ input: await c.img().resize(840, 630).png().toBuffer(), left: 350, top: 0 }, { input: 'public/img/logo-mark.webp', left: 50, top: 155 }]).jpeg({ quality: 86 }).toFile('public/img/og.jpg');
});
const run = async () => { while (todo.length) await todo.shift()(); };
await Promise.all([run(), run()]);
if (Object.keys(sheets).length) fs.writeFileSync('lib/wheels.json', JSON.stringify(sheets) + '\n');
const size = (d) => fs.readdirSync(d).reduce((s, f) => s + fs.statSync(path.join(d, f)).size, 0);
for (const d of ['public/frames/l', 'public/frames/s']) console.log(d, fs.readdirSync(d).length, 'files', (size(d) / 1e6).toFixed(2), 'MB');
