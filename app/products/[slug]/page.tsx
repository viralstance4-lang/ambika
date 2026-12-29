import Part3D from '@/components/Part3D';
import { notFound } from 'next/navigation';
import EnquiryForm from '@/components/EnquiryForm';
import Savings from '@/components/Savings';
import Colours from '@/components/Colours';
import { Promises } from '@/components/Brand';
import Turn from '@/components/Turn';
import { Place, Scenery } from '@/components/Art';
import { details } from '@/components/Details';
import { Crumbs, JsonLd, ProductGrid, meta } from '@/components/ui';
import { faqs, features, products, waLink, type Product } from '@/lib/site';

type Props = { params: Promise<{ slug: string }> };
export const dynamicParams = false;
export const generateStaticParams = () => products.map(({ slug }) => ({ slug }));

export async function generateMetadata({ params }: Props) {
  const { slug } = await params;
  const p = products.find((x) => x.slug === slug);
  if (!p) return {};
  const label = p.name.toLowerCase().includes('rickshaw') ? p.name : `${p.name} ${p.kind}`;
  return meta(`${label}: specs and price enquiry`, `${p.summary} See specifications and ask Ambikaa EV for the current price.`, `/products/${slug}/`);
}

/** Close-up pictures: [file, title, text]. The text only says what the picture shows. */
const front = ['front', 'Headlight behind a steel guard', 'A round headlight sits between two chrome springs. The tubular guard runs around the front and carries the indicators.'];
const dash = ['dash', 'Handlebar steering', 'The driver steers with a handlebar. The digital speedometer sits in the middle, with a mirror on each side and a wiper on the windshield.'];
const rear = ['rear', 'Lights you can see from behind', 'Tail light, indicator and reverse light are stacked at both corners, above a tubular rear bumper.'];
const looks = (p: Product) => p.kind === 'e-bike' ? [
  ['lamp', 'Round headlamp', 'The headlamp sits in the handlebar cowl, with the indicators just below on the front panel.'],
  ['seat', 'One long seat', 'A padded seat in one piece, with a grab rail behind it.'],
  ['deck', 'Flat step-through floor', 'Step on from either side. The ribbed mat keeps shoes from slipping, and there is space for a bag.'],
  ['hub', 'Springs on both sides', 'A coil spring on each side of the rear wheel takes the knocks from potholes and speed breakers.'],
] : p.slug === 'gs-loader' ? [
  ['body', 'Open tray for goods', 'A flat ribbed floor with raised sides and a low rail on top for tying down the load.'], front, dash, rear,
] : p.slug === 'gs-garbage' ? [
  ['body', 'Closed collection body', 'Two lids with handles close over the load, so waste stays covered between stops.'], front, dash, rear,
] : [front, ['cabin', 'Benches that face each other', 'Passengers step onto an open floor and sit face to face. Side rails, grab handles and a fire extinguisher are within reach.'], dash, rear];

/** Small detail photos from the catalogue pages of the GS-8000 and GS Fine */
const rounds = [['light', 'LED headlight'], ['shockers', 'Heavy-duty shockers'], ['chassis', 'Heavy chassis'], ['body', 'Rustproof SS body'], ['seat', 'PU foam seat'], ['paint', 'Sparkle paint']];

const questions = (p: Product): [string, string][] => {
  const pick = (...n: number[]) => n.map((i) => faqs[i]);
  if (p.builds) return pick(0, 1, 2, 3, 4, 5, 6);
  if (p.kind === 'e-rickshaw') return pick(0, 7, 3, 4, 5);
  return [
    [`How much does the ${p.name} cost?`, 'The price depends on the battery and your state. Send an enquiry and we will share the current on-road price.'],
    [`What are the range and battery of the ${p.name}?`, 'Ask us for the current spec sheet. We will send the battery options and the range for each one.'],
    [`Can I see the ${p.name} before I buy?`, 'Call us before you visit, and we will tell you if one is on display and where.'],
  ];
};

/** 3D scenes beside the specifications and the questions, chosen for what each model is about */
const scenes: Record<string, [string, string]> = {
  'gs-8000': ['set4', 'wheel'], 'gs-fine': ['set5', 'motor'], 'gs-raafel': ['lithium', 'axle'], 'gs-garbage': ['garbage', 'battery'], 'gs-loader': ['loader', 'axle'],
};

