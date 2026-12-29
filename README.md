# Ambikaa EV website

- Open locally: double-click `start-website.bat` (http://localhost:3000).
- Business details, products and FAQs: `lib/site.ts`. Items marked CONFIRM need the client's approval.
- Build: `npm run build`. The finished site is in `out/`.
- Hostinger: upload everything inside `out/` (including the hidden `.htaccess`) to `public_html`.

## Before launch
1. Confirm every CONFIRM item in `lib/site.ts`.
2. Set `preview: false` in `lib/site.ts`. Until then Google is told not to index the site.
3. Set TO and FROM in `public/api/enquiry.php`. FROM must be a real mailbox on the domain. Build, upload and send a test enquiry.
4. Submit `/sitemap.xml` in Google Search Console.

## Scroll animation
The rickshaw is modelled in Blender from the public GS-8000 photos and rendered to frames. The page shows the frame that matches the scroll position. Where the vehicle holds still for reading, its wheels keep turning from small extra pictures (`w-*.webp`, positions in `lib/wheels.json`).

- Model: `scripts/blender/rickshaw.py` (e-rickshaws) and `scooter.py` (e-bikes). Shared materials: `kit.py`. Light, camera and poses: `studio.py`.
- Player: `components/RickshawScroll.tsx`. Its STEPS value must match `studio.py`.
- Re-render (about an hour on this PC): `scripts/blender/render-all.ps1 -Out <folder> -Hdri <studio .hdr>`, then `node scripts/images.mjs <folder>`.
- Studio light: "studio_small_09" from polyhaven.com (CC0). It is not part of the website.

## Photo backgrounds on the home page
The places behind the vehicle are cut from 360 degree photos on polyhaven.com (CC0, free for commercial use) with the same camera angle as the vehicle: `node scripts/places.mjs <folder with the photos>`. Photo names and directions are listed in that file. They are stock locations, not Ambika's own premises.

The dealership section is a night scene. Its road is rendered with `scripts/blender/night.py` (`--tex` folder: asphalt_02 and concrete_pavement, 2k, from polyhaven.com) and saved as `road.png` and `road-p.png` in the photo folder before running `places.mjs drive`.

## Product pages
All product facts come from the client's printed catalogue and live in `lib/site.ts`.

- Real photos: cut out of the catalogue, kept in `scripts/catalog`. `node scripts/catalog.mjs` makes the web pictures with their ground shadow.
- 3D illustrations (turning view, close-ups, colour picker) for every model except GS Fine: `scripts/blender/render-products.ps1 -Out <folder> -Hdri <studio .hdr>`, then `node scripts/product-images.mjs <folder>`. Colours: render `rickshaw.py --paint <colour> --word <name> --prefix <slug>-<colour>- --shots hero --w 960`, then `node scripts/product-images.mjs --colours <folder>`.
- The place behind each model is set in `scripts/places.mjs`. Page text: `app/products/[slug]/page.tsx`.

## Turning 3D parts
The parts and short actions in the light sections and page headers are `components/Part3D.tsx`; its list says which scenes exist. Models: `scripts/blender/props.py`, printed labels: `scripts/blender/labels.mjs`. Render (about half an hour): `scripts/blender/render-parts.ps1 -Out <folder> -Hdri <studio .hdr>`, then `node scripts/product-images.mjs --parts <folder>`. Which scene each product page shows: `scenes` in `app/products/[slug]/page.tsx`. Vehicles reuse the product page turn, and the About header reuses the home page scroll pictures.

## Hidden for now
The e-bike page, its products and pictures (plus the old Deluxe E Ranger pictures) are in `app/_e-bike` and `hidden/`. `app/_e-bike/README.md` says how to bring them back.