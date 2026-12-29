'use client';
import { useState } from 'react';
import { colours } from '@/lib/site';

/** Pick one of the eight catalogue colours. Models without a 3D picture show the swatches only. */
export default function Colours({ slug, name, pictures }: { slug: string; name: string; pictures: boolean }) {
  const [on, set] = useState(0);
  const [label, , key] = colours[on];
  return (
    <section className={`band mist hues ${pictures ? '' : 'plain'}`}>
      <div>
        <h2>Eight colours</h2>
        <p>{pictures ? <>Pick one to see it on the {name}.</> : <>The {name} is available in all of these.</>}</p>
        <ul>
          {colours.map(([n, hex], i) => (
            <li key={n}>{pictures
              ? <button type="button" aria-pressed={i === on} onClick={() => set(i)}><i style={{ background: hex }} />{n}</button>
              : <span><i style={{ background: hex }} />{n}</span>}</li>
          ))}
        </ul>
      </div>
      {pictures && <figure><img key={key} src={`/img/colour-${slug}-${key}.webp`} width={960} height={720} alt={`Illustration of the ${name} in ${label.toLowerCase()}`} loading="lazy" /><figcaption>{label}. Illustration, the paint shade may differ.</figcaption></figure>}
    </section>
  );
}