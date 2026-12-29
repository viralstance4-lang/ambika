import EnquiryForm from '@/components/EnquiryForm';
import Lineup from '@/components/Lineup';
import Part3D from '@/components/Part3D';
import { Crumbs, meta } from '@/components/ui';

export const metadata = meta('E-rickshaw dealership application', 'Apply to become an Ambikaa EV dealer for passenger, loader and garbage e-rickshaws in your city. Send your details and our team will call you.', '/dealership/');

const steps = [['Send the form', 'Give us your name, mobile number, city and state.'], ['Talk to our team', 'We call to discuss your area, your space and the models you want to sell.'], ['Agree the terms', 'You get the dealer terms in writing before you commit to anything.']];

export default function Page() {
  return (
    <>
      <section className="band yellow page"><Crumbs items={[['Dealership', '/dealership/']]} /><h1>Become an Ambikaa dealer</h1><p>Join a growing pan-India network and sell our e-rickshaws in your city.</p><Lineup /></section>
      <section className="band"><div className="two"><div><h2>How it works</h2><Part3D name="phone" /></div><ol className="steps">{steps.map(([t, d]) => <li key={t}><h3>{t}</h3><p>{d}</p></li>)}</ol></div></section>
      <section className="band ink"><div className="two"><h2>Apply now</h2><EnquiryForm type="Become a dealer" /></div></section>
    </>
  );
}