export default async function Page({ params }: Props) {
  const { slug } = await params;
  const p = products.find((x) => x.slug === slug);
  if (!p) notFound();
  const list: [string, string] = p.kind === 'e-bike' ? ['E-bikes', '/e-bike/'] : ['E-rickshaws', '/e-rickshaw/'];
  const figures = [p.specs[0], p.specs[1], p.specs.find(([k]) => k === 'Charging time')!];
  const ask = waLink(`Hi, please send the full spec sheet of the Ambikaa ${p.name}.`);
  return (
    <>
      <section className="scene dark intro">
        <Scenery scene={slug} />
        <img className="still" src={`/img/photo-${p.photo}.webp`} srcSet={`/img/photo-${p.photo}-s.webp 800w, /img/photo-${p.photo}.webp 1280w`} sizes="(max-aspect-ratio: 17/20) 104vw, 62vw" width={1280} height={960} alt={`Ambikaa ${p.name} ${p.kind}`} fetchPriority="high" />
        <div className="copy">
          <Crumbs items={[list, [p.name, `/products/${slug}/`]]} />
          <h1>{p.name.split(' ').map((word) => [<span key={word} className="keep">{word}</span>, ' '])}</h1>
          <p>{p.summary}</p>
          {figures.length > 0 && <dl className="facts">{figures.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>}
          <p className="actions"><a className="btn sun" href="#enquiry">Get a price</a><a className="btn line" href={waLink(`Hi, please share the price of the Ambikaa ${p.name}.`)}>WhatsApp us</a></p>
        </div>
      </section>

      {p.builds && (
        <section className="band">
          <div className="head"><h2>Two builds</h2><p>Same motor, battery and seating. The frame is different.</p></div>
          <ul className="builds">{p.builds.map((b) => <li key={b.name}><span className="shot real"><img src={`/img/${b.photo}.webp`} width={1000} height={750} alt={`Ambikaa ${p.name} ${b.name}`} loading="lazy" /></span><h3>{p.name} {b.name}</h3><p>{b.text}</p></li>)}</ul>
        </section>
      )}
      {p.colours && <Colours slug={slug} name={p.name} pictures={!!p.spin} />}

      {p.spin && <Turn slug={slug} name={`Ambikaa ${p.name}`}><Place scene="floor" /></Turn>}

      <section className="band">
        <div className="head"><h2>Built in as standard</h2></div>
        {p.builds && p.slug !== 'gs-raafel' && <ul className="rounds">{rounds.map(([f, t]) => <li key={f}><img src={`/img/part-${slug}-${f}.webp`} width={280} height={280} alt="" loading="lazy" />{t}</li>)}</ul>}
        <ul className="feats">{features.map(([t, d]) => <li key={t}><h3>{t}</h3><p>{d}</p></li>)}</ul>
        <Promises />
      </section>

      {p.spin && <section className="band mist">
        <div className="head"><h2>A closer look</h2><p>{p.builds ? 'Illustrations. Details can differ between the MS and SS builds.' : 'Illustrations. The actual vehicle may look a little different.'}</p></div>
        <ul className="looks">
          {looks(p).map(([pic, title, text]) => (
            <li key={pic}><span><img src={`/img/near-${slug}-${pic}.webp`} width={960} height={720} alt={`${title} on the Ambikaa ${p.name}, illustration`} loading="lazy" /></span><div><h3>{title}</h3><p>{text}</p></div></li>
          ))}
        </ul>
      </section>}

      <section className="band">
        <div className="two">
          <div><h2>Specifications</h2><p>From the Ambikaa catalogue. Range depends on the battery fitted, the load and the road.</p><p><a className="btn" href={ask}>Ask for the full spec sheet</a></p><Part3D name={scenes[slug][0]} /></div>
          <table className="sheet"><tbody>{p.specs.map(([k, v]) => <tr key={k}><th scope="row">{k}</th><td>{v}</td></tr>)}</tbody></table>
        </div>
        {p.builds && <div className="extra">{details.ready}</div>}
      </section>

      {p.kind === 'e-rickshaw' && <section className="band ink"><h2>What you save on fuel</h2><Savings /></section>}

      <section className="band mist">
        <div className="two">
          <div><h2>Questions about the {p.name}</h2><Part3D name={scenes[slug][1]} /></div>
          <div className="faq">{questions(p).map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</div>
        </div>
      </section>
      <section className="band ink" id="enquiry">
        <div className="two"><div><h2>Ask for a price</h2><p>We will call you with the on-road price for your state.</p></div><EnquiryForm model={p.name} /></div>
      </section>
      <section className="band"><h2>Other models</h2><ProductGrid detailed items={products.filter((x) => x.kind === p.kind && x.slug !== slug)} /></section>
      <JsonLd data={{ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: questions(p).map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }} />
    </>
  );
}
