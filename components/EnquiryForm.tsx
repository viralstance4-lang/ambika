'use client';
import { useState, type FormEvent } from 'react';
import { products, site, waLink } from '@/lib/site';

const states = ['Andaman and Nicobar Islands', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chandigarh', 'Chhattisgarh', 'Dadra and Nagar Haveli and Daman and Diu', 'Delhi', 'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jammu and Kashmir', 'Jharkhand', 'Karnataka', 'Kerala', 'Ladakh', 'Lakshadweep', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Puducherry', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal'];

export default function EnquiryForm({ type = 'Buy a vehicle', model = '' }: { type?: string; model?: string }) {
  const [state, setState] = useState<'idle' | 'busy' | 'done' | 'error'>('idle');

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    setState('busy');
    try {
      const res = await fetch('/api/enquiry.php', { method: 'POST', body: new FormData(form) });
      const json = await res.json();
      if (!res.ok || !json.ok) throw new Error();
      form.reset();
      setState('done');
    } catch {
      setState('error');
    }
  }

  if (state === 'done')
    return <div className="form" role="status"><h3>Enquiry sent</h3><p>Thank you. Our team will call you on the number you gave.</p></div>;

  return (
    <form className="form" onSubmit={submit}>
      <label htmlFor="f-name">Name<input id="f-name" name="name" required maxLength={80} autoComplete="name" /></label>
      <label htmlFor="f-phone">Mobile number<input id="f-phone" name="phone" type="tel" required inputMode="tel" pattern="[0-9+ \-]{10,16}" title="10-digit mobile number" autoComplete="tel" /></label>
      <label htmlFor="f-type">I want to
        <select id="f-type" name="type" defaultValue={type}>
          <option>Buy a vehicle</option><option>Become a dealer</option><option>Get service or parts</option>
        </select>
      </label>
      <label htmlFor="f-model">Model
        <select id="f-model" name="model" defaultValue={model}>
          <option value="">Not sure yet</option>
          {products.map((p) => <option key={p.slug}>{p.name}</option>)}
        </select>
      </label>
      <label htmlFor="f-city">City<input id="f-city" name="city" required maxLength={80} autoComplete="address-level2" /></label>
      <label htmlFor="f-state">State
        <select id="f-state" name="state" required defaultValue=""><option value="" disabled>Select state</option>{states.map((s) => <option key={s}>{s}</option>)}</select>
      </label>
      <label className="trap" aria-hidden="true">Website<input name="website" tabIndex={-1} autoComplete="off" /></label>
      <button className="btn" disabled={state === 'busy'}>{state === 'busy' ? 'Sending…' : 'Send enquiry'}</button>
      {state === 'error' && (
        <p className="err" role="alert">The enquiry could not be sent. Please <a href={`tel:${site.phone}`}>call us</a> or <a href={waLink('Hi, I want to know more about Ambikaa EV.')}>message us on WhatsApp</a>.</p>
      )}
    </form>
  );
}
