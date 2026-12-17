# Conlee Fencing — concept site

A sample website by Big Blue Web for a fictional Dallas–Fort Worth fencing contractor with residential and commercial divisions. Live at **https://fencing.bigblueweb.com**.

Conlee Fencing is not a real business. Figures, projects and reviews are sample content, and photography is from Pexels.

## What's in it

- 38 pages at clean folder URLs: home, residential and commercial divisions, 6 material pages, gates, gallery, fence designer, estimate request, financing, warranty, process, reviews, service areas, about, contact, resource center (6 guides, 40 FAQs) and a custom 404.
- Homepage hero with a panning photo reel that can be paused (reduced-motion users start paused).
- Three brand palettes (Iron & Cedar, Galvanized, Bronze), switchable from the concept bar and remembered in `localStorage`.
- Lead tools: a five-step estimate request (no prices), a to-scale fence designer that hands its design to the estimate request, a commercial bid request with file upload, and a payment calculator.
- Gallery filters, lightbox and before/after sliders; a schematic DFW service-area map with a ZIP check.

## Layout

```
src/            static files copied into the build as-is
  assets/       css, js, fonts, brand (logo, favicons, share image), img (WebP)
  forms/        submit.php: the form endpoint
  .htaccess     headers, caching, 404 page
  robots.txt
tools/          the Python generator
  build.py      builds every page into dist/ and checks internal links
  kit.py        shared helpers, header, footer, navigation
  pages_*.py    page content by section
  elev.py       fence elevation drawings
  brand.py, images.py, icons.js   one-off asset scripts (logo, photos, icons)
```

## Build

Python 3 with the standard library only:

```bash
python3 tools/build.py
```

The site is written to `dist/`. Preview it with any local web server; PHP's built-in one also runs the form endpoint:

```bash
cd dist && php -S 127.0.0.1:8765
```

The asset scripts in `tools/` (`brand.py`, `images.py`, `icons.js`) are only needed to regenerate the logo, photos and icons. They use fontTools, uharfbuzz, Pillow, NumPy and Playwright.

## Deploy

The live site is a static website on Hostinger. Zip the contents of `dist/` with `index.html` at the archive root and deploy it as a static site archive, or use the Hostinger CLI:

```bash
hostinger up dist --domain fencing.bigblueweb.com --format json
```

## Kept out of search

Every page carries `<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">`, and `.htaccess` sends the same `X-Robots-Tag` header on every response. `robots.txt` allows crawling on purpose, so crawlers can see the noindex. There is no sitemap.

## Forms are in demo mode

`src/forms/submit.php` validates every form (honeypot, time trap, required fields, phone, email, file type and size) and then discards the submission, because `RECIPIENT` is empty. The pages tell visitors nothing was sent. To connect a real inbox, set the recipient from a config file on the server; never commit an address or credentials.

## Credits

Fonts: Archivo, Fraunces and IBM Plex Mono, all under the SIL Open Font License. Photos: Pexels.
