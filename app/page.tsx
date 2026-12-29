import RickshawScroll from '@/components/RickshawScroll';
import { Place, Scenery, Ticker } from '@/components/Art';
import { Against, BuySteps, Dash, Pins, details } from '@/components/Details';
import { Partners, Promises, Why } from '@/components/Brand';
import Part3D from '@/components/Part3D';
import Eco from '@/components/Eco';
import Savings from '@/components/Savings';
import EnquiryForm from '@/components/EnquiryForm';
import { JsonLd, ProductGrid, meta } from '@/components/ui';
import { faqs, products, site } from '@/lib/site';

export const metadata = {
  ...meta('E-rickshaw manufacturer: passenger, loader and garbage', 'Ambikaa GS-8000, GS Fine and GS-Raafel passenger e-rickshaws, GS-Loader and GS-Garbage. Up to 200 km on a charge. Compare models, colours and specifications and ask for a price.', '/'),
};

const sizes = '(max-aspect-ratio: 17/20) 104vw, 62vw';

const tour = [['hero', 'Overview'], ['motor', 'Motor'], ['battery', 'Battery'], ['chassis', 'Frame'], ['cabin', 'Cabin'], ['ready', 'Ready']];

const story = [
  { scene: 'motor', tone: 'dark', title: 'The motor drives the rear axle', alt: 'E-rickshaw from behind with its electric motor and differential pulled out',
    text: 'Motor and differential sit together at the back, so power goes straight to the two rear wheels. There is no clutch, no gearbox and no engine oil to change.',
    facts: [['1398 W', 'motor on the GS-8000'], ['48 V, 50 A', 'controller']] },
  { scene: 'battery', tone: 'dark', title: 'The battery rides under the rear seat', alt: 'E-rickshaw with its battery set pulled out from under the rear seat',
    text: 'The heaviest part sits low, close to the rear axle, and charges overnight from a normal supply. Choose lead acid or Li-ion, with 1 to 3 years of battery warranty.',
    facts: [] },
  { scene: 'chassis', tone: 'dark', title: 'A steel frame carries every part', alt: 'Exploded view of the e-rickshaw above its steel chassis, wheels and springs',
    text: 'Body, seats and roof all bolt to one frame. Leaf springs take the load at the rear, and a sprung front fork handles broken roads.',
    facts: [] },
  { scene: 'cabin', tone: 'dark', title: 'Four passengers, face to face', alt: 'E-rickshaw with the roof lifted to show the driver seat and passenger benches',
    text: 'Two foam benches face each other with an open floor between them for bags. The driver has a separate seat in front.',
    facts: [] },
  { scene: 'ready', tone: 'dark', title: 'Back together and ready for the route', alt: 'Assembled e-rickshaw seen from the front',
    text: 'Compare the three passenger models. Range depends on the battery fitted, the load and the road.',
    facts: [] },
];

export default function Home() {
  return (
    <>
      <RickshawScroll />
      <nav className="tour" aria-label="Parts of the e-rickshaw">{tour.map(([id, n]) => <a key={id} href={`#${id}`} data-to={id}>{n}</a>)}</nav>
      <section className="scene light hero" data-scene="hero" id="hero">
        <Scenery scene="hero" />
        <img className="still" src="/img/scene-hero.webp" srcSet="/img/scene-hero-s.webp 800w, /img/scene-hero.webp 1280w" sizes={sizes} width={1280} height={960} alt="Ambikaa e-rickshaw, front three-quarter view" fetchPriority="high" />
        <Pins scene="hero" />
        <div className="copy">
          <h1>Ambikaa <span className="keep">e-rickshaws</span>, part by part</h1>
          <p>A battery three-wheeler for four passengers and a driver. Scroll to pull out the motor, open the battery and lift the body off its frame.</p>
          <p className="actions"><a className="btn" href="/contact/">Get a price</a><a className="btn line" href="/e-rickshaw/">See all models</a></p>
          <Dash />
        </div>
      </section>
      {story.map((s, i) => (
        <section key={s.scene} className={`scene ${s.tone} ${i % 2 ? '' : 'flip'}`} data-scene={s.scene} id={s.scene}>
          <Scenery scene={s.scene} />
          <img className="still" src={`/img/scene-${s.scene}.webp`} srcSet={`/img/scene-${s.scene}-s.webp 800w, /img/scene-${s.scene}.webp 1280w`} sizes={sizes} width={1280} height={960} alt={s.alt} loading="lazy" />
          <Pins scene={s.scene} />
          <div className="copy">
            <h2>{s.title}</h2>
            <p>{s.text}</p>
            {s.facts.length > 0 && <dl className="facts">{s.facts.map(([v, k]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>}
            {details[s.scene]}
          </div>
        </section>
      ))}

      <Ticker words={products.map((p) => p.name)} />
      <Eco><Against /></Eco>
      <section className="band">
        <div className="head"><h2>Choose your e-rickshaw</h2><a href="/e-rickshaw/">Compare all e-rickshaws</a></div>
        <ProductGrid detailed items={products.filter((p) => p.kind === 'e-rickshaw')} />
        <Promises />
      </section>
      <Why />
      <section className="band">
        <Part3D name="battery" className="corner" />
        <h2>What you save on fuel</h2>
        <Savings />
      </section>
      <section className="band mist">
        <div className="two">
          <div><h2>Questions buyers ask</h2><p>Not listed here? Call <a href={`tel:${site.phone}`}>{site.phoneText}</a> and ask us directly.</p><Part3D name="motor" /></div>
          <div className="faq">{faqs.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</div>
        </div>
      </section>

      <Partners />
      <section className="scene dark drive" data-scene="drive">
        <div className="pin">
          <Place scene="drive" /><span className="beam" aria-hidden="true" />
          <div className="copy"><h2>Sell Ambikaa in your city</h2><p>Passenger, garbage and loader e-rickshaws in one range. Send your city and state, and our team will call you.</p><p><a className="btn" href="/dealership/">Apply for a dealership</a></p></div>
        </div>
      </section>
      <section className="band ink" id="enquiry">
        <div className="two">
          <div><h2>Ask for a price</h2><p>Tell us the model and your city. Or call <a href={`tel:${site.phone}`}>{site.phoneText}</a>.</p><BuySteps /></div>
          <EnquiryForm />
        </div>
      </section>
      <JsonLd data={{ '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }} />
    </>
  );
}
