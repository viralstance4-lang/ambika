import Part3D from '@/components/Part3D';
import Eco from '@/components/Eco';
import { Crumbs, ProductGrid, meta } from '@/components/ui';
import { products } from '@/lib/site';

export const metadata = meta('E-rickshaw models: passenger, loader and garbage', 'Compare Ambikaa e-rickshaws: GS-8000, GS Fine and GS-Raafel in MS and SS builds, GS-Garbage and GS-Loader. Range, motor, battery, charging time and colours.', '/e-rickshaw/');

export default function Page() {
  const items = products.filter((p) => p.kind === 'e-rickshaw');
  const rows = [...new Set(items.flatMap((p) => p.specs.map(([k]) => k)))];
  return (
    <>
      <section className="band yellow page"><Crumbs items={[['E-rickshaws', '/e-rickshaw/']]} /><h1>E-rickshaws</h1><p>Three passenger models in MS and SS builds, a garbage van and a goods loader.</p><Part3D name="gs-8000" /></section>
      <section className="band"><ProductGrid detailed items={items} /></section>
      <section className="band mist"><Part3D name="axle" className="corner" /><h2>All specifications</h2>
        <div className="wideTable" tabIndex={0} role="region" aria-label="Specification table, scrolls sideways"><table>
          <thead><tr><td />{items.map((p) => <th key={p.slug} scope="col"><a href={`/products/${p.slug}/`}>{p.name}</a></th>)}</tr></thead>
          <tbody>{rows.map((k) => <tr key={k}><th scope="row">{k}</th>{items.map((p) => <td key={p.slug}>{p.specs.find(([n]) => n === k)?.[1] ?? '–'}</td>)}</tr>)}</tbody>
        </table></div>
      </section>
      <Eco />
    </>
  );
}