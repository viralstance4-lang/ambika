'use client';
import { useEffect, useRef } from 'react';
import boxes from '../lib/wheels.json';

/**
 * Plays the pre-rendered rickshaw frames as the page scrolls. The canvas is fixed
 * between the section backgrounds and their text. Sections with data-scene map to
 * key frames, STEPS apart (same number as in scripts/blender/studio.py).
 * Around each key frame the vehicle holds still while its text is read; there the
 * wheels keep turning from small sheets drawn over the key picture.
 * Reduced motion and data saver keep the still pictures and load no frames.
 * A browser that cannot show AVIF keeps the still pictures too.
 */
const STEPS = 28;
const LAST = STEPS * 5;
const DRIVE = 5;
const SPINS = 6; // wheel angles per spoke gap, first one is the key picture itself
const GUTTER = 16; // spare picture around each wheel area in the sheets
const HOLD = 0.16; // share of the way to the next key frame spent holding
const pad = (n: number, l: number) => String(n).padStart(l, '0');

export default function RickshawScroll() {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const nav = navigator as Navigator & { connection?: { saveData?: boolean } };
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || nav.connection?.saveData) return;
    const canvas = ref.current!;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let stop = false;
    let raf = 0;
    let y = scrollY;
    let shown = '';
    let before = 0; // time of the previous animation frame
    const big = innerWidth >= 700;
    canvas.width = big ? 1280 : 800;
    canvas.height = canvas.width * 0.75;
    ctx.imageSmoothingQuality = 'high';
    const decoded = new Map<number, ImageBitmap | null>(); // decoded frames around the current one
    let ready = false;
    const root = document.documentElement;
    const dir = big ? '/frames/l/' : '/frames/s/';
    const frames: (HTMLImageElement | undefined)[] = [];
    const wheels: (HTMLImageElement | undefined)[] = [];
    const sheets: (HTMLImageElement | undefined)[] = [];
    const els = [...document.querySelectorAll<HTMLElement>('[data-scene]')];
    const story = els.filter((e) => e.dataset.scene !== 'drive');
    const end = els.find((e) => e.dataset.scene === 'drive');
    const stills = story.map((e) => e.querySelector<HTMLImageElement>('.still'));
    const beam = end?.querySelector<HTMLElement>('.beam'); // headlight on the night road, moves with the vehicle
    let marks: { top: number; h: number; mid: number }[] = [];
    let last = { top: 0, h: 0 };

    const nearest = (n: number) => {
      for (let d = 0; d <= LAST; d++) {
        if (frames[n - d]) return n - d;
        if (frames[n + d]) return n + d;
      }
      return -1;
    };

    const draw = (img: CanvasImageSource, key: string) => {
      if (shown === key) return;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      shown = key;
    };

    /** Decode the frames near n off the main thread, so drawing them never stutters */
    const prepare = (n: number) => {
      for (const [k, bmp] of decoded) if (Math.abs(k - n) > 14) { bmp?.close(); decoded.delete(k); }
      for (let d = 0; d <= 9; d++) for (const k of [n + d, n - d]) {
        const img = frames[k];
        if (!img || decoded.has(k)) continue;
        decoded.set(k, null);
        createImageBitmap(img).then((bmp) => { if (!stop && decoded.has(k)) decoded.set(k, bmp); else bmp.close(); }, () => decoded.delete(k));
      }
    };

    /** Key picture i with its wheels turned to one of the SPINS angles */
    const drawKey = (img: HTMLImageElement, i: number, spin: number) => {
      const sheet = spin ? sheets[i] : undefined;
      const key = `k${i}-${sheet ? spin : 0}`;
      if (shown === key) return;
      draw(img, key);
      if (!sheet) return;
      const areas = (boxes as Record<string, number[][]>)[story[i].dataset.scene!];
      const a = sheet.naturalHeight / areas.reduce((s, b) => s + b[3] + 2 * GUTTER, 0), z = canvas.width / 1280;
      let top = 0;
      for (const [x, yy, w, h] of areas) {
        ctx.clearRect(x * z, yy * z, w * z, h * z);
        ctx.drawImage(sheet, ((spin - 1) * (w + 2 * GUTTER) + GUTTER) * a, (top + GUTTER) * a, w * a, h * a, x * z, yy * z, w * z, h * z);
        top += h + 2 * GUTTER;
      }
    };

    const place = (x: number, yy: number) => { canvas.style.transform = `translate3d(calc(${x}px - 50%), calc(${yy}px - 50%), 0)`; };

    const frame = (now: number) => {
      raf = 0;
      const dt = Math.min(50, now - before > 200 ? 16 : now - before);
      before = now;
      const vh = innerHeight, vw = innerWidth;
      const gap = scrollY - y;
      y += Math.abs(gap) < 0.5 || Math.abs(gap) > vh * 3 ? gap : gap * (1 - Math.exp(-dt / 110)); // same glide on 60 and 120 Hz screens
      const tall = vw / vh < 0.85;
      const inEnd = end && last.top < scrollY + vh && last.top + last.h > scrollY;
      const tail = marks[marks.length - 1];
      const inStory = tail && tail.top + tail.h > scrollY;
      canvas.style.visibility = inEnd || inStory ? 'visible' : 'hidden';
      // hide the tour bar once the last part has scrolled past the middle of the screen
      const touring = !inEnd && tail && tail.top + tail.h > scrollY + vh * 0.6;
      if (!touring) delete root.dataset.at;
      let hold = ''; // scene whose key picture is on screen: its part labels show

      if (inEnd) {
        const w = canvas.clientWidth;
        // the road is pinned to the screen for this stretch, the vehicle crosses it once
        const t = Math.min(1, Math.max(0, (y - last.top + vh * 0.15) / (last.h - vh * 0.85)));
        const x = (t - 0.5) * (vw + w);
        const k = Math.floor((((x / (w * 0.075)) * DRIVE) % DRIVE) + DRIVE) % DRIVE;
        const img = wheels[k] ?? wheels.find(Boolean);
        if (img) { draw(img, `d${k}`); place(vw / 2 + x, vh * 0.56); if (beam) { beam.style.transform = canvas.style.transform; beam.style.opacity = '1'; } }
        else { canvas.style.visibility = 'hidden'; if (beam) beam.style.opacity = '0'; } // not loaded yet: do not leave the last story picture over the road
      } else if (inStory) {
        const c = y + vh / 2;
        let i = marks.findIndex((m) => m.mid > c);
        if (i < 0) i = marks.length;
        const a = Math.max(0, i - 1), b = Math.min(marks.length - 1, i);
        // way from one key frame to the next; past the last one keep counting so the wheels go on
        const from = a === b ? Math.max(0, a - 1) : a;
        const way = (c - marks[a].mid) / (marks[Math.min(from + 1, marks.length - 1)].mid - marks[from].mid || vh);
        let t = a === b ? 0 : Math.min(1, Math.max(0, (way - HOLD) / (1 - 2 * HOLD)));
        t = t * 0.8 + t * t * (3 - 2 * t) * 0.2; // nearly even, so the wheels do not stall
        // two spoke gaps of wheel turn per hold, so the angles meet the sequence at both ends
        const turn = Math.round(((a !== b && way > 0.5 ? way - 1 : way) / HOLD) * SPINS);
        const spin = ((turn % SPINS) + SPINS) % SPINS;
        const f = a + t * (b - a);
        const n = Math.round(f * STEPS);
        const key = Math.abs(f - Math.round(f)) < 0.002 ? stills[Math.round(f)] : null;
        const got = nearest(n);
        if (key?.complete && key.naturalWidth) { drawKey(key, Math.round(f), spin); hold = story[Math.round(f)].dataset.scene!; }
        else if (got >= 0) draw(decoded.get(got) ?? frames[got]!, `f${got}`);
        prepare(n);
        const at = story[Math.round(f)].dataset.scene!;
        if (touring && root.dataset.at !== at) root.dataset.at = at;
        const side = (s: number) => (s % 2 ? -1 : 1);
        const s = side(a) + (side(b) - side(a)) * (a === b ? 0 : t);
        place(vw / 2 + (tall ? 0 : s * vw * 0.225), tall ? vh * 0.33 : vh / 2 + 36);
        if (!ready && shown && frames[0]) { ready = true; root.classList.add('is-3d'); }
      }
      if (hold && ready) root.dataset.hold = hold; else delete root.dataset.hold;
      if (Math.abs(scrollY - y) >= 0.5) kick();
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };

    const measure = () => {
      const box = (e: HTMLElement) => { const r = e.getBoundingClientRect(); return { top: r.top + scrollY, h: r.height, mid: r.top + scrollY + r.height / 2 }; };
      marks = story.map(box);
      // Portrait: text sits under the vehicle, so hold when its top edge reaches the vehicle's lower edge
      if (innerWidth / innerHeight < 0.85) story.forEach((e, i) => { const c = e.querySelector('.copy'); if (c) marks[i].mid = box(c as HTMLElement).top - innerHeight * 0.05; });
      // The hero is on screen at scroll 0, so its key frame starts there
      if (marks[0]) marks[0].mid = Math.min(marks[0].mid, innerHeight / 2);
      if (end) last = box(end);
      kick();
    };

    const load = (src: string) => new Promise<HTMLImageElement | undefined>((ok) => {
      const img = new Image();
      img.onload = () => ok(img);
      img.onerror = () => ok(undefined);
      img.src = src;
    });

    const start = async () => {
      // Coarse pass first, so scrolling works early and then gets smoother
      const order: number[] = [];
      for (const step of [14, 7, 4, 2, 1]) for (let i = 0; i <= LAST; i += step) if (!order.includes(i)) order.push(i);
      const jobs = [
        ...order.map((i) => async () => { frames[i] = await load(`${dir}f${pad(i, 3)}.avif`); }),
        ...story.map((e, i) => async () => { sheets[i] = await load(`${dir}w-${e.dataset.scene}.webp`); }),
        ...Array.from({ length: DRIVE }, (_, i) => async () => { wheels[i] = await load(`${dir}d${pad(i, 2)}.avif`); }),
      ];
      jobs.splice(4, 0, ...jobs.splice(order.length, story.length)); // wheel sheets early: they are the first thing to move
      const worker = async () => { while (!stop && jobs.length) { await jobs.shift()!(); kick(); } };
      await Promise.all(Array.from({ length: 5 }, worker));
    };
    const begin = () => {
      if ('requestIdleCallback' in window) requestIdleCallback(() => start(), { timeout: 1500 });
      else setTimeout(start, 300);
    };

    const ro = new ResizeObserver(measure);
    ro.observe(document.body);
    addEventListener('scroll', kick, { passive: true });
    addEventListener('resize', measure);
    if (document.readyState === 'complete') begin();
    else addEventListener('load', begin, { once: true });

    return () => {
      stop = true;
      decoded.forEach((bmp) => bmp?.close());
      delete root.dataset.at;
      delete root.dataset.hold;
      cancelAnimationFrame(raf);
      ro.disconnect();
      removeEventListener('scroll', kick);
      removeEventListener('resize', measure);
      removeEventListener('load', begin);
      root.classList.remove('is-3d');
    };
  }, []);

  return <canvas ref={ref} className="stage" width={1280} height={960} aria-hidden="true" />;
}
