// Cuts the photo behind each home page scene out of a 360 degree photo, with the same
// lens, height and tilt as the Blender camera, so the vehicle stands on the photographed ground.
//   node scripts/places.mjs <folder with the 360 photos> [scene ...]
// Photos: polyhaven.com (CC0), "Tonemapped JPG" of each name below.
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

const FOCAL = 78 / 36; // lens over sensor width, as in scripts/blender/studio.py
const cache = {};
async function pano(dir, name) {
  return (cache[name] ??= await sharp(path.join(dir, `${name}.jpg`), { limitInputPixels: false }).removeAlpha().raw().toBuffer({ resolveWithObject: true }));
}
/** el = camera tilt, yaw = share of the full turn. Box is in vehicle picture widths around its centre. */
function view(p, { el, yaw, w, x0, x1, y0, y1, flip }) {
  const { data, info: { width: W, height: H, channels: C } } = p, h = Math.round(w * (y1 - y0) / (x1 - x0)), out = Buffer.alloc(w * h * 3), c = Math.cos(el), s = Math.sin(el);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const u = (x0 + (x1 - x0) * (i + .5) / w) * (flip ? -1 : 1), v = -(y0 + (y1 - y0) * (j + .5) / h);
    const fy = FOCAL * c + v * s, fz = -FOCAL * s + v * c;
    const X = ((Math.atan2(u, fy) / (2 * Math.PI) + yaw + 1) % 1) * W - .5, Y = Math.min(H - 1.001, Math.max(0, (.5 - Math.atan2(fz, Math.hypot(u, fy)) / Math.PI) * H - .5));
    const a = Math.floor(X), b = Math.floor(Y), p1 = X - a, q = Y - b, a0 = (a + W) % W, a1 = (a + 1) % W, k = (j * w + i) * 3;
    for (let n = 0; n < 3; n++) out[k + n] = (data[(b * W + a0) * C + n] * (1 - p1) + data[(b * W + a1) * C + n] * p1) * (1 - q) + (data[((b + 1) * W + a0) * C + n] * (1 - p1) + data[((b + 1) * W + a1) * C + n] * p1) * q;
  }
  return sharp(out, { raw: { width: w, height: h, channels: 3 } });
}

// No cars in any background (client request): look at the result after changing a direction.
// name: photo, camera tilt (as in POSES), direction, side the vehicle stands on, then colour grading
const SCENES = {
  hero: { photo: 'zwartkops_straight_sunset', el: .13, yaw: .588, side: 1, flip: true, sat: 1.05, light: 1.04 },
  motor: { photo: 'autoshop_01', el: .11, yaw: .172, side: -1, sat: .5, light: 1.1 },
  battery: { photo: 'empty_warehouse_01', el: .2, yaw: .84, side: 1, sat: .5, light: .8 },
  chassis: { photo: 'empty_warehouse_01', el: .16, yaw: .09, side: -1, sat: .4, light: .85 },
  cabin: { photo: 'rural_asphalt_road', el: .36, yaw: .44, side: 1, sat: .75, light: 1 },
  ready: { photo: 'rural_asphalt_road', el: .1, yaw: .5, side: -1, sat: .75, light: 1 },
  drive: { photo: 'hansaplatz', el: .09, yaw: .236, side: 0, sat: .7, light: .8, road: 'road' }, // night; road from scripts/blender/night.py
  // product pages, one place per model, and the workshop floor for the turning view
  'gs-8000': { photo: 'learner_park', el: .13, yaw: .7, side: 1, sat: .7, light: 1.05 },
  'gs-raafel': { photo: 'zwartkops_straight_sunset', el: .13, yaw: .95, side: 1, sat: .9, light: 1 },
  'gs-fine': { photo: 'neuer_zollhof', el: .13, yaw: .45, side: 1, sat: .75, light: 1.05 },
  'gs-garbage': { photo: 'park_parking', el: .13, yaw: .04, side: 1, sat: .7, light: .95 },
  'gs-loader': { photo: 'empty_warehouse_01', el: .13, yaw: .84, side: 1, sat: .55, light: .95 },
  // hidden e-bike pages
  move: { photo: 'modern_evening_street', el: .12, yaw: .9, side: 1, sat: .7, light: 1.05 },
  easy: { photo: 'urban_courtyard_02', el: .12, yaw: .24, side: 1, sat: .85, light: 1.15 },
  moon: { photo: 'vignaioli_night', el: .12, yaw: .4, side: 1, sat: .6, light: .75 },
  floor: { photo: 'autoshop_01', el: .13, yaw: .435, side: 0, sat: .4, light: 1.15 },
};
const L = { w: 1920, x0: -.9, x1: .9, y0: -.62, y1: .62 }, P = { w: 900, x0: -.6, x1: .6, y0: -.8, y1: 1.5 }; // landscape and portrait boxes; same sizes in globals.css
const SIDE = .225 / .62; // how far off centre the vehicle stands on wide screens

