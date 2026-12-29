/** Labels on the vehicle: [x %, y %, direction, line length as share of the picture width, text, hide on phones] */
type Pin = [number, number, 'up' | 'down' | 'left' | 'right', number, string, boolean?];
const pins: Record<string, Pin[]> = {
  hero: [[45, 20, 'up', 0.05, 'Ribbed roof'], [71, 38, 'up', 0.19, 'Patterned seats'], [24, 38, 'left', 0.03, 'Curved windshield', true], [31, 58, 'left', 0.08, 'Spring front fork', true], [76, 70, 'down', 0.1, 'Alloy wheels']],
  motor: [[78, 76, 'down', 0.06, 'Motor'], [87, 77, 'down', 0.11, 'Differential'], [60, 78, 'down', 0.08, 'Rear wheel']],
  battery: [[27, 65, 'left', 0.07, 'Battery set'], [22, 50, 'left', 0.04, 'Rear seat', true], [28, 81, 'down', 0.06, 'Rear axle']],
  chassis: [[62, 17, 'right', 0.09, 'Roof'], [57, 37, 'right', 0.12, 'Seats'], [64, 58, 'right', 0.07, 'Body panels'], [28, 66, 'left', 0.03, 'Batteries'], [48, 78, 'down', 0.09, 'Steel frame']],
  cabin: [[26, 56, 'left', 0.05, 'Rear bench'], [46, 52, 'up', 0.09, 'Middle bench', true], [65, 47, 'up', 0.06, 'Handlebar'], [37, 67, 'down', 0.14, 'Open floor']],
  ready: [[66, 36, 'right', 0.08, 'Wiper'], [62, 54, 'right', 0.13, 'Headlight'], [70, 65, 'right', 0.05, 'Front guard'], [37, 32, 'left', 0.14, 'Fire extinguisher', true]],
};
export const Pins = ({ scene }: { scene: string }) => (
  <ul className="pins">{pins[scene].map(([x, y, dir, len, text, wide]) => (
    <li key={text} className={`${dir} ${wide ? 'wideonly' : ''}`} style={{ left: `${x}%`, top: `${y}%`, '--l': len } as React.CSSProperties}><span>{text}</span></li>
  ))}</ul>
);

/** Instrument panel in the hero */
export const Dash = () => (
  <div className="dash">
    <dl>
      <div>
        <dt>Range per charge</dt><dd>100–150 <small>km</small></dd>
        <span className="lane" aria-hidden="true" />
      </div>
      <div>
        <dt>Motor</dt><dd>1398 <small>W</small></dd>
        <svg viewBox="0 0 120 34" aria-hidden="true">
          {Array.from({ length: 21 }, (_, i) => <path key={i} d={`M${4 + i * 5.6} ${i % 5 ? 18 : 10}V30`} stroke={i < 12 ? '#f4ec1c' : '#74797f'} strokeWidth="2.4" />)}
          <path className="needle" d="M65.6 2V34" stroke="#fff" strokeWidth="3" />
        </svg>
      </div>
      <div>
        <dt>Charging</dt><dd>6–8 <small>hours</small></dd>
        <span className="cells" aria-hidden="true">{[0, 1, 2, 3, 4, 5].map((i) => <i key={i} style={{ animationDelay: `${0.5 + i * 0.12}s` }} />)}</span>
      </div>
      <div>
        <dt>Seats</dt><dd>4 <small>+ driver</small></dd>
        <span className="heads" aria-hidden="true">{[0, 1, 2, 3, 4].map((i) => <i key={i} />)}</span>
      </div>
    </dl>
    <p>GS-8000 figures. Range depends on the battery fitted.</p>
  </div>
);

