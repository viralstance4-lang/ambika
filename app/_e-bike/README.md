# E-bikes, hidden for now

Hidden at the client's request on 28 December 2026. To bring them back:

1. Rename this folder to `e-bike`.
2. Move `hidden/public/*` back into `public/`.
3. Add the entries below to `products` in `lib/site.ts` (each also needs `photo`), add E-bikes to `links` in `components/ui.tsx` and `/e-bike/` to `app/sitemap.ts`.
4. Check the texts on the home, about and dealership pages.

```ts
  {
    slug: 'move', name: 'Move', kind: 'e-bike', use: 'Two-wheeler',
    summary: 'An Ambika electric two-wheeler for short daily trips around the city.',
    image: '/img/move.webp', specs: [['Type', 'Electric two-wheeler'], ['Range and speed', ask], ['Battery', ask]],
  },
  {
    slug: 'easy', name: 'Easy', kind: 'e-bike', use: 'Two-wheeler',
    summary: 'An Ambika electric two-wheeler with a step-through frame.',
    image: '/img/easy.webp', specs: [['Type', 'Electric two-wheeler'], ['Range and speed', ask], ['Battery', ask]],
  },
  {
    slug: 'moon', name: 'Moon', kind: 'e-bike', use: 'Two-wheeler',
    summary: 'An Ambika electric two-wheeler. Contact us for colours and battery options.',
    image: '/img/moon.webp', specs: [['Type', 'Electric two-wheeler'], ['Range and speed', ask], ['Battery', ask]],
  },
```
