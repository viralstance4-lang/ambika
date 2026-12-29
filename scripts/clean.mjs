// Cleans a Blender picture for the web. Used by images.mjs and product-images.mjs
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

const step = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

/** Fade the ground shadow out before the picture edge, and smooth faint alpha (glass). Returns the vehicle's bounds too. */
export async function clean(src, file, spin = 0) {
  const has = (n) => fs.existsSync(path.join(src, n));
  const { data, info: { width: w, height: h } } = await sharp(path.join(src, file)).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
  // paste the separately rendered wheel areas over the picture
  const base = file.replace('.png', '');
  const boxes = has(`${base}.json`) ? JSON.parse(fs.readFileSync(path.join(src, `${base}.json`))) : [];
  for (const [k, [bx, by, bw, bh]] of boxes.entries()) {
    const part = await sharp(path.join(src, `${base}-p${spin}-${k}.png`)).ensureAlpha().raw().toBuffer();
    for (let y = by; y < by + bh; y++) for (let x = bx; x < bx + bw; x++) {
      const i = (y * w + x) * 4, f = Math.min(1, (Math.min(x - bx, bx + bw - 1 - x, y - by, by + bh - 1 - y) + 1) / 8); // soft join
      for (let q = 0; q < 4; q++) data[i + q] = Math.round(data[i + q] + (part[i + q] - data[i + q]) * f);
    }
  }
  const alpha = new Uint8Array(w * h);
  for (let i = 0; i < w * h; i++) alpha[i] = data[i * 4 + 3];
  let x0 = w, x1 = 0, y0 = h, y1 = 0;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const i = y * w + x;
    let a = alpha[i];
    if (a > 240) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); continue; }
    if (a < 150 && x > 1 && y > 1 && x < w - 2 && y < h - 2) {
      let s = 0, n = 0;
      for (let v = -2; v <= 2; v++) for (let u = -2; u <= 2; u++) { const b = alpha[i + v * w + u]; if (b < 170) { s += b; n++; } }
      if (n > 20) a = s / n;
    }
    const m = Math.max(data[i * 4], data[i * 4 + 1], data[i * 4 + 2]);
    if (m < 40 && y > h * 0.45) {
      const edge = step(0, 0.2, x / w) * step(0, 0.2, 1 - x / w) * step(0, 0.16, 1 - y / h) * step(0.45, 0.62, y / h);
      a = Math.max(0, (a - 26) / 229) * 255 * edge;
    } else if (m < 40) a *= step(8, 45, a); // faint wall shadow, without a hard edge
    data[i * 4 + 3] = a;
  }
  /** Fade everything see-through to nothing at the borders of a crop */
  const vignette = (l, t, cw, ch) => {
    for (let y = t; y < Math.min(h, t + ch); y++) for (let x = l; x < l + cw; x++) {
      const k = (y * w + x) * 4 + 3, u = (x - l) / cw, v = (y - t) / ch;
      if (data[k] <= 240) data[k] *= step(0, 0.14, u) * step(0, 0.14, 1 - u) * step(0, 0.09, 1 - v);
    }
  };
  return { vignette, img: () => sharp(data, { raw: { width: w, height: h, channels: 4 } }), w, h, x0, x1, y0, y1 };
}
