import EnquiryForm from '@/components/EnquiryForm';
import Part3D from '@/components/Part3D';
import { Crumbs, meta } from '@/components/ui';
import { site, waLink } from '@/lib/site';

export const metadata = meta('Contact and price enquiry', 'Call, WhatsApp or email Ambikaa E Mobility LLP, Bahadurgarh, Haryana, for e-rickshaw prices, dealership and service enquiries.', '/contact/');

export default function Page() {
  const address = `${site.street}, ${site.city}, ${site.region}`;
  return (
    <>
      <section className="band yellow page"><Crumbs items={[['Contact', '/contact/']]} /><h1>Contact Ambikaa</h1><p>Ask for a price, a dealership or help with your vehicle.</p><Part3D name="phone" /></section>
      <section className="band ink"><div className="two">
        <address>
          <p>Call<br /><a href={`tel:${site.phone}`}>{site.phoneText}</a><br /><a href={`tel:${site.phone2}`}>{site.phone2Text}</a></p>
          <p>WhatsApp<br /><a href={waLink('Hi, I want to know more about Ambikaa EV.')}>Start a chat</a></p>
          <p>Email<br /><a href={`mailto:${site.email}`}>{site.email}</a></p>
          <p>Factory, {site.legalName}<br /><a href={`https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`Lowa Kalan, Bahadurgarh, ${site.region} ${site.postcode}`)}`}>{address}</a></p>
        </address>
        <EnquiryForm />
      </div></section>
    </>
  );
}