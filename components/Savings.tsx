'use client';
import { useState } from 'react';

const rupees = new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 });
const KWH_PER_KM = 0.07; // our assumption for a loaded e-rickshaw, including charging losses
const DAYS = 26;

const fields = [
  { id: 'km', label: 'Distance per day', unit: 'km', min: 20, max: 140, step: 5, start: 80 },
  { id: 'petrol', label: 'Petrol price', unit: '₹ per litre', min: 80, max: 130, step: 1, start: 100 },
  { id: 'mileage', label: 'Petrol auto mileage', unit: 'km per litre', min: 15, max: 45, step: 1, start: 28 },
  { id: 'power', label: 'Electricity price', unit: '₹ per unit', min: 3, max: 15, step: 0.5, start: 8 },
] as const;

export default function Savings() {
  const [val, set] = useState<Record<string, number>>(Object.fromEntries(fields.map((f) => [f.id, f.start])));
  const petrol = (val.km / val.mileage) * val.petrol * DAYS;
  const ev = val.km * KWH_PER_KM * val.power * DAYS;
  const max = Math.max(petrol, ev);

  return (
    <div className="calc">
      <div className="sliders">
        {fields.map((f) => (
          <label key={f.id} htmlFor={`c-${f.id}`}>
            <span>{f.label}<b>{val[f.id]} <small>{f.unit}</small></b></span>
            <input id={`c-${f.id}`} type="range" min={f.min} max={f.max} step={f.step} value={val[f.id]}
              onChange={(e) => set({ ...val, [f.id]: +e.target.value })} />
          </label>
        ))}
      </div>
      <div className="result">
        <p>Estimated fuel saving</p>
        <output htmlFor={fields.map((f) => `c-${f.id}`).join(' ')}>{rupees.format(Math.max(0, petrol - ev))}<small> a month</small></output>
        <p>and about <b>{Math.round((val.km / val.mileage) * DAYS)} litres</b> of petrol not burnt</p>
        <dl className="split">
          <div><dt>Saved in a year</dt><dd>{rupees.format(Math.max(0, petrol - ev) * 12)}</dd></div>
          <div><dt>Petrol cost per km</dt><dd>₹{(val.petrol / val.mileage).toFixed(2)}</dd></div>
          <div><dt>Electricity cost per km</dt><dd>₹{(KWH_PER_KM * val.power).toFixed(2)}</dd></div>
        </dl>
        <div className="bars">
          <span>Petrol auto <b>{rupees.format(petrol)}</b></span><i style={{ width: `${(petrol / max) * 100}%` }} className="dark" />
          <span>E-rickshaw <b>{rupees.format(ev)}</b></span><i style={{ width: `${(ev / max) * 100}%` }} />
        </div>
        <p className="note">Estimate for {DAYS} working days a month at {KWH_PER_KM} units per km. It covers fuel and electricity only, not battery replacement or servicing.</p>
      </div>
    </div>
  );
}
