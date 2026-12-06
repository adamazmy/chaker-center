# Chaker Center

Website for Chaker Center, a BioFibre hair implant clinic in Heliopolis and Mohandeseen, Cairo. English and Arabic (RTL).

![Home page](docs/screenshots/home.png)

## Screenshots

**Services:** every treatment is a card; tapping one opens its details in a sheet, so there is no long page to scroll.

| Treatment menu | Treatment details |
| --- | --- |
| ![Services page](docs/screenshots/services.png) | ![BioFibre details sheet](docs/screenshots/treatment.png) |

**BioFibre results** on the home page, and **both clinics** on the contact page:

| Results | Clinics and maps |
| --- | --- |
| ![Before and after results](docs/screenshots/results.png) | ![Contact page with both branches](docs/screenshots/contact.png) |

**Arabic**, laid out right to left:

![Arabic home page](docs/screenshots/arabic.png)

**On a phone:** WhatsApp and Call stay pinned at the bottom, and treatments open as a bottom sheet.

<p>
  <img src="docs/screenshots/mobile-home.png" alt="Home page on a phone" width="260">
  <img src="docs/screenshots/mobile-services.png" alt="Services page on a phone" width="260">
  <img src="docs/screenshots/mobile-treatment.png" alt="Treatment sheet on a phone" width="260">
</p>

## About the code

Plain static site: no build step is needed to host it.

- `index.html`, `services.html`, `clinic.html`, `faq.html`, `contact.html`: English pages
- `ar/`: Arabic pages
- `css/`, `js/`, `img/`: shared assets
- `_build/build.py`: generates all ten pages (`python _build/build.py`); edit text there, not in the HTML
- `brand/`: logo files for the clinic (not used by the site)
- `v1/`, `v2/`: earlier design versions, kept for reference

To preview locally: `python -m http.server 5173`, then open http://localhost:5173.

Before going live, set `SITE_URL` at the top of `_build/build.py` to the site's address (for example `https://chakercenter.com`) and run the build again. That turns on the link-preview image for WhatsApp and social media, the canonical links, and writes `sitemap.xml` and `robots.txt`. Deploy only the site itself: leave out `v1/`, `v2/`, `docs/`, `brand/` and `_build/`.
