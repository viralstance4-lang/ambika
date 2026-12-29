// Turns the product renders (scripts/blender/render-products.ps1) into web pictures:
//   node scripts/product-images.mjs <render folder> [slug ...]
//   node scripts/product-images.mjs --colours <folder>      files <slug>-<colour>-hero.png
//   node scripts/product-images.mjs --parts <folder>        files wheel-00.png ..., from scripts/blender/render-parts.ps1
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';
import { clean } from './clean.mjs';

const args = process.argv.slice(2), hues = args[0] === '--colours', parts = args[0] === '--parts';
const [src, ...only] = hues || parts ? args.slice(1) : args;
const jobs = [];
if (parts) for (const f of fs.readdirSync(src).filter((n) => /^[a-z]+\d?-\d\d\.png$/.test(n))) {
  const [name, i] = f.replace('.png', '').split('-');
  fs.mkdirSync(`public/frames/part/${name}`, { recursive: true });
  jobs.push(async () => (await clean(src, f)).img().avif({ quality: 52, effort: 5 }).toFile(`public/frames/part/${name}/${i}.avif`));
  if (i === (['set4', 'set5', 'lithium', 'loader', 'garbage'].includes(name) ? '29' : '00')) jobs.push(async () => (await clean(src, f)).img().webp({ quality: 82, effort: 6 }).toFile(`public/img/part3d-${name}.webp`));
} else if (hues) for (const f of fs.readdirSync(src).filter((n) => n.endsWith('-hero.png'))) jobs.push(async () => { await (await clean(src, f)).img().resize(960).webp({ quality: 80, effort: 6 }).toFile(`public/img/colour-${f.replace('-hero.png', '')}.webp`); });
else for (const slug of fs.readdirSync(src).filter((n) => !only.length || only.includes(n))) {
  const dir = path.join(src, slug), files = fs.readdirSync(dir), turn = `public/frames/turn/${slug}`;
  fs.mkdirSync(turn, { recursive: true });
  for (const f of files) {
    if (/^(hero|scooter)\.png$/.test(f)) jobs.push(async () => {
      const c = await clean(dir, f);
      await c.img().webp({ quality: 84, effort: 6 }).toFile(`public/img/view-${slug}.webp`);
      await c.img().resize(800).webp({ quality: 80, effort: 6 }).toFile(`public/img/view-${slug}-s.webp`);
    });
    if (/^s\d\d\.png$/.test(f)) jobs.push(async () => { await (await clean(dir, f)).img().avif({ quality: 50, effort: 5 }).toFile(`${turn}/${f.slice(1, 3)}.avif`); });
    // close-ups go in front of the same place as the page, far out of focus
    if (f.startsWith('near-')) jobs.push(async () => {
      const place = await sharp(`public/img/place-${slug}.webp`).extract({ left: 420, top: 120, width: 800, height: 600 }).resize(960, 720).blur(11).modulate({ brightness: 1.05 }).png().toBuffer();
      await sharp(place).composite([{ input: await sharp(path.join(dir, f)).resize(960, 720).png().toBuffer() }]).webp({ quality: 80, effort: 6 }).toFile(`public/img/${f.replace('near-', `near-${slug}-`).replace('.png', '.webp')}`);
    });
  }
}
const run = async () => { while (jobs.length) await jobs.shift()(); };
await Promise.all([run(), run()]);
console.log('done');