const hours = ['10 pm', '12', '2', '4', '6 am'];
export const details: Record<string, React.ReactNode> = {
  motor: (
    <ol className="chain">
      {[['Battery', 'sends current'], ['Controller', 'follows the throttle'], ['Motor', 'spins the shaft'], ['Differential', 'splits it to two wheels']].map(([t, d]) => <li key={t}><b>{t}</b>{d}</li>)}
    </ol>
  ),
  battery: (
    <div className="panel">
      <p className="sum"><span><b>48 V</b>GS-8000, 4 batteries</span><span><b>60 V</b>GS Fine, 5 batteries</span><span><b>Li-ion</b>GS-Raafel</span></p>
      <div className="night">
        <p>6 to 8 hours: plug in at 10 pm, full by 6 am</p>
        <span className="fill" aria-hidden="true"><i /></span>
        <span className="hours" aria-hidden="true">{hours.map((h) => <span key={h}>{h}</span>)}</span>
      </div>
    </div>
  ),
  chassis: (
    <ol className="layers">
      {[['Roof', 'Ribbed roof, windshield and the pillars that hold them'], ['Seats', 'Two passenger benches with side rails'], ['Body', 'Rear tub, middle box and front cowl'], ['Batteries', 'Set low at the back'], ['Frame', 'Steel rails, axle, leaf springs and three wheels']].map(([t, d]) => <li key={t}><b>{t}</b><span>{d}</span></li>)}
    </ol>
  ),
  cabin: (
    <figure className="plan">
      <svg viewBox="0 0 420 150" role="img" aria-label="Seating plan from above: two seats at the rear facing forward, open floor, two seats in the middle facing back, driver in front">
        <path d="M22 14H300C352 14 398 48 398 75S352 136 300 136H22A12 12 0 0 1 10 124V26A12 12 0 0 1 22 14Z" fill="#fff" stroke="#1d1d1f" strokeWidth="4" />
        <path d="M112 24V126M176 24V126" stroke="#b9bdc2" strokeWidth="2" strokeDasharray="5 5" />
        {[[34, 24], [34, 80], [190, 24], [190, 80]].map(([x, y]) => <rect key={`${x}${y}`} x={x} y={y} width="50" height="46" rx="10" fill="#1d1d1f" />)}
        <path d="M27 24V126M247 24V126" stroke="#f0b900" strokeWidth="8" strokeLinecap="round" />
        <rect x="272" y="52" width="46" height="46" rx="12" fill="#f0b900" />
        <path d="M346 46V104" stroke="#1d1d1f" strokeWidth="6" strokeLinecap="round" />
        <path d="M94 75H126M118 67l9 8-9 8M196 75" fill="none" stroke="#1d1d1f" strokeWidth="3" /><path d="M182 75H156M164 67l-9 8 9 8" fill="none" stroke="#1d1d1f" strokeWidth="3" />
      </svg>
      <ul><li><b>Rear bench</b>2 seats, facing forward</li><li><b>Middle bench</b>2 seats, facing back</li><li><b>Driver</b>separate seat</li></ul>
    </figure>
  ),
  ready: (
    <table className="versus">
      <thead><tr><td /><th scope="col">GS-8000</th><th scope="col">GS Fine</th><th scope="col">GS-Raafel</th></tr></thead>
      <tbody>{[['Range', '100–150 km', '150–200 km', '100–150 km'], ['Motor', '1398 W', '1250 / 1500 W', '1398 W'], ['Battery', '48 V', '60 V', 'Li-ion'], ['Charging', '6–8 hours', '6–8 hours', '4–5 hours']].map(([n, ...v]) => <tr key={n}><th scope="row">{n}</th>{v.map((x, i) => <td key={i}>{x}</td>)}</tr>)}</tbody>
    </table>
  ),
};

/** Petrol auto next to an e-rickshaw, home page only */
export const Against = () => (
  <div className="against">
    <table>
      <caption>Petrol auto and <span className="keep">e-rickshaw</span>, side by side</caption>
      <thead><tr><td /><th scope="col">Petrol auto</th><th scope="col">Ambikaa <span className="keep">e-rickshaw</span></th></tr></thead>
      <tbody>{[['Runs on', 'Petrol from a pump', 'Electricity from a socket'], ['Exhaust smoke', 'Yes, from the tailpipe', 'None, there is no tailpipe'], ['Refilling', 'A stop during the day', 'Charge overnight'], ['Clutch and gears', 'Yes', 'No'], ['Engine oil and spark plug', 'Need regular changes', 'Not fitted']].map(([n, a, b]) => <tr key={n}><th scope="row">{n}</th><td>{a}</td><td>{b}</td></tr>)}</tbody>
    </table>
  </div>
);

export const BuySteps = () => (
  <ol className="buy">
    {[['Send your details', 'Model, city and phone number. It takes a minute.'], ['Get a call with the price', 'We share the on-road price for your state and battery choice.'], ['See the vehicle', 'Ask us where you can see the model near you, and check it yourself before you book.']].map(([t, d]) => <li key={t}><b>{t}</b><span>{d}</span></li>)}
  </ol>
);