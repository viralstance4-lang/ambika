'use client';
import { useEffect, useRef, useState } from 'react';

const COUNT = 24; // pictures in one full turn, as in scripts/blender/render-products.ps1
const views: [string, number][] = [['Front', 0.864], ['Left side', 0.115], ['Rear', 0.365], ['Right side', 0.615]]; // share of the turn at which each side faces the reader
const wrap = (n: number) => ((n % 1) + 1) % 1;

/** The vehicle on a workshop floor. Scrolling turns it once; dragging, the slider or the buttons turn it too. */
export default function Turn({ slug, name, children }: { slug: string; name: string; children: React.ReactNode }) {
  const section = useRef<HTMLElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const slider = useRef<HTMLInputElement>(null);
  const go = useRef<(to: number, exact?: boolean) => void>(() => {});
  const [side, setSide] = useState('');

  useEffect(() => {
    const el = section.current!, cv = canvas.current!, ctx = cv.getContext('2d');
    if (!ctx) return;
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const frames: (HTMLImageElement | undefined)[] = [];
    let raf = 0, stop = false, started = false, scrolled = 0, added = 0, now = 0, shown = -1, last = 0, label = '';

    const target = () => scrolled + added;
    const paint = (time: number) => {
      raf = 0;
      const dt = Math.min(50, time - last || 16); last = time;
      const gap = target() - now;
      now += Math.abs(gap) < 0.001 ? gap : gap * (1 - Math.exp(-dt / 120));
      const n = Math.round(wrap(now) * COUNT) % COUNT;
      let img = frames[n], k = n;
      for (let d = 1; !img && d < COUNT; d++) { k = (n + d) % COUNT; img = frames[k]; }
      if (img && shown !== k) {
        ctx.clearRect(0, 0, cv.width, cv.height); ctx.drawImage(img, 0, 0, cv.width, cv.height); shown = k;
        el.classList.add('is-on');
      }
      if (slider.current) slider.current.value = String(Math.round(wrap(now) * 360));
      const near = views.find(([, v]) => Math.abs(wrap(now - v + 0.5) - 0.5) < 0.07)?.[0] ?? '';
      if (near !== label) setSide((label = near));
      if (now !== target()) kick();
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(paint); };
    go.current = (to, exact) => { load(); const d = wrap(to - target() + 0.5) - 0.5; added += d; if (exact) now = target(); kick(); };

    const load = async () => {
      if (started) return;
      started = true;
      const order = [...Array(COUNT).keys()].sort((a, b) => (a % 4 ? 1 : 0) - (b % 4 ? 1 : 0)); // every fourth first
      const worker = async () => {
        for (let i = order.shift(); i !== undefined && !stop; i = order.shift()) {
          const img = new Image(); img.src = `/frames/turn/${slug}/${String(i).padStart(2, '0')}.avif`;
          try { await img.decode(); frames[i] = img; shown = -1; kick(); } catch { /* keep the still picture */ }
        }
      };
      await Promise.all([worker(), worker(), worker(), worker()]);
    };
    const onScroll = () => {
      if (calm) return;
      const r = el.getBoundingClientRect(), way = r.height - innerHeight;
      if (way > 0) scrolled = Math.min(1, Math.max(0, -r.top / way));
      kick();
    };
    let from = 0, held = false;
    const down = (e: PointerEvent) => { held = true; from = e.clientX; cv.setPointerCapture(e.pointerId); load(); };
    const move = (e: PointerEvent) => { if (!held) return; added -= (e.clientX - from) / cv.clientWidth; from = e.clientX; kick(); };
    const up = () => { held = false; };

    const saver = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData;
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting && !saver) load(); }, { rootMargin: '700px' });
    io.observe(el);
    addEventListener('scroll', onScroll, { passive: true });
    cv.addEventListener('pointerdown', down); cv.addEventListener('pointermove', move); cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    onScroll();
    return () => { stop = true; cancelAnimationFrame(raf); io.disconnect(); removeEventListener('scroll', onScroll); cv.removeEventListener('pointerdown', down); cv.removeEventListener('pointermove', move); cv.removeEventListener('pointerup', up); cv.removeEventListener('pointercancel', up); };
  }, [slug]);

  return (
    <section className="turn" ref={section}>
      <div className="turnpin">
        {children}
        <h2>See it from every side</h2>
        <img className="turnstill" src={`/img/view-${slug}-s.webp`} width={800} height={600} alt="" loading="lazy" />
        <canvas ref={canvas} width={800} height={600} role="img" aria-label={`Illustration of the ${name}, turning`} />
        <div className="turnbar">
          <div>{views.map(([n, v]) => <button key={n} type="button" aria-pressed={side === n} onClick={() => go.current(v)}>{n}</button>)}</div>
          <input ref={slider} type="range" min="0" max="360" defaultValue="0" aria-label="Turn the vehicle" onInput={(e) => go.current(Number(e.currentTarget.value) / 360, true)} />
        </div>
      </div>
    </section>
  );
}
