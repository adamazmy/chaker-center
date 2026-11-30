# Chaker Center

Website for Chaker Center, a BioFibre hair implant clinic in Heliopolis and Mohandeseen, Cairo. English and Arabic (RTL).

Plain static site: no build step is needed to host it.

- `index.html`, `services.html`, `clinic.html`, `faq.html`, `contact.html`: English pages
- `ar/`: Arabic pages
- `css/`, `js/`, `img/`: shared assets
- `_build/build.py`: generates all ten pages (`python _build/build.py`); edit text there, not in the HTML
- `brand/`: logo files for the clinic (not used by the site)
- `v1/`, `v2/`: earlier design versions, kept for reference

To preview locally: `python -m http.server 5173`, then open http://localhost:5173.
