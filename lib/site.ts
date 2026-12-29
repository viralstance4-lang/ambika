/**
 * All business details live here. Source: the client's printed catalogue
 * ("Ambika Catalog.pdf"), unless a line is marked CONFIRM.
 *
 * preview: true  -> shows the "preview" strip and tells Google NOT to index.
 * preview: false -> live site, indexable.
 */
export const site = {
  preview: true,
  url: 'https://www.ambikaaev.com',
  name: 'Ambikaa EV',
  brand: 'Ambikaa',
  tagline: 'An Indian Revolution',
  legalName: 'Ambikaa E Mobility LLP',
  phone: '+919999455083',
  phoneText: '+91 9999 455 083',
  phone2: '+917217731313',
  phone2Text: '+91 7217 731 313',
  whatsapp: '919999455083', // CONFIRM: the catalogue lists this mobile number, not WhatsApp
  email: 'info@ambikaaev.com',
  street: 'Khewat No. 21, Khatauni No. 21, Kill No. 1053/1/1, Village Lowa Kalan',
  city: 'Tehsil Bahadurgarh, Jhajjar 124507',
  locality: 'Bahadurgarh',
  postcode: '124507',
  region: 'Haryana',
};

export const waLink = (text: string) =>
  `https://wa.me/${site.whatsapp}?text=${encodeURIComponent(text)}`;

export type Product = {
  slug: string;
  name: string;
  kind: 'e-rickshaw' | 'e-bike';
  use: string;
  summary: string;
  image: string; // card picture
  photo: string; // opening picture of the product page: public/img/photo-<photo>.webp
  builds?: { name: string; photo: string; text: string }[];
  colours?: boolean;
  spin?: boolean; // has a 3D turning view and close-ups
  specs: [string, string][];
};

// Rows that are the same for every model in the catalogue.
// Chassis warranty is 1 year (confirmed 28 December 2026). The "Life Time" badge on the catalogue cover is wrong: do not use it.
const common: [string, string][] = [['Brakes', 'Brake drum'], ['Speedometer', 'Digital'], ['Tyres', 'CEAT / Ralco'], ['Shockers', '31" heavy duty'], ['Seats', 'Machine-made foam'], ['Chassis warranty', '1 year']];

export const products: Product[] = [
  {
    slug: 'gs-8000', name: 'GS-8000', kind: 'e-rickshaw', use: 'Passenger', colours: true, spin: true,
    summary: 'A 48 volt passenger e-rickshaw for shared routes: four passengers, one driver and 100 to 150 km on a charge.',
    image: '/img/gs-8000-ms.webp', photo: 'gs-8000-ms',
    builds: [{ name: 'MS model', photo: 'gs-8000-ms', text: 'Painted steel frame, windshield surround and guards.' }, { name: 'SS model', photo: 'gs-8000-ss', text: 'Rustproof stainless steel frame, visor and guards.' }],
    specs: [['Range per charge', '100–150 km'], ['Motor', '1398 W'], ['Controller', '48 V, 50 A'], ['Voltage', '48 V (4 batteries)'], ['Seating', '4 + driver'], ['Charging time', '6–8 hours'], ['Battery type', 'Lead acid or Li-ion'], ['Battery warranty', '1 to 3 years, as per battery'], ...common],
  },
  {
    slug: 'gs-fine', name: 'GS Fine', kind: 'e-rickshaw', use: 'Passenger', colours: true,
    summary: 'The long-range passenger model. A 60 volt set of five batteries gives 150 to 200 km on a charge.',
    image: '/img/gs-fine-ms.webp', photo: 'gs-fine-ms',
    builds: [{ name: 'MS model', photo: 'gs-fine-ms', text: 'Painted steel frame and guard rails in the body colour.' }, { name: 'SS model', photo: 'gs-fine-ss', text: 'Rustproof stainless steel pillars, rails and front guard.' }],
    specs: [['Range per charge', '150–200 km'], ['Motor', '1250 / 1500 W'], ['Voltage', '60 V (5 batteries)'], ['Seating', '4 + driver'], ['Charging time', '6–8 hours'], ['Battery type', 'Lead acid or Li-ion'], ['Battery warranty', '1 to 3 years, as per battery'], ...common],
  },
  {
    slug: 'gs-raafel', name: 'GS-Raafel', kind: 'e-rickshaw', use: 'Passenger', colours: true, spin: true,
    summary: 'The lithium passenger model. It charges in 4 to 5 hours, and the Li-ion battery has a 3 year warranty.',
    image: '/img/gs-raafel-ss.webp', photo: 'gs-raafel-ss',
    builds: [{ name: 'MS model', photo: 'gs-raafel-ms', text: 'Painted steel frame with a black visor and guards.' }, { name: 'SS model', photo: 'gs-raafel-ss', text: 'Rustproof stainless steel frame, visor and guards.' }],
    specs: [['Range per charge', '100–150 km'], ['Motor', '1398 W'], ['Controller', '48 V, 50 A'], ['Charging time', '4–5 hours'], ['Seating', '4 + driver'], ['Battery type', 'Li-ion'], ['Battery warranty', '3 years'], ...common],
  },
  {
    slug: 'gs-garbage', name: 'GS-Garbage', kind: 'e-rickshaw', use: 'Waste collection', spin: true,
    summary: 'A battery garbage van with a closed collection body, for wards, housing societies and campuses.',
    image: '/img/gs-garbage.webp', photo: 'gs-garbage',
    specs: [['Range per charge', '100–150 km'], ['Motor', '1398 W'], ['Cart size', '3/4 and 4/6, or customised'], ['Controller', '48 V, 50 A'], ['Seating', 'Driver, plus goods'], ['Charging time', '6–8 hours'], ['Battery type', 'Lead acid or Li-ion'], ['Battery warranty', '1 to 3 years, as per battery'], ...common],
  },
  {
    slug: 'gs-loader', name: 'GS-Loader', kind: 'e-rickshaw', use: 'Goods', spin: true,
    summary: 'An open goods carrier for shops, markets and deliveries. The cart can be built to the size you need.',
    image: '/img/gs-loader.webp', photo: 'gs-loader',
    specs: [['Range per charge', '100–150 km'], ['Motor', '1398 W'], ['Cart size', '3/4 and 4/6, or customised'], ['Controller', '48 V, 50 A'], ['Seating', 'Driver, plus goods'], ['Charging time', '6–8 hours'], ['Battery type', 'Lead acid or Li-ion'], ['Battery warranty', '1 to 3 years, as per battery'], ...common],
  },
];

