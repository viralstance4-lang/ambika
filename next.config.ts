import type { NextConfig } from 'next';

const config: NextConfig = {
  output: 'export', // plain files for Hostinger's public_html
  trailingSlash: true,
  images: { unoptimized: true },
};
export default config;