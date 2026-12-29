// Cuts the octagon out of the supplied JPG (white background removed by shape).
import sharp from 'sharp';
const src = 'scripts/logo-source.jpg';
const pts = '229,25 341,68 381,186 338,297 229,342 115,298 77,185 114,72';
const { width, height } = await sharp(src).metadata();
const k = 2;
const mask = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" width="${width * k}" height="${height * k}"><polygon points="${pts}" fill="#fff"/></svg>`);
const cut = await sharp(src).resize(width * k, height * k, { kernel: 'lanczos3' }).ensureAlpha().composite([{ input: mask, blend: 'dest-in' }]).png().toBuffer();
const mark = await sharp(cut).trim().resize(320, 320, { fit: 'contain', background: '#0000' }).png().toBuffer();
await sharp(mark).webp({ quality: 86 }).toFile('public/img/logo-mark.webp');
await sharp(mark).resize(192, 192).png({ palette: true }).toFile('public/img/icon.png');
console.log('logo', width, height);