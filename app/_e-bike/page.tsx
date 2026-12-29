import { Crumbs, ProductGrid, meta } from '@/components/ui';
import { products } from '@/lib/site';

export const metadata = meta('Electric bikes: Move, Easy and Moon', 'Ambika electric two-wheelers for short city trips: Move, Easy and Moon. Ask for the current price, range and battery options.', '/e-bike/');

export default function Page() {
  return (
    <>
      <section className="band yellow page"><Crumbs items={[['E-bikes', '/e-bike/']]} /><h1>E-bikes</h1><p>Electric two-wheelers for short daily trips.</p></section>
      <section className="band"><ProductGrid items={products.filter((p) => p.kind === 'e-bike')} /></section>
    </>
  );
}