import type { Metadata } from 'next';
import { site, waLink, type Product } from '@/lib/site';

const links = [['E-rickshaws', '/e-rickshaw/'], ['Dealership', '/dealership/'], ['About', '/about/'], ['Contact', '/contact/']];

export const meta = (title: string, description: string, path: string, image = '/img/og.jpg'): Metadata => ({
  title, description,
  alternates: { canonical: path },
  openGraph: { title, description, url: path, siteName: site.name, locale: 'en_IN', type: 'website', images: [image] },
  twitter: { card: 'summary_large_image', title, description, images: [image] },
});

export const JsonLd = ({ data }: { data: object }) => (
  <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replace(/</g, '\\u003c') }} />
);

export const Crumbs = ({ items }: { items: [string, string][] }) => (
  <>
    <nav className="crumbs" aria-label="Breadcrumb">
      <a href="/">Home</a>
      {items.map(([n, h], i) => <span key={h}> / {i === items.length - 1 ? n : <a href={h}>{n}</a>}</span>)}
    </nav>
    <JsonLd data={{
      '@context': 'https://schema.org', '@type': 'BreadcrumbList',
      itemListElement: [['Home', '/'], ...items].map(([name, h], i) => ({ '@type': 'ListItem', position: i + 1, name, item: site.url + h })),
    }} />
  </>
);

export function Header() {
  return (
    <>
      {site.preview && <p className="preview">Preview. Content follows the printed catalogue and is awaiting final approval.</p>}
      <header className="top">
        <a href="/" className="brand" aria-label="Ambikaa EV home">
          <img src="/img/logo-mark.webp" width={48} height={48} alt="" /><span>{site.brand}</span>
        </a>
        <nav className="wide" aria-label="Main">{links.map(([n, h]) => <a key={h} href={h}>{n}</a>)}</nav>
        <a className="btn small" href={`tel:${site.phone}`}>Call now</a>
        <details className="menu">
          <summary aria-label="Menu"><i /><i /></summary>
          <nav aria-label="Mobile">{links.map(([n, h]) => <a key={h} href={h}>{n}</a>)}</nav>
        </details>
      </header>
    </>
  );
}

export function Footer() {
  return (
    <footer className="foot">
      <div>
        <img src="/img/logo-mark.webp" width={84} height={84} alt="Ambikaa logo" loading="lazy" />
        <p><b>{site.tagline}</b><br />{site.legalName}<br />{site.street}<br />{site.city}, {site.region}</p>
      </div>
      <nav aria-label="Footer">{links.map(([n, h]) => <a key={h} href={h}>{n}</a>)}</nav>
      <p><a href={`tel:${site.phone}`}>{site.phoneText}</a><a href={`tel:${site.phone2}`}>{site.phone2Text}</a><a href={`mailto:${site.email}`}>{site.email}</a><a href={waLink('Hi, I want to know more about Ambikaa EV.')}>WhatsApp</a></p>
      <small>© {new Date().getFullYear()} {site.legalName}. Range figures depend on load, road and battery condition.</small>
    </footer>
  );
}

export const ProductGrid = ({ items, detailed = false }: { items: Product[]; detailed?: boolean }) => (
  <ul className={`grid ${items.length === 5 ? 'five' : items.length % 2 ? '' : 'pair'}`}>
    {items.map((p) => (
      <li key={p.slug}>
        <a href={`/products/${p.slug}/`}>
          <span className={`shot ${detailed ? 'real' : ''}`}><img src={p.image} width={1000} height={750} loading="lazy" alt={`Ambikaa ${p.name} ${p.kind}`} /></span>
          <h3>{p.name}</h3>
          <p>{detailed ? p.summary : p.use}</p>
          <dl>{p.specs.slice(0, detailed ? 4 : 2).map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
          <span className="more">View {p.name}</span>
        </a>
      </li>
    ))}
  </ul>
);
