import { Partners, Why } from '@/components/Brand';
import Part3D from '@/components/Part3D';
import { Crumbs, meta } from '@/components/ui';
import { site } from '@/lib/site';

export const metadata = meta('About Ambikaa: vision and mission', 'Ambikaa E Mobility LLP makes battery e-rickshaws, loaders and garbage vans at Bahadurgarh, Haryana. Read our story, vision, mission and partners.', '/about/');

const parts = [
  ['About us', ['Ambikaa began with a simple idea: change something about the way people travel. It has grown into a passion for reworking everyday transport and the way we commute.', 'With a diverse and growing pan-India dealership network, we have earned one of the best market shares with our first product, the e-rickshaw. Our R&D team uses insights from the ground to build people’s products.']],
  ['Our vision', ['We are committed to supporting the electric vehicle industry and the Government of India in shaping the right future for electric vehicles, and to putting India on the global EV map.', 'We want transport in India to run on electric vehicles that are affordable, efficient and accessible, and to transform last-mile connectivity for all. Natural resources are running out, so our aim is to convert every form of transport to electric.']],
  ['Our mission', ['We reached our first milestone by becoming one of the leading names with our commercial range: e-rickshaw, e-loader and e-garbage van. We are now working on the next generation of products.', 'Our battery-operated rickshaws are technologically advanced and easy to use: charge the battery and drive. We also build to customers’ recommendations, to suit their needs.']],
] as const;

export default function Page() {
  return (
    <>
      <section className="band yellow page"><Crumbs items={[['About', '/about/']]} /><h1>About {site.brand}</h1><p>{site.tagline}. {site.legalName} makes battery e-rickshaws at Bahadurgarh, {site.region}.</p><Part3D name="assembly" /></section>
      {parts.map(([title, text], i) => (
        <section key={title} className={`band ${i % 2 ? 'mist' : ''}`}><div className="two"><div><h2>{title}</h2><Part3D name={['gs-raafel', 'lithium', 'loader'][i]} /></div><div className="prose">{text.map((t) => <p key={t}>{t}</p>)}</div></div></section>
      ))}
      <Why />
      <Partners />
      <section className="band mist"><div className="two">
        <div><h2>Our factory</h2><Part3D name="axle" /></div>
        <div className="prose">
          <p>{site.street}, {site.city}, {site.region}. Please call before you visit.</p>
          <p className="actions"><a className="btn" href="/e-rickshaw/">See e-rickshaws</a><a className="btn line" href="/contact/">Contact us</a></p>
        </div>
      </div></section>
    </>
  );
}