/** The photographed place a scene stands in, cut to match the camera of the vehicle pictures (scripts/places.mjs).
    With the scroll player it stays fixed on screen, so the vehicle keeps its ground while the next place wipes in. */
export const Place = ({ scene }: { scene: string }) => (
  <span className="place" aria-hidden="true">
    <picture>
      <source media="(max-aspect-ratio: 17/20)" type="image/avif" srcSet={`/img/place-${scene}-p.avif`} />
      <source type="image/avif" srcSet={`/img/place-${scene}.avif`} />
      <img src={`/img/place-${scene}.webp`} width={1280} height={882} alt="" loading={scene === 'hero' ? 'eager' : 'lazy'} />
    </picture>
  </span>
);
export const Scenery = ({ scene }: { scene: string }) => <span className="bg" aria-hidden="true"><Place scene={scene} /></span>;

export const Ticker = ({ words }: { words: string[] }) => (
  <div className="ticker" aria-hidden="true"><p>{[0, 1, 2, 3].map((n) => <span key={n}>{words.map((t) => <b key={t}>{t}<i /></b>)}</span>)}</p></div>
);