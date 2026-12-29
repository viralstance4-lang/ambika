import Part3D from '@/components/Part3D';
import { marks, partners, promises, reasons, site } from '@/lib/site';

/** The "Why Ambikaa" page of the catalogue */
export const Why = () => (
  <section className="band ink why">
    <div className="head"><h2>Why {site.brand}</h2><p>{site.tagline}</p></div>
    <ul className="reasons">{reasons.map(({ title, text, own }) => <li key={title}><h3>{title}</h3><p>{text}{own && <sup>*</sup>}</p></li>)}</ul>
    <p className="note">* {site.brand}’s own comparison figures. Your range and earnings depend on battery, load, route and hours.</p>
  </section>
);

export const Promises = () => <ul className="promises">{promises.map((t) => <li key={t}>{t}</li>)}</ul>;

export const Partners = () => (
  <section className="band partners">
    <Part3D name="wheel" className="corner" />
    <h2>Our exclusive partners</h2>
    <ul>{partners.map(([n, f]) => <li key={f}><img src={`/img/partner-${f}.webp`} width={360} height={160} alt={n} loading="lazy" /></li>)}</ul>
    <dl>{marks.map(([n, t]) => <div key={n}><dt>{n}</dt><dd>{t}</dd></div>)}</dl>
  </section>
);