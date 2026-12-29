import Part3D from '@/components/Part3D';

/** Eco and battery-EV section. Only plain facts about electric drive and catalogue figures. */
const steps = [['Plug in', 'Normal supply', 'plug'], ['Battery', 'Lead acid or Li-ion', 'battery'], ['Motor', 'Turns it into pull', 'motor'], ['Wheels', 'Move the vehicle', 'wheel']];

export default function Eco({ children }: { children?: React.ReactNode }) {
  return (
    <section className="band mist" id="eco">
      <div className="head"><h2>Clean to run, simple to charge</h2></div>
      <div className="bento">
        <article className="tile flow">
          <h3>A battery EV from plug to wheel</h3>
          <p>There is no petrol, CNG or engine on board. Electricity goes from your socket to the battery, and from the battery to the motor.</p>
          <ol>{steps.map(([t, d, pic]) => <li key={t}>{pic === 'plug' ? <img src="/img/part-plug.webp" width={480} height={360} alt="" loading="lazy" /> : <Part3D name={pic} />}<b>{t}</b><span>{d}</span></li>)}</ol>
        </article>
        <article className="tile leaf">
          <h3>No exhaust smoke</h3>
          <p>An e-rickshaw has no tailpipe, so it adds no smoke to the streets it works on.</p>
        </article>
        <article className="tile quiet">
          <span className="waves" aria-hidden="true">{[34, 62, 46, 78, 30, 14, 8, 6, 6, 6].map((h, i) => <i key={i} style={{ height: `${h}%` }} />)}</span>
          <h3>Quieter rides</h3>
          <p>An electric motor has no engine noise or gear changes.</p>
        </article>
        <article className="tile charge">
          <div><h3>Charge at night, drive by day</h3><p>A full charge takes 6 to 8 hours, or 4 to 5 hours on the Li‑ion GS-Raafel.</p></div>
          <span className="meter" aria-hidden="true"><i /></span>
        </article>
        <article className="tile oil">
          <strong>0</strong>
          <h3>engine oil changes</h3>
          <p>No engine also means no oil filter and no spark plug.</p>
        </article>
      </div>
      {children}
    </section>
  );
}