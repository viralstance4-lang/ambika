import type { MetadataRoute } from 'next';
import { products, site } from '@/lib/site';

export const dynamic = 'force-static';
export default function sitemap(): MetadataRoute.Sitemap {
  return ['/', '/e-rickshaw/', '/dealership/', '/about/', '/contact/', ...products.map((p) => `/products/${p.slug}/`)].map((p) => ({ url: site.url + p }));
}