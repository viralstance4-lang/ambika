// Real vehicle photos, cut out of the client's printed catalogue (scripts/catalog/*.png), as web pictures:
//   node scripts/catalog.mjs
// photo-<name>.webp  product page opening, same 4:3 box as the 3D views      <name>.webp  product cards
import sharp from 'sharp';

// where the front wheel and the near rear wheel touch the ground, as shares of the cut-out
const GROUND = {
  'gs-8000-ms': [[.78, .985], [.12, .675]], 'gs-8000-ss': [[.2, .985], [.94, .635]],
  'gs-fine-ms': [[.15, .985], [.87, .76]], 'gs-fine-ss': [[.75, .985], [.08, .62]],
  'gs-raafel-ms': [[.79, .985], [.1, .665]], 'gs-raafel-ss': [[.2, .985], [.93, .635]],
  'gs-garbage': [[.22, .985], [.91, .785]], 'gs-loader': [[.13, .985], [.795, .7]],
};
for (const [name, [a, b]] of Object.entries(GROUND)) {
  for (const [file, W, H, fit, quality] of [[`photo-${name}`, 1280, 960, .9, 86], [`photo-${name}-s`, 800, 600, .9, 80], [name, 1000, 750, .9, 82]]) {
    const v = await sharp(`scripts/catalog/${name}.png`).resize({ height: Math.round(H * fit), width: Math.round(W * .94), fit: 'inside' }).sharpen(.6).png().toBuffer({ resolveWithObject: true });
    const { width: w, height: h } = v.info, x = Math.round((W - w) / 2), y = Math.round(H * .95 - h);
    const [A, B] = [a, b].map(([p, q]) => [x + p * w, y + q * h]);
    const C = [A[0] + (B[0] - A[0]) * .3, B[1] - h * .05]; // the hidden rear wheel
    const foot = ([X, Y]) => `<ellipse cx="${X}" cy="${Y}" rx="${w * .085}" ry="${h * .016}"/>`;
    const shade = Buffer.from(`<svg width="${W}" height="${H}"><filter id="f" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="${W * .013}"/></filter><filter id="g" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="${W * .004}"/></filter><polygon points="${[A, B, C].map((p) => p.join()).join(' ')}" opacity=".62" stroke="#000" stroke-width="${W * .02}" stroke-linejoin="round" filter="url(#f)"/><g opacity=".7" filter="url(#g)">${foot(A)}${foot(B)}</g></svg>`);
    await sharp({ create: { width: W, height: H, channels: 4, background: '#0000' } }).composite([{ input: shade }, { input: v.data, left: x, top: y }]).webp({ quality, effort: 6 }).toFile(`public/img/${file}.webp`);
  }
}
console.log('done');