/** The eight colours in the catalogue: [name, swatch, picture key] */
export const colours: [string, string, string][] = [['Red', '#e41e26', 'red'], ['Green', '#009846', 'green'], ['Purple', '#3b2f86', 'purple'], ['Sky blue', '#00a0e3', 'sky'], ['Yellow', '#ffed00', 'yellow'], ['Orange', '#ef7f1a', 'orange'], ['Grey', '#898989', 'silver'], ['Black', '#2b2a29', 'jet']];

/** Feature list printed for every model */
export const features: [string, string][] = [
  ['Five-coat PU paint', 'Long-lasting finish with a sparkle'], ['Lined roof', 'Hitlon and cloth inside the roof'], ['Wider seats', 'Machine-made foam for a comfortable ride'], ['Double neck support', 'Extra strength at the steering neck'],
  ['Rear shockers', 'Springs at the back as well as the front'], ['Centre locking', 'Locks the vehicle and jams the brake'], ['LED indicators', 'New transparent design'], ['10 mm wiring', 'Heavier wire for steady performance'],
  ['Easy-drive handle', 'Handle cut for lighter steering'], ['High pickup and speed', 'Pulls away well with a full load'], ['Distinctive design', 'Its own body styling, front to back'],
];

/** "Why Ambikaa" page of the catalogue. Lines with `own` are the company's own comparison figures. CONFIRM proof for them. */
export const reasons: { title: string; text: string; own?: boolean }[] = [
  { title: 'Best mileage', text: '125 km on a single charge, against an industry average of 75 to 100 km.', own: true },
  { title: 'Extra earning', text: 'Mileage, uptime and low maintenance add up to ₹1,08,000 more a year than others.', own: true },
  { title: 'Specially engineered', text: 'Heavy-duty leaf springs of 5 kg each, with hydraulic shockers built for fewer jerks and heavy loads.' },
  { title: 'Zero downtime', text: 'A double-bonded chassis in 100% cold-rolled steel, with near-zero maintenance.' },
  { title: 'Exact status', text: 'The meter shows the charge left, the speed and more.' },
  { title: 'Balanced steering', text: 'The neck-to-chassis angle and turning radius help the vehicle balance itself and avoid accidents.' },
  { title: 'Steady power', text: 'A 20 amp converter with a fuse protects the horn, LEDs, remote lock and other accessories.' },
  { title: 'Comfortable seating', text: 'More seating space, with custom-designed cushions.' },
];

export const partners: [string, string][] = [['CEAT Specialty', 'ceat'], ['Eastman', 'eastman'], ['UTL', 'utl'], ['Changyun', 'changyun'], ['Swiss', 'swiss'], ['Trontek', 'trontek']];
export const promises = ['After-sales and technical support', 'Customer satisfaction guaranteed', '100% eco-friendly', 'Maintenance free', 'Pollution free'];
export const marks: [string, string][] = [['ICAT', 'Innovation, Service, Excellence'], ['NATRAX', 'National Automotive Test Tracks'], ['Make in India', 'Manufactured in Haryana']];

export const faqs: [string, string][] = [
  ['How much does an Ambikaa e-rickshaw cost?', 'The price depends on the model, the battery and your state. Send an enquiry and we will share the current on-road price.'],
  ['How far does an Ambikaa e-rickshaw go on one charge?', 'The GS-8000 and GS-Raafel are rated at 100 to 150 km and the GS Fine at 150 to 200 km. The figure depends on the battery fitted, the load and the road.'],
  ['What is the difference between the MS and SS models?', 'The specification is the same. The SS model has a rustproof stainless steel frame, and the MS model has a painted steel frame.'],
  ['How long does charging take?', '6 to 8 hours for the GS-8000, GS Fine, GS-Garbage and GS-Loader. The GS-Raafel has a Li-ion battery and takes 4 to 5 hours.'],
  ['Which battery can I choose?', 'Lead acid or Li-ion on every model except the GS-Raafel, which is Li-ion only. The GS-8000 runs on 48 volts and the GS Fine on 60 volts.'],
  ['What warranty do I get?', 'The chassis has a 1 year warranty. The battery has 1 to 3 years depending on the type, and 3 years on the GS-Raafel.'],
  ['Which colours are available?', 'Red, green, purple, sky blue, yellow, orange, grey and black on the passenger models.'],
  ['Can the loader cart be made to my size?', 'Yes. The usual cart sizes are 3/4 and 4/6, and we can customise it for your load.'],
  ['Can I become an Ambikaa dealer?', 'Yes. Fill in the dealership form with your city and state and our team will call you.'],
];