/** Colour grade, a little lens blur towards the horizon, and fine grain on the ground so it stays crisp up close */
async function finish(img, box, { el, sat = 1, light = 1 }, blur = box.w / 1100) {
  const base = await img.modulate({ saturation: sat, brightness: light }).sharpen({ sigma: 1 }).raw().toBuffer({ resolveWithObject: true });
  const { data, info: { width: w, height: h } } = base, soft = await sharp(data, { raw: base.info }).blur(blur).raw().toBuffer();
  const far = -FOCAL * Math.tan(el), near = FOCAL * Math.tan(.23 - el) - .06;
  for (let y = 0; y < h; y++) {
    const v = box.y0 + (box.y1 - box.y0) * y / h, m = Math.min(1, Math.max(0, (near - v) / (near - far))), g = 13 * (1 - m);
    for (let x = 0; x < w; x++) { const k = (y * w + x) * 3, n = (Math.random() + Math.random() - 1) * g; for (let c = 0; c < 3; c++) data[k + c] = Math.min(255, Math.max(0, data[k + c] * (1 - m) + soft[k + c] * m + n)); }
  }
  return sharp(data, { raw: base.info });
}
/** Put the rendered night road in front of the photo and let the lamps glow */
async function withRoad(img, box, file) {
  const h = Math.round(box.w * (box.y1 - box.y0) / (box.x1 - box.x0));
  const flat = await sharp(await img.blur(box.w / 1500).linear([.94, .97, 1.12], [0, 0, 2]).png().toBuffer()).composite([{ input: await sharp(file).resize(box.w, h, { fit: 'fill' }).toBuffer() }]).png().toBuffer();
  const bright = await sharp(flat).linear(4, -700).png().toBuffer(); // lamps and lit windows only
  const glow = async (sigma, gain) => sharp(await sharp(bright).blur(sigma).png().toBuffer()).linear([gain, gain * .84, gain * .56], [0, 0, 0]).png().toBuffer();
  return sharp(flat).composite([{ input: await glow(box.w / 160, 2.2), blend: 'screen' }, { input: await glow(box.w / 34, 5), blend: 'screen' }]);
}
const [dir, ...only] = process.argv.slice(2);
for (const [name, s] of Object.entries(SCENES)) {
  if (only.length && !only.includes(name)) continue;
  const p = await pano(dir, s.photo), out = `public/img/place-${name}`;
  const place = async (box, yaw = s.yaw) => { const i = await finish(view(p, { ...s, ...box, yaw }), box, s); return s.road ? withRoad(i, box, path.join(dir, `road${box === P ? '-p' : ''}.png`)) : i; };
  const wide = await (await place(L)).png({ compressionLevel: 1 }).toBuffer();
  await sharp(wide).avif({ quality: 50, effort: 5 }).toFile(`${out}.avif`);
  await sharp(wide).resize(1280).webp({ quality: 70 }).toFile(`${out}.webp`); // for browsers without AVIF
  // portrait screens show the vehicle in the middle: turn the camera so it stands on the same spot
  const yaw = s.yaw + Math.atan(s.side * SIDE / FOCAL) / (2 * Math.PI) * (s.flip ? -1 : 1);
  await (await place(P, yaw)).avif({ quality: 48, effort: 5 }).toFile(`${out}-p.avif`);
  console.log(name, ...['.avif', '.webp', '-p.avif'].map((e) => Math.round(fs.statSync(out + e).size / 1000) + ' KB'));
}
if (!only.length || only.includes('cards')) {
  const card = async (photo, box, s, file) => (await finish(view(await pano(dir, photo), { ...s, ...box }), box, s)).webp({ quality: 76 }).toFile(`public/img/${file}.webp`);
  await card('autoshop_01', { w: 1000, x0: -.6, x1: .6, y0: -.47, y1: .43 }, { el: .13, yaw: .435, sat: .5, light: 1.25 }, 'photo-floor');
  await card('urban_street_01', { w: 1100, x0: -.7, x1: .7, y0: -.45, y1: .45 }, { el: -.32, yaw: .125, sat: .9, light: 1 }, 'photo-trees');
  await card('empty_warehouse_01', { w: 1100, x0: -.7, x1: .7, y0: -.45, y1: .45 }, { el: .1, yaw: .86, sat: .5, light: .8 }, 'photo-garage');
}