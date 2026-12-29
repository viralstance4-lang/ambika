'use client';
import { useEffect, useRef, useState } from 'react';

/** Pictures of each scene. Loops turn round; actions play once, wait, and run back. Vehicle product slugs are loops too. */
type Set = { dir: string; count: number; w: number; h: number; action?: boolean; file?: (i: number) => string; still: string };
const loop = (n: string): Set => ({ dir: `part/${n}`, count: 30, w: 480, h: 480, still: `part3d-${n}` });
const act = (n: string, w = 480, h = 480): Set => ({ dir: `part/${n}`, count: 30, w, h, action: true, still: `part3d-${n}` });
const sets: Record<string, Set> = {
  wheel: loop('wheel'), battery: loop('battery'), motor: loop('motor'), axle: loop('axle'), phone: loop('phone'),
  set4: act('set4'), set5: act('set5'), lithium: act('lithium'), loader: act('loader', 640, 480), garbage: act('garbage', 640, 480),
  // the home page scroll pictures from the lifted-off body to the finished vehicle
  assembly: { dir: 's', count: 29, w: 800, h: 600, action: true, file: (i) => `f${String(84 + i * 2).padStart(3, '0')}`, still: 'scene-ready-s' },
};
const vehicle = (slug: string): Set => ({ dir: `turn/${slug}`, count: 24, w: 800, h: 600, still: `view-${slug}-s` });
const store = new Map<string, Promise<HTMLImageElement | null>[]>(); // pictures shared by every copy on the page
const ease = (t: number) => (t < 0.5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2);

/**
 * A turning 3D part, a short action or a whole vehicle (product slug), made of rendered pictures.
 * It turns with the scroll, plays by itself every few seconds, and can be dragged. Decorative only.
 */
export default function Part3D({ name, className = '' }: { name: string; className?: string }) {
  const box = useRef<HTMLSpanElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const [set] = useState(() => sets[name] ?? vehicle(name)), { count, w, h } = set;

  useEffect(() => {
    const el = box.current!, cv = canvas.current!, ctx = cv.getContext('2d');
    const saver = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData;
    if (!ctx || saver) return;
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (calm && set.action) return; // the still already shows the finished action
    const phoneTime = name === 'phone' ? 3400 : 1900;
    const frames: (HTMLImageElement | null)[] = [];
    let raf = 0, timer = 0, again = 0, stop = false, ready = false, seen = false, dragged = 0, base = 0, shown = -1, spin = 0, way = -1; // way: an action is at its end (1) or start (-1)

    const paint = (time: number) => {
      raf = 0;
      let extra = 0;
      if (spin) { const t = Math.min(1, (time - spin) / (set.action ? 2600 : phoneTime)); extra = set.action ? t : ease(Math.max(0, t)); if (t >= 1) { spin = 0; if (set.action) { way = -way; if (way < 0) again = window.setTimeout(whirl, 450); } else extra = 0; } else kick(); }
      if (!calm && !set.action) { const r = el.getBoundingClientRect(); base = ((innerHeight - r.top) / (innerHeight + r.height) - 0.5) * 0.7; }
      const at = spin ? (way < 0 ? extra : 1 - extra) : way < 0 ? 0 : 1; // actions: 0 start, 1 end
      const n = set.action ? Math.round(Math.min(1, Math.max(0, at + dragged)) * (count - 1)) : ((Math.round((base + dragged + extra) * count) % count) + count) % count, img = frames[n];
      if (img && n !== shown) { ctx.clearRect(0, 0, w, h); ctx.drawImage(img, 0, 0, w, h); shown = n; el.classList.add('is-on'); }
    };
    const kick = () => { if (!raf && ready) raf = requestAnimationFrame(paint); };
    const whirl = () => { if (ready && seen && !calm && !held && !spin && !document.hidden) { spin = performance.now(); dragged = set.action ? 0 : dragged; kick(); } };

    const load = async () => {
      if (!store.has(name)) store.set(name, Array.from({ length: count }, async (_, i) => {
        const img = new Image(); img.src = `/frames/${set.dir}/${set.file ? set.file(i) : String(i).padStart(2, '0')}.avif`;
        try { await img.decode(); return img; } catch { return null; }
      }));
      frames.push(...await Promise.all(store.get(name)!));
      if (stop || frames.some((f) => !f)) return; // keep the still picture
      ready = true; kick(); whirl();
    };
    let from = 0, held = false;
    const down = (e: PointerEvent) => { held = true; from = e.clientX; cv.setPointerCapture(e.pointerId); };
    const move = (e: PointerEvent) => { if (!held) return; dragged -= (e.clientX - from) / cv.clientWidth; from = e.clientX; kick(); };
    const up = () => { held = false; };
    const onScroll = () => { if (seen) kick(); };

    const near = new IntersectionObserver(([e]) => { if (e.isIntersecting) { near.disconnect(); load(); } }, { rootMargin: '500px' });
    const view = new IntersectionObserver(([e]) => { seen = e.isIntersecting; clearInterval(timer); if (seen) { whirl(); timer = window.setInterval(whirl, 5200); } }, { threshold: 0.4 });
    near.observe(el); view.observe(el);
    addEventListener('scroll', onScroll, { passive: true });
    cv.addEventListener('pointerdown', down); cv.addEventListener('pointermove', move); cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    return () => {
      stop = true; cancelAnimationFrame(raf); clearInterval(timer); clearTimeout(again); near.disconnect(); view.disconnect(); removeEventListener('scroll', onScroll);
      cv.removeEventListener('pointerdown', down); cv.removeEventListener('pointermove', move); cv.removeEventListener('pointerup', up); cv.removeEventListener('pointercancel', up);
    };
  }, [name, set, count, w, h]);

  return (
    <span ref={box} className={`p3d ${w > h ? 'veh' : ''} ${className}`} aria-hidden="true">
      <span className="p3dfloat">
        <img src={`/img/${set.still}.webp`} width={w} height={h} alt="" loading="lazy" />
        <canvas ref={canvas} width={w} height={h} />
      </span>
    </span>
  );
}