import type { Metadata, Viewport } from 'next';
import { Saira } from 'next/font/google';
import { Header, Footer, JsonLd } from '@/components/ui';
import { site, waLink } from '@/lib/site';
import './globals.css';

const saira = Saira({ subsets: ['latin'], axes: ['wdth'], display: 'swap', variable: '--font' });

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: { default: site.name, template: `%s | ${site.name}` },
  robots: site.preview ? { index: false, follow: false } : { index: true, follow: true },
  icons: { icon: '/img/icon.png', apple: '/img/icon.png' },
};
export const viewport: Viewport = { themeColor: '#f4ec1c' };

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en-IN" className={saira.variable}>
      <body>
        <a className="skip" href="#main">Skip to content</a>
        <Header />
        <main id="main">{children}</main>
        <Footer />
        <a className="wa" href={waLink('Hi, I want to know more about Ambikaa EV.')}>WhatsApp</a>
        <JsonLd data={{
          '@context': 'https://schema.org', '@type': 'Organization', name: site.name, legalName: site.legalName,
          url: site.url, logo: `${site.url}/img/icon.png`, image: `${site.url}/img/og.jpg`, telephone: [site.phone, site.phone2], slogan: site.tagline, email: site.email,
          address: { '@type': 'PostalAddress', streetAddress: site.street, addressLocality: site.locality, addressRegion: site.region, postalCode: site.postcode, addressCountry: 'IN' },
        }} />
      </body>
    </html>
  );
}
