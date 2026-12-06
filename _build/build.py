# Builds the Chaker Center static pages (EN + AR) into C:/Dev/WebDesign
import os, re, json, html, base64, hashlib, urllib.parse
OUT = r"C:/Dev/WebDesign"

ICONS = {
  'wa': '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>',
  'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
  'pin': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
  'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
  'go': '<line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/>',
  'check': '<polyline points="20 6 9 17 4 12"/>',
  'info': '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/>',
  'globe': '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
  'ig': '<rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>',
  'mail': '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
  'menu': '<line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/>',
  'x': '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>',
  'plus': '<line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/>',
  'prev': '<polyline points="15 18 9 12 15 6"/>',
  'next': '<polyline points="9 18 15 12 9 6"/>',
}
# The strand mark: three fine strands that draw a C
MARK_PATHS = '<path d="M51.15 15.93 C50.84 15.64 49.91 14.75 49.26 14.21 C48.60 13.67 47.91 13.17 47.21 12.70 C46.51 12.24 45.78 11.81 45.05 11.42 C44.31 11.03 43.55 10.69 42.78 10.38 C42.01 10.07 41.23 9.80 40.44 9.57 C39.65 9.35 38.85 9.16 38.05 9.01 C37.25 8.87 36.44 8.77 35.64 8.70 C34.83 8.64 34.02 8.62 33.22 8.64 C32.42 8.66 31.62 8.72 30.84 8.82 C30.05 8.92 29.26 9.06 28.50 9.24 C27.73 9.42 26.97 9.63 26.23 9.89 C25.49 10.14 24.76 10.43 24.06 10.75 C23.35 11.08 22.66 11.44 22.00 11.83 C21.33 12.22 20.69 12.64 20.07 13.10 C19.46 13.55 18.86 14.03 18.30 14.54 C17.74 15.05 17.20 15.59 16.69 16.15 C16.19 16.71 15.71 17.29 15.27 17.90 C14.82 18.50 14.41 19.13 14.03 19.77 C13.65 20.41 13.31 21.07 13.00 21.74 C12.69 22.41 12.42 23.10 12.18 23.79 C11.94 24.48 11.74 25.19 11.57 25.90 C11.41 26.61 11.28 27.33 11.19 28.05 C11.09 28.77 11.04 29.49 11.02 30.21 C11.00 30.93 11.01 31.65 11.07 32.37 C11.12 33.08 11.21 33.79 11.33 34.49 C11.45 35.19 11.61 35.89 11.80 36.57 C12.00 37.25 12.22 37.92 12.48 38.58 C12.74 39.23 13.03 39.88 13.35 40.50 C13.67 41.12 14.02 41.73 14.40 42.31 C14.78 42.90 15.19 43.46 15.63 44.00 C16.06 44.55 16.52 45.07 17.01 45.56 C17.49 46.05 18.00 46.52 18.53 46.96 C19.06 47.40 19.61 47.81 20.18 48.20 C20.75 48.58 21.33 48.93 21.94 49.26 C22.54 49.58 23.16 49.87 23.78 50.14 C24.41 50.40 25.05 50.63 25.70 50.82 C26.35 51.02 27.01 51.18 27.67 51.31 C28.34 51.44 29.01 51.54 29.68 51.60 C30.35 51.66 31.03 51.69 31.70 51.69 C32.37 51.68 33.05 51.65 33.71 51.58 C34.38 51.50 35.05 51.40 35.70 51.26 C36.36 51.12 37.01 50.95 37.64 50.75 C38.28 50.55 38.91 50.32 39.52 50.05 C40.14 49.79 40.74 49.49 41.32 49.17 C41.90 48.85 42.47 48.49 43.02 48.11 C43.57 47.73 44.10 47.32 44.61 46.89 C45.11 46.46 45.60 46.00 46.06 45.52 C46.52 45.04 47.15 44.26 47.37 44.01"/><path d="M44.57 18.98 C44.33 18.81 43.63 18.26 43.14 17.94 C42.64 17.61 42.14 17.32 41.62 17.04 C41.10 16.77 40.57 16.53 40.04 16.31 C39.50 16.09 38.95 15.90 38.41 15.74 C37.86 15.58 37.30 15.44 36.74 15.33 C36.18 15.22 35.62 15.14 35.06 15.09 C34.50 15.04 33.93 15.01 33.37 15.01 C32.82 15.01 32.26 15.04 31.70 15.10 C31.15 15.15 30.60 15.24 30.07 15.34 C29.53 15.45 28.99 15.59 28.47 15.74 C27.95 15.90 27.43 16.09 26.93 16.29 C26.43 16.50 25.94 16.73 25.47 16.98 C25.00 17.23 24.53 17.51 24.09 17.80 C23.65 18.10 23.22 18.41 22.81 18.75 C22.40 19.08 22.00 19.43 21.63 19.80 C21.25 20.17 20.90 20.56 20.57 20.96 C20.23 21.36 19.92 21.78 19.63 22.20 C19.34 22.63 19.07 23.07 18.82 23.52 C18.57 23.97 18.35 24.44 18.15 24.90 C17.95 25.37 17.77 25.85 17.62 26.33 C17.46 26.82 17.33 27.31 17.23 27.80 C17.12 28.29 17.04 28.79 16.98 29.28 C16.93 29.78 16.89 30.28 16.88 30.78 C16.87 31.27 16.89 31.77 16.93 32.26 C16.97 32.76 17.03 33.25 17.11 33.73 C17.20 34.21 17.31 34.69 17.44 35.16 C17.57 35.63 17.72 36.10 17.89 36.55 C18.07 37.00 18.26 37.45 18.48 37.88 C18.69 38.31 18.93 38.73 19.18 39.14 C19.44 39.55 19.71 39.94 20.00 40.32 C20.29 40.70 20.60 41.07 20.93 41.41 C21.25 41.76 21.59 42.10 21.95 42.41 C22.30 42.72 22.67 43.02 23.05 43.30 C23.43 43.58 23.83 43.84 24.23 44.08 C24.64 44.31 25.05 44.53 25.48 44.73 C25.90 44.93 26.33 45.11 26.77 45.27 C27.21 45.42 27.66 45.56 28.11 45.68 C28.56 45.79 29.02 45.88 29.48 45.95 C29.94 46.02 30.40 46.07 30.86 46.10 C31.32 46.12 31.79 46.13 32.25 46.11 C32.71 46.09 33.17 46.05 33.63 45.99 C34.08 45.93 34.54 45.85 34.98 45.74 C35.43 45.64 35.88 45.51 36.31 45.36 C36.75 45.22 37.17 45.05 37.59 44.86 C38.01 44.68 38.42 44.47 38.82 44.24 C39.22 44.02 39.61 43.77 39.98 43.51 C40.36 43.25 40.72 42.96 41.07 42.67 C41.42 42.37 41.90 41.88 42.07 41.73"/><path d="M38.64 22.86 C38.49 22.78 38.03 22.52 37.71 22.38 C37.40 22.24 37.08 22.11 36.76 21.99 C36.43 21.88 36.10 21.78 35.78 21.70 C35.45 21.61 35.11 21.54 34.78 21.49 C34.45 21.44 34.12 21.40 33.79 21.38 C33.45 21.36 33.12 21.35 32.79 21.36 C32.46 21.37 32.13 21.39 31.81 21.43 C31.48 21.46 31.16 21.52 30.84 21.58 C30.53 21.65 30.21 21.73 29.91 21.82 C29.60 21.92 29.30 22.03 29.00 22.15 C28.71 22.27 28.42 22.40 28.14 22.54 C27.86 22.69 27.59 22.85 27.32 23.02 C27.06 23.19 26.80 23.37 26.56 23.56 C26.32 23.75 26.08 23.95 25.85 24.16 C25.63 24.37 25.41 24.59 25.21 24.81 C25.01 25.04 24.82 25.28 24.64 25.52 C24.45 25.77 24.29 26.02 24.13 26.27 C23.97 26.53 23.83 26.79 23.70 27.06 C23.57 27.33 23.45 27.60 23.34 27.88 C23.23 28.15 23.14 28.43 23.06 28.72 C22.98 29.00 22.91 29.29 22.86 29.57 C22.80 29.86 22.76 30.15 22.74 30.44 C22.71 30.72 22.69 31.01 22.69 31.30 C22.69 31.59 22.70 31.88 22.73 32.16 C22.75 32.45 22.79 32.73 22.84 33.01 C22.89 33.29 22.95 33.57 23.02 33.84 C23.10 34.11 23.18 34.38 23.28 34.65 C23.38 34.91 23.49 35.17 23.61 35.42 C23.73 35.67 23.86 35.92 24.00 36.16 C24.14 36.40 24.29 36.63 24.45 36.85 C24.61 37.08 24.79 37.30 24.97 37.50 C25.15 37.71 25.34 37.91 25.53 38.10 C25.73 38.29 25.93 38.47 26.15 38.64 C26.36 38.82 26.58 38.98 26.80 39.13 C27.03 39.28 27.26 39.42 27.50 39.55 C27.74 39.68 27.98 39.80 28.23 39.91 C28.48 40.01 28.73 40.11 28.98 40.20 C29.24 40.28 29.50 40.35 29.76 40.42 C30.02 40.48 30.28 40.53 30.55 40.57 C30.81 40.60 31.08 40.63 31.35 40.64 C31.61 40.66 31.88 40.66 32.14 40.65 C32.41 40.64 32.68 40.62 32.94 40.59 C33.20 40.55 33.47 40.51 33.73 40.45 C33.99 40.39 34.24 40.33 34.50 40.25 C34.75 40.17 35.00 40.08 35.24 39.98 C35.49 39.87 35.73 39.76 35.96 39.64 C36.20 39.51 36.43 39.38 36.65 39.24 C36.87 39.09 37.19 38.85 37.29 38.78"/>'
MARK = f'<svg class="mark" viewBox="0 0 64 64" aria-hidden="true">{MARK_PATHS}</svg>'

# Clinic facts, as the clinic sent them
WA_NUMBER = '01005183943'  # the booking WhatsApp; js/site.js holds the same number for the buttons
WA_DISPLAY = '+20 100 518 3943'
INSTAGRAM = 'https://www.instagram.com/dr_ghadamokhtar/'
EMAIL = 'ghadamokh@gmail.com'
def tel(n): return '+20' + n[1:]
def fmt(n): return f'{n[:2]} {n[2:6]} {n[6:]}' if n.startswith('02') else f'{n[:4]} {n[4:7]} {n[7:]}'
BRANCHES = [
  dict(id='heliopolis', name_en='Heliopolis', name_ar='مصر الجديدة',
       addr_en='18 Abaza Street, first floor, flat 3, Heliopolis, Cairo', addr_ar='١٨ شارع أباظة، الدور الأول، شقة ٣، مصر الجديدة، القاهرة',
       map='18 Abaza Street, Heliopolis, Cairo, Egypt',
       phones=['0222407943', '01005183943', '01145445516', '01110524688']),
  dict(id='mohandeseen', name_en='Mohandeseen', name_ar='المهندسين',
       addr_en='162 26th of July Street, Sphinx Square, Mohandeseen, Giza', addr_ar='١٦٢ شارع ٢٦ يوليو، ميدان سفنكس، المهندسين، الجيزة',
       map='Sphinx Square, Mohandessin, Giza, Egypt',
       phones=['0233038106', '01225330135', '01065886108']),
]
# The live address, without a trailing slash, e.g. 'https://chakercenter.com'.
# Empty until the domain is chosen. Once set, every page gets its canonical link,
# full-address language links and the link-preview image, and the build writes
# sitemap.xml and robots.txt.
SITE_URL = 'https://chakercenter.com'
PAGES = []

def page_url(lang, slug):
    path = ('ar/' if lang == 'ar' else '') + ('' if slug == 'index.html' else slug[:-len('.html')])
    return f'{SITE_URL}/{path}'

def share_meta(t, lang, slug, title, desc):
    """Link-preview tags (WhatsApp, Facebook, X) and, with SITE_URL, canonical links."""
    other = t['other']
    tags = [
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(t["brand"])}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:locale" content="{t["og_locale"]}">',
        f'<meta property="og:locale:alternate" content="{T[other]["og_locale"]}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    if SITE_URL:
        tags += [
            f'<link rel="canonical" href="{page_url(lang, slug)}">',
            f'<link rel="alternate" hreflang="{lang}" href="{page_url(lang, slug)}">',
            f'<link rel="alternate" hreflang="{other}" href="{page_url(other, slug)}">',
            f'<link rel="alternate" hreflang="x-default" href="{page_url("en", slug)}">',
            f'<meta property="og:url" content="{page_url(lang, slug)}">',
            f'<meta property="og:image" content="{SITE_URL}/img/share-{lang}.jpg">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{esc(t["share_alt"])}">',
        ]
    else:
        alt_href = ('../' if lang == 'ar' else 'ar/') + slug
        tags.append(f'<link rel="alternate" hreflang="{other}" href="{alt_href}">')
    return '\n  '.join(tags)

def structured_data(lang):
    """schema.org JSON-LD for the home pages: the clinic, its two branches, treatments and doctors.
    The @ids are shared by both languages, so search engines read them as one clinic."""
    if not SITE_URL:
        return ''
    ar = lang == 'ar'
    org_id = f'{SITE_URL}/#clinic'
    hours = [{'@type': 'OpeningHoursSpecification',
              'dayOfWeek': ['Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday'],
              'opens': '10:00', 'closes': '21:00'}]
    cities = {'heliopolis': ('القاهرة' if ar else 'Cairo'), 'mohandeseen': ('الجيزة' if ar else 'Giza')}
    branches = [{
        '@type': 'MedicalClinic',
        '@id': f'{SITE_URL}/#{b["id"]}',
        'name': f'{T[lang]["brand"]}، {b["name_ar"]}' if ar else f'Chaker Center, {b["name_en"]}',
        'parentOrganization': {'@id': org_id},
        'url': page_url(lang, 'contact.html'),
        'telephone': tel(b['phones'][0]),
        'address': {'@type': 'PostalAddress', 'streetAddress': b['addr_ar' if ar else 'addr_en'],
                    'addressLocality': cities[b['id']], 'addressCountry': 'EG'},
        'hasMap': 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(b['map']),
        'openingHoursSpecification': hours,
        'medicalSpecialty': 'Dermatology',
    } for b in BRANCHES]
    clinic = {
        '@type': 'MedicalClinic',
        '@id': org_id,
        'name': T[lang]['brand'],
        'alternateName': ['مركز شاكر', 'Chaker Clinic', 'Shaker Center'] if not ar else ['Chaker Center', 'Chaker Clinic', 'Shaker Center'],
        'url': page_url(lang, 'index.html'),
        'logo': f'{SITE_URL}/img/mark.svg',
        'image': f'{SITE_URL}/img/share-{lang}.jpg',
        'description': HOME[lang]['desc'],
        'telephone': tel(WA_NUMBER),
        'email': EMAIL,
        'sameAs': [INSTAGRAM],
        'medicalSpecialty': 'Dermatology',
        'openingHoursSpecification': hours,
        'department': branches,
        'availableService': [{'@type': 'MedicalTherapy', 'name': tr['name_ar' if ar else 'name_en'],
                              'url': page_url(lang, 'services.html') + '#' + tr['id']} for tr in TR],
        'employee': [{'@type': 'Person', 'name': name, 'jobTitle': roles[0]} for name, roles in ABOUT[lang]['doctors']],
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'reservations',
                         'telephone': tel(WA_NUMBER), 'availableLanguage': ['Arabic', 'English']},
    }
    site = {
        '@type': 'WebSite',
        '@id': f'{SITE_URL}/#website',
        'name': T[lang]['brand'],
        'alternateName': clinic['alternateName'],
        'url': page_url(lang, 'index.html'),
        'inLanguage': lang,
        'publisher': {'@id': org_id},
    }
    data = json.dumps({'@context': 'https://schema.org', '@graph': [site, clinic]}, ensure_ascii=False, indent=1)
    data = data.replace('</', '<' + chr(92) + '/')  # never close the script element early
    return f'<script type="application/ld+json">\n{data}\n  </script>'

RESULTS = [('case1', 800), ('case2', 1500), ('case3', 500)]

def ic(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

PHOTO_IMG = '<picture><source type="image/webp" srcset="{pre}img/photos/scalp-exam-800.webp 800w, {pre}img/photos/scalp-exam-1280.webp 1280w, {pre}img/photos/scalp-exam-1920.webp 1920w" sizes="(min-width: 60rem) 40vw, 100vw"><img src="{pre}img/photos/scalp-exam-1280.jpg" srcset="{pre}img/photos/scalp-exam-800.jpg 800w, {pre}img/photos/scalp-exam-1280.jpg 1280w" sizes="(min-width: 60rem) 40vw, 100vw" width="5152" height="7728" alt="{alt}" loading="lazy" style="object-position: 50% 30%"></picture>'
SLOT_SCRIPT = """  <script>window.hallmarkSlots = (m) => { for (const [k, v] of Object.entries(m)) { const s = document.querySelector(`[data-slot="${k}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img, :scope > picture').forEach((o) => o.remove()); s.prepend(im); } };
document.querySelectorAll('[data-slot] img').forEach((i) => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove(), { once: true }); });</script>
"""

T = {}
T['en'] = dict(
  dir='ltr', other='ar', og_locale='en_GB', share_alt='Chaker Center: BioFibre hair, set strand by strand', mono='C', brand='Chaker Center', home_label='Chaker Center, home', skip='Skip to content',
  fonts='<link rel="preconnect" href="https://api.fontshare.com">\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://api.fontshare.com/v2/css?f[]=gambetta@400&display=swap" rel="stylesheet">\n  <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600&display=swap" rel="stylesheet">',
  nav=[('index.html', 'Home'), ('services.html', 'Services'), ('clinic.html', 'About us'), ('faq.html', 'FAQ'), ('contact.html', 'Contact')],
  lang_label='العربية', lang_attr='ar', menu='Menu',
  book='Book on WhatsApp', call='Call the clinic', call_short='Call', wa_short='WhatsApp',
  wa_book='Hello Chaker Center, I would like to book a consultation.',
  wa_q='Hello Chaker Center, I have a question.',
  f_about='BioFibre hair implants and skin treatments in Heliopolis and Mohandeseen, booked with one message.',
  brand_html='<span class="brand__name">Chaker<span class="brand__sub">Center</span></span>',
  f_pages='Pages', f_contact='Get in touch', f_legal='Chaker Center, Egypt. Results differ from person to person; your doctor explains what to expect at consultation.',
  credit='Photograph: <a href="https://www.pexels.com/photo/40594081/">Hülya Ermiş Belek</a>, Pexels',
  hours_l='Opening hours', hours='Saturday to Wednesday, 10 am to 9 pm', closed='Closed Thursday and Friday', wa_l='WhatsApp', ig='Instagram', email_l='Email',
  branch_l='{} branch', all_numbers='Maps and every phone number', maps='Open in Google Maps', map_title='Map of the {} branch',
  learn='Learn more', photo_alt="A specialist examining a patient's scalp under a magnifying lamp", photo_slot_alt="A Chaker Center doctor examining a patient's scalp in the consultation room",
)
T['ar'] = dict(
  dir='rtl', other='en', og_locale='ar_EG', share_alt='مركز شاكر: شعر بيوفايبر، يُزرع شعرةً شعرة', mono='ش', brand='مركز شاكر', home_label='مركز شاكر، الصفحة الرئيسية', skip='انتقل إلى المحتوى',
  fonts='<link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Naskh+Arabic:wght@500&display=swap" rel="stylesheet">',
  nav=[('index.html', 'الرئيسية'), ('services.html', 'خدماتنا'), ('clinic.html', 'من نحن'), ('faq.html', 'الأسئلة الشائعة'), ('contact.html', 'تواصل معنا')],
  lang_label='English', lang_attr='en', menu='القائمة',
  book='احجز عبر واتساب', call='اتصل بالعيادة', call_short='اتصال', wa_short='واتساب',
  wa_book='مرحبًا مركز شاكر، أودّ حجز استشارة.',
  wa_q='مرحبًا مركز شاكر، لديّ سؤال.',
  f_about='زراعة ألياف بيوفايبر وعلاجات البشرة في مصر الجديدة والمهندسين، والحجز برسالة واحدة.',
  brand_html='<span class="brand__name">مركز شاكر</span>',
  f_pages='الصفحات', f_contact='تواصل معنا', f_legal='مركز شاكر، مصر. تختلف النتائج من شخص لآخر، ويشرح لك طبيبك ما يمكن توقعه خلال الاستشارة.',
  credit='الصورة: <a href="https://www.pexels.com/photo/40594081/" lang="en">Hülya Ermiş Belek</a>، بيكسلز',
  hours_l='مواعيد العمل', hours='من السبت إلى الأربعاء، من ١٠ صباحًا حتى ٩ مساءً', closed='الخميس والجمعة إجازة', wa_l='واتساب', ig='إنستجرام', email_l='البريد الإلكتروني',
  branch_l='فرع {}', all_numbers='الخرائط وكل أرقام الهاتف', maps='افتح في خرائط جوجل', map_title='خريطة فرع {}',
  learn='اعرف المزيد', photo_alt='أخصائي يفحص فروة رأس مريض تحت عدسة مكبّرة مضيئة', photo_slot_alt='طبيب في مركز شاكر يفحص فروة رأس مريض في غرفة الاستشارة',
)

# Treatments
TR = [
  dict(id='biofibre', kind_en='Hair', kind_ar='شعر',
       name_en='BioFibre implant', name_ar='زراعة بيوفايبر',
       tile_en='Fibres implanted one by one, visible the same day.', tile_ar='ألياف تُزرع واحدةً تلو الأخرى، وتظهر في اليوم نفسه.',
       body_en=['BioFibre fibres are biocompatible hair fibres implanted into the scalp one at a time, under local anaesthesia. The new hair is there the day you leave.',
                'It suits people with thinning hair who have little donor hair of their own, so a classic transplant is not an option.'],
       body_ar=['ألياف بيوفايبر ألياف شعر متوافقة حيويًا تُزرع في فروة الرأس واحدةً تلو الأخرى تحت تخدير موضعي، فيكون الشعر الجديد موجودًا يوم مغادرتك.',
                'وهي مناسبة لمن يعانون من خفة الشعر ولا يملكون شعرًا مانحًا كافيًا، فلا تكون زراعة الشعر التقليدية خيارًا متاحًا لهم.'],
       steps_en=[('Consultation', 'we examine your scalp and history.'), ('Tolerance test', 'a few fibres are placed first to check how your scalp responds.'), ('Implant day', 'fibres are placed by hand in the colour and length agreed. Some shed over time; a short session replaces them.')],
       steps_ar=[('الاستشارة', 'نفحص فروة رأسك ونراجع تاريخك.'), ('اختبار التحمّل', 'تُزرع بضع ألياف أولًا لمعرفة استجابة فروة رأسك.'), ('يوم الزراعة', 'تُزرع الألياف يدويًا باللون والطول المتفق عليهما، ويتساقط بعضها مع الوقت فتعوّضه جلسة قصيرة.')],
       for_en='Thinning hair, little donor hair', for_ar='خفة الشعر وقلة الشعر المانح', area_en='Scalp', area_ar='فروة الرأس',
       ask_en='Ask about BioFibre', ask_ar='اسأل عن بيوفايبر', wa_en='Hello Chaker Center, I would like to ask about BioFibre.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن بيوفايبر.'),
  dict(id='stem', kind_en='Hair', kind_ar='شعر',
       name_en='Stem cell treatment', name_ar='علاج الخلايا الجذعية',
       tile_en='For thinning hair and early hair loss.', tile_ar='لضعف الشعر وبداية التساقط.',
       body_en=['A regenerative treatment for the scalp that targets weakened hair follicles.', 'Your doctor checks the cause of your hair loss first and tells you whether it is likely to help.'],
       body_ar=['علاج تجديدي لفروة الرأس يستهدف بصيلات الشعر الضعيفة.', 'يتحقق طبيبك أولًا من سبب تساقط شعرك ويخبرك إن كان هذا العلاج مناسبًا لك.'],
       for_en='Thinning hair, early hair loss', for_ar='ضعف الشعر وبداية التساقط', area_en='Scalp', area_ar='فروة الرأس',
       ask_en='Ask about stem cell', ask_ar='اسأل عن الخلايا الجذعية', wa_en='Hello Chaker Center, I would like to ask about stem cell treatment for hair loss.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن علاج الخلايا الجذعية لتساقط الشعر.'),
  dict(id='mesobotox', kind_en='Skin', kind_ar='بشرة',
       name_en='MesoBotox', name_ar='ميزوبوتوكس',
       tile_en='Micro-doses that soften fine lines.', tile_ar='جرعات دقيقة لتنعيم الخطوط الرفيعة.',
       body_en=['Very small, diluted doses placed just under the surface of the skin.', 'It softens fine lines and refines the look of the skin.'],
       body_ar=['جرعات صغيرة جدًا ومخففة تُحقن تحت سطح الجلد مباشرةً.', 'تنعّم الخطوط الرفيعة وتحسّن مظهر البشرة.'],
       for_en='Fine lines', for_ar='الخطوط الرفيعة', area_en='Face and neck', area_ar='الوجه والرقبة',
       ask_en='Ask about MesoBotox', ask_ar='اسأل عن الميزوبوتوكس', wa_en='Hello Chaker Center, I would like to ask about MesoBotox.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن الميزوبوتوكس.'),
  dict(id='carboxy', kind_en='Skin', kind_ar='بشرة',
       name_en='Carboxytherapy', name_ar='العلاج بالكربوكسي',
       tile_en='Medical CO₂ to support circulation.', tile_ar='ثاني أكسيد كربون طبي لدعم الدورة الدموية.',
       body_en=['Medical-grade carbon dioxide given under the skin through fine injections, to support circulation in the treated area.', 'It is used on the face, the body and the scalp.'],
       body_ar=['ثاني أكسيد كربون طبي يُعطى تحت الجلد بحقن دقيقة، لدعم الدورة الدموية في المنطقة المعالجة.', 'ويُستخدم على الوجه والجسم وفروة الرأس.'],
       for_en='Skin quality, circulation', for_ar='جودة البشرة والدورة الدموية', area_en='Face, body or scalp', area_ar='الوجه أو الجسم أو فروة الرأس',
       ask_en='Ask about carboxy', ask_ar='اسأل عن الكربوكسي', wa_en='Hello Chaker Center, I would like to ask about carboxytherapy.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن العلاج بالكربوكسي.'),
  dict(id='botox', kind_en='Skin', kind_ar='بشرة',
       name_en='Botox and fillers', name_ar='البوتوكس والفيلر',
       tile_en='Lines relaxed, lost volume restored.', tile_ar='تخفيف التجاعيد واستعادة الامتلاء.',
       body_en=['Botox relaxes the muscles behind expression lines; fillers restore volume where it has thinned.', 'Your doctor plans both around your features.'],
       body_ar=['يُرخي البوتوكس العضلات المسببة لخطوط التعبير، ويعيد الفيلر الامتلاء حيث فقدته البشرة.', 'ويخطط طبيبك لكليهما وفق ملامحك.'],
       for_en='Expression lines, lost volume', for_ar='خطوط التعبير وفقدان الامتلاء', area_en='Face', area_ar='الوجه',
       ask_en='Ask about Botox', ask_ar='اسأل عن البوتوكس', wa_en='Hello Chaker Center, I would like to ask about Botox and fillers.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن البوتوكس والفيلر.'),
  dict(id='undereye', kind_en='Skin', kind_ar='بشرة',
       name_en='Under eye filler', name_ar='فيلر تحت العين',
       tile_en='Eases hollows beneath the eyes.', tile_ar='يخفف تجاويف ما تحت العين.',
       body_en=['A soft filler placed beneath the eyes to ease hollows and the tired look they give.'],
       body_ar=['فيلر ناعم يوضع أسفل العينين لتخفيف التجاويف والمظهر المُتعب الذي تسببه.'],
       for_en='Under-eye hollows', for_ar='تجاويف ما تحت العين', area_en='Beneath the eyes', area_ar='أسفل العينين',
       ask_en='Ask about under eye filler', ask_ar='اسأل عن فيلر العين', wa_en='Hello Chaker Center, I would like to ask about under eye filler.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن فيلر تحت العين.'),
  dict(id='peel', kind_en='Skin', kind_ar='بشرة',
       name_en='Chemical peeling', name_ar='التقشير الكيميائي',
       tile_en='Evens tone and smooths texture.', tile_ar='يوحّد اللون وينعّم الملمس.',
       body_en=['A controlled peel that lifts dull outer layers of skin.', 'Its strength is chosen for your skin type.'],
       body_ar=['تقشير مضبوط يزيل الطبقات الخارجية الباهتة من البشرة.', 'وتُختار قوته حسب نوع بشرتك.'],
       for_en='Uneven tone, rough texture', for_ar='عدم توحد اللون وخشونة الملمس', area_en='Face', area_ar='الوجه',
       ask_en='Ask about peeling', ask_ar='اسأل عن التقشير', wa_en='Hello Chaker Center, I would like to ask about chemical peeling.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن التقشير الكيميائي.'),
  dict(id='circles', kind_en='Skin', kind_ar='بشرة',
       name_en='Dark circles treatment', name_ar='علاج الهالات السوداء',
       tile_en='Matched to the cause of your shadows.', tile_ar='خطة تناسب سبب الهالات لديك.',
       body_en=['Dark circles have different causes, from hollows to pigment.', 'Your doctor finds the cause first, then plans the treatment to match.'],
       body_ar=['للهالات السوداء أسباب مختلفة، من التجاويف إلى التصبغات.', 'يحدد طبيبك السبب أولًا، ثم يضع خطة العلاج المناسبة.'],
       for_en='Dark circles', for_ar='الهالات السوداء', area_en='Under the eyes', area_ar='تحت العينين',
       ask_en='Ask about dark circles', ask_ar='اسأل عن الهالات', wa_en='Hello Chaker Center, I would like to ask about dark circles treatment.', wa_ar='مرحبًا مركز شاكر، أودّ الاستفسار عن علاج الهالات السوداء.'),
]

FAQ = {
 'en': [
  ('BioFibre', 'biofibre', [
    ('Is BioFibre the same as a hair transplant?', 'No. A transplant moves your own follicles. BioFibre implants biocompatible fibres, so it can work when there is little donor hair to move.'),
    ('Will I see the result straight away?', 'Yes. The fibres are in place when you leave the clinic. The scalp then needs time to settle, and your doctor tells you what to expect.'),
    ('Why is there a test first?', 'A small number of fibres is placed to see how your scalp responds before the full session is planned.'),
    ('Does it hurt?', 'The scalp is numbed with local anaesthesia before any fibre is placed.'),
    ('Do the fibres need upkeep?', 'Yes. Some fibres shed over time and a short session replaces them. Gentle care and regular check-ups help them last.'),
  ]),
  ('Treatments and booking', 'treatments', [
    ('Which treatment is right for me?', 'That is what the consultation is for. Your doctor examines your hair or skin and explains the options before anything is booked.'),
    ('Can treatments be combined?', 'Some can. Your doctor says which, and in what order, as part of your plan.'),
    ('Is there any recovery time?', 'It depends on the treatment. You hear what to expect, and how to care for the area afterwards, before you agree to it.'),

    ('How do I book?', 'Send us a WhatsApp message with the treatment you are interested in, the branch and a day that suits you, or call the clinic. We reply quickly.'),
    ('What does it cost?', 'The consultation is 500 Egyptian pounds. Treatment prices depend on your plan, so your doctor gives them at the consultation, before you commit to anything.'),
    ('Can I have an online or video consultation?', 'No. Every consultation is in person at the clinic, so your doctor can examine your scalp or skin.'),
    ('Where are your clinics?', 'In Heliopolis, at 18 Abaza Street, and in Mohandeseen, at 162 26th of July Street, Sphinx Square. Both are open Saturday to Wednesday, 10 am to 9 pm.'),
  ]),
 ],
 'ar': [
  ('بيوفايبر', 'biofibre', [
    ('هل بيوفايبر هو نفسه زراعة الشعر؟', 'لا. زراعة الشعر تنقل بصيلاتك الطبيعية، أما بيوفايبر فيزرع أليافًا متوافقة حيويًا، لذا قد يناسبك حتى لو كان الشعر في المنطقة المانحة قليلًا.'),
    ('هل أرى النتيجة فورًا؟', 'نعم. تكون الألياف في مكانها عند مغادرتك العيادة، ثم تحتاج فروة الرأس إلى بعض الوقت لتهدأ، ويشرح لك طبيبك ما يمكن توقعه.'),
    ('لماذا يُجرى اختبار أولًا؟', 'يُزرع عدد صغير من الألياف لمعرفة استجابة فروة رأسك قبل التخطيط للجلسة الكاملة.'),
    ('هل الإجراء مؤلم؟', 'تُخدَّر فروة الرأس موضعيًا قبل زراعة أي ليفة.'),
    ('هل تحتاج الألياف إلى متابعة؟', 'نعم. تتساقط بعض الألياف مع الوقت وتعوّضها جلسة قصيرة، وتساعد العناية اللطيفة والمراجعات المنتظمة على بقائها.'),
  ]),
  ('العلاجات والحجز', 'treatments', [
    ('ما العلاج المناسب لي؟', 'هذا هو الهدف من الاستشارة: يفحص طبيبك شعرك أو بشرتك ويشرح لك الخيارات قبل حجز أي شيء.'),
    ('هل يمكن الجمع بين أكثر من علاج؟', 'بعضها نعم. يحدد طبيبك أيها وبأي ترتيب ضمن خطتك.'),
    ('هل هناك فترة تعافٍ؟', 'يعتمد ذلك على العلاج. ستعرف ما يمكن توقعه وكيف تعتني بالمنطقة بعده قبل أن توافق عليه.'),

    ('كيف أحجز؟', 'أرسل لنا رسالة على واتساب بالعلاج الذي يهمك والفرع واليوم المناسب لك، أو اتصل بالعيادة. نرد بسرعة.'),
    ('كم التكلفة؟', 'الاستشارة بـ ٥٠٠ جنيه مصري. تعتمد أسعار العلاج على خطتك، لذلك يوضحها طبيبك في الاستشارة قبل أن تلتزم بأي شيء.'),
    ('هل يمكن الاستشارة أونلاين أو بمكالمة فيديو؟', 'لا. كل الاستشارات تتم في العيادة، حتى يتمكن طبيبك من فحص فروة رأسك أو بشرتك.'),
    ('أين تقع العيادات؟', 'في مصر الجديدة: ١٨ شارع أباظة، وفي المهندسين: ١٦٢ شارع ٢٦ يوليو، ميدان سفنكس. والفرعان مفتوحان من السبت إلى الأربعاء، من ١٠ صباحًا حتى ٩ مساءً.'),
  ]),
 ],
}

def esc(s): return html.escape(s, quote=True)

def wa_btn(t, cls='btn btn--primary', msg=None, label=None):
    return f'<a class="{cls}" href="contact.html#book" data-wa="{esc(msg or t["wa_book"])}">{ic("wa")}{label or t["book"]}</a>'
def call_btn(t, cls='btn btn--line', label=None):
    return f'<a class="{cls}" href="contact.html#find" data-tel>{ic("phone")}{label or t["call"]}</a>'

CUR = ' aria-current="page"'

def header(t, lang, page):
    other = '../' if lang == 'ar' else 'ar/'
    links = '\n'.join(f'          <li><a href="{h}"{CUR if h == page else ""}>{l}</a></li>' for h, l in t['nav'])
    mlinks = '\n'.join(f'            <li><a href="{h}"{CUR if h == page else ""}>{l}</a></li>' for h, l in t['nav'])
    return f'''  <header class="header">
    <div class="container header__bar">
      <a class="brand" href="index.html" aria-label="{t['home_label']}">{MARK}{t['brand_html']}</a>
      <nav aria-label="{'Main' if lang == 'en' else 'القائمة الرئيسية'}">
        <ul class="nav">
{links}
        </ul>
      </nav>
      <div class="header__end">
        <a class="lang" href="{other}{page}" lang="{t['lang_attr']}" hreflang="{t['lang_attr']}">{ic('globe')}{t['lang_label']}</a>
        {wa_btn(t, 'btn btn--primary btn--small')}
        <details class="menu">
          <summary>{ic('menu')}{t['menu']}</summary>
          <ul class="menu__panel">
{mlinks}
            <li class="menu__lang"><a href="{other}{page}" lang="{t['lang_attr']}" hreflang="{t['lang_attr']}">{t['lang_label']}</a></li>
          </ul>
        </details>
      </div>
    </div>
  </header>'''

def footer(t, lang, page, credit):
    other = '../' if lang == 'ar' else 'ar/'
    links = '\n'.join(f'            <li><a href="{h}">{l}</a></li>' for h, l in t['nav'])
    cr = f'\n        <p data-credits>{t["credit"]}</p>' if credit else ''
    return f'''  <footer class="footer pine">
    <div class="container footer__grid">
      <div class="footer__about">
        <a class="brand" href="index.html" aria-label="{t['home_label']}">{MARK}{t['brand_html']}</a>
        <p>{t['f_about']}</p>
      </div>
      <div>
        <h2>{t['f_pages']}</h2>
        <ul>
{links}
            <li><a href="{other}{page}" lang="{t['lang_attr']}" hreflang="{t['lang_attr']}">{t['lang_label']}</a></li>
        </ul>
      </div>
      <div>
        <h2>{t['f_contact']}</h2>
        <ul>
          <li><a href="contact.html#book" data-wa="{esc(t['wa_book'])}">{ic('wa')}{t['book']}</a></li>
          <li><a href="contact.html#find" data-tel>{ic('phone')}{t['call']}</a></li>
          <li><a href="{INSTAGRAM}" rel="noopener" target="_blank">{ic('ig')}{t['ig']}</a></li>
          <li><a href="mailto:{EMAIL}">{ic('mail')}<span dir="ltr">{EMAIL}</span></a></li>
        </ul>
      </div>
      <div class="footer__legal">
        <p>{t['f_legal']}</p>{cr}
      </div>
    </div>
  </footer>
  <div class="dock">
    {wa_btn(t, 'btn btn--primary', label=t['wa_short'])}
    {call_btn(t, 'btn btn--line', label=t['call_short'])}
  </div>'''

def page(lang, slug, title, desc, body, credit=False, slots=False):
    t = T[lang]
    pre = '../' if lang == 'ar' else ''
    PAGES.append((lang, slug))
    doc = f'''<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">
  {share_meta(t, lang, slug, title, desc)}{(chr(10) + '  ' + structured_data(lang)) if slug == 'index.html' and SITE_URL else ''}
  {t['fonts']}
  <link rel="icon" type="image/svg+xml" href="{pre}img/mark.svg">
  <link rel="stylesheet" href="{pre}css/site.css">
  <script>document.documentElement.classList.add('js');</script>
</head>
<body>
  <a class="skip" href="#main">{t['skip']}</a>
{header(t, lang, slug)}

  <main id="main">
{body}
  </main>

{footer(t, lang, slug, credit)}
{SLOT_SCRIPT if slots else ''}  <script src="{pre}js/site.js" defer></script>
</body>
</html>
'''
    path = os.path.join(OUT, 'ar' if lang == 'ar' else '', slug)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', path)

def facts_dl(t, lang):
    rows = ''.join(f'''
            <div>{ic('pin')}<dt>{br['name_' + lang]}</dt><dd>{br['addr_' + lang]}</dd></div>''' for br in BRANCHES)
    return f'''<dl class="facts">{rows}
            <div>{ic('clock')}<dt>{t['hours_l']}</dt><dd>{t['hours']}<br>{t['closed']}</dd></div>
            <div>{ic('wa')}<dt>{t['wa_l']}</dt><dd><a class="link" href="contact.html#book" data-wa="{esc(t['wa_book'])}" dir="ltr">{WA_DISPLAY}</a></dd></div>
          </dl>
          <a class="link" href="contact.html#find">{t['all_numbers']}</a>'''

def visit_section(t, lang, title, lead, card_title, card_text, sid='visit'):
    return f'''    <section class="section porcelain-2" id="find" aria-labelledby="{sid}">
      <div class="container visit">
        <div class="visit__text">
          <h2 id="{sid}">{title}</h2>
          <p class="lead">{lead}</p>
          {facts_dl(t, lang)}
        </div>
        <div class="visit__card pine">
          <h3>{card_title}</h3>
          <p>{card_text}</p>
          <div class="actions">
            {wa_btn(t)}
            {call_btn(t)}
          </div>
        </div>
      </div>
    </section>'''

def qa_list(items, open_first=False):
    out = []
    for i, (q, a) in enumerate(items):
        out.append(f'            <details><summary><span>{q}</span></summary><p>{a}</p></details>')
    return '\n'.join(out)

# ---------------- HOME ----------------
HOME = {
 'en': dict(
   title='Chaker Center, BioFibre hair implants and skin treatments in Egypt',
   desc='Chaker Center in Egypt: BioFibre hair implants and seven hair and skin treatments, booked with one WhatsApp message.',
   h1='BioFibre hair, set strand by strand.', lead='Hair and skin treatments in Egypt, booked with one WhatsApp message.',
   c_title='What would you like to treat?', c_note='Tap one and WhatsApp opens with your question already written.',
   chips=[('Hair loss', 'hair loss'), ('Thinning hair', 'thinning hair'), ('Fine lines', 'fine lines'), ('Under-eye hollows', 'under-eye hollows'), ('Dark circles', 'dark circles'), ('Skin tone', 'skin tone and texture')],
   chip_msg='Hello Chaker Center, I would like to ask about treatment for {}.',
   f_h2='BioFibre: new hair, the same day', f_p='Biocompatible fibres are implanted into the scalp one by one, so the new hair is there when you leave.',
   points=[('Local anaesthesia', 'The scalp is numbed before treatment.'), ('A small test first', 'A few fibres are placed to check your scalp.'), ('Matched to you', 'Colour and length agreed at consultation.')],
   f_btn='Read about BioFibre',
   t_h2='Eight treatments, one clinic', t_lead='Tap any treatment to read more about it.', lead_kind='Hair, our lead treatment',
   s_h2='Booking takes one message', s_lead='No forms and no accounts. Just WhatsApp or a phone call, and we reply quickly.',
   steps=[('Message us', 'Send your name and what you would like to treat on WhatsApp.'), ('Meet your doctor', 'An in-person consultation, 500 Egyptian pounds, to examine you and explain your options.'), ('Begin treatment', 'Your treatment starts once you agree on a plan together.')],
   q_h2='Questions people ask', q_link='See all questions',
   v_h2='Visit Chaker Center', v_lead='Two clinics in Cairo. We reply quickly on WhatsApp and confirm your time.', v_card='Ready to book?', v_text='Choose WhatsApp or a phone call, whichever is easier for you.',
   creds=['The only accredited BioFibre agent', 'More than 20 years of experience', 'Heliopolis and Mohandeseen'],
   r_h2='BioFibre results', r_lead='Before and after, from Chaker Center patients. Results differ from person to person.',
   before='Before', after='After', fibres='BioFibre fibres',
   alt_b='Patient {}: thinning hair on top of the head, before treatment', alt_a='Patient {}: the same head after {} BioFibre fibres',
 ),
 'ar': dict(
   title='مركز شاكر، زراعة ألياف بيوفايبر وعلاجات البشرة في مصر',
   desc='مركز شاكر في مصر: زراعة ألياف بيوفايبر وسبعة علاجات للشعر والبشرة، والحجز برسالة واتساب واحدة.',
   h1='شعر بيوفايبر، يُزرع شعرةً شعرة.', lead='علاجات الشعر والبشرة في مصر، والحجز برسالة واتساب واحدة.',
   c_title='ما الذي تودّ علاجه؟', c_note='اضغط على أحدها ليفتح واتساب وسؤالك مكتوب مسبقًا.',
   chips=[('تساقط الشعر', 'تساقط الشعر'), ('خفة الشعر', 'خفة الشعر'), ('الخطوط الرفيعة', 'الخطوط الرفيعة'), ('تجاويف تحت العين', 'تجاويف تحت العين'), ('الهالات السوداء', 'الهالات السوداء'), ('لون البشرة', 'لون البشرة وملمسها')],
   chip_msg='مرحبًا مركز شاكر، أودّ الاستفسار عن علاج {}.',
   f_h2='بيوفايبر: شعر جديد في اليوم نفسه', f_p='تُزرع ألياف متوافقة حيويًا في فروة الرأس واحدةً تلو الأخرى، فيكون الشعر الجديد موجودًا عند مغادرتك.',
   points=[('تخدير موضعي', 'تُخدَّر فروة الرأس قبل العلاج.'), ('اختبار صغير أولًا', 'تُزرع بضع ألياف لفحص استجابة فروة الرأس.'), ('مطابق لك', 'اللون والطول يُتفق عليهما في الاستشارة.')],
   f_btn='اقرأ عن بيوفايبر',
   t_h2='ثمانية علاجات، عيادة واحدة', t_lead='اضغط على أي علاج لتعرف المزيد عنه.', lead_kind='شعر، علاجنا الرئيسي',
   s_h2='الحجز برسالة واحدة', s_lead='بلا استمارات وبلا حسابات. واتساب أو مكالمة هاتفية فقط، ونرد بسرعة.',
   steps=[('راسلنا', 'أرسل اسمك وما تودّ علاجه عبر واتساب.'), ('قابل طبيبك', 'استشارة في العيادة بـ ٥٠٠ جنيه مصري، لفحصك وشرح الخيارات المتاحة لك.'), ('ابدأ العلاج', 'يبدأ علاجك بعد أن تتفقا معًا على الخطة.')],
   q_h2='أسئلة يطرحها الناس', q_link='كل الأسئلة',
   v_h2='زوروا مركز شاكر', v_lead='عيادتان في القاهرة. نرد بسرعة على واتساب ونؤكد موعدك.', v_card='جاهز للحجز؟', v_text='اختر واتساب أو مكالمة هاتفية، أيهما أسهل لك.',
   creds=['الوكيل الوحيد المعتمد لبيوفايبر', 'خبرة أكثر من ٢٠ عامًا', 'مصر الجديدة والمهندسين'],
   r_h2='نتائج بيوفايبر', r_lead='قبل وبعد، من مرضى مركز شاكر. تختلف النتائج من شخص لآخر.',
   before='قبل', after='بعد', fibres='ليفة بيوفايبر',
   alt_b='المريض {}: خفة الشعر أعلى الرأس قبل العلاج', alt_a='المريض {}: الرأس نفسه بعد {} ليفة بيوفايبر',
 ),
}

def home(lang):
    t, c = T[lang], HOME[lang]
    sfx = lang
    chips = '\n'.join(f'            <li><a class="chip" href="contact.html#book" data-wa="{esc(c["chip_msg"].format(m))}"><span>{l}</span>{ic("wa")}</a></li>' for l, m in c['chips'])
    points = '\n'.join(f'            <li>{ic("check")}<span><b>{a}</b>{b}</span></li>' for a, b in c['points'])
    tiles = []
    for i, tr in enumerate(TR):
        lead = i == 0
        kind = c['lead_kind'] if lead else tr['kind_' + sfx]
        tiles.append(f'''          <li{' class="is-lead"' if lead else ''} data-reveal style="--i: {i % 3}">
            <a class="tile{' tile--lead' if lead else ''}" href="services.html#{tr['id']}">
              <span class="tile__top"><span class="tile__name">{tr['name_' + sfx]}</span><span class="tile__line">{tr['tile_' + sfx]}</span></span>
              <span class="tile__foot"><span class="tile__kind">{kind}</span><span class="tile__go">{ic('go')}</span></span>
            </a>
          </li>''')
    steps = '\n'.join(f'          <li><h3>{a}</h3><p>{b}</p></li>' for a, b in c['steps'])
    pre = '../' if lang == 'ar' else ''
    num = (lambda n: f'{n:,}'.translate(str.maketrans('0123456789,', '٠١٢٣٤٥٦٧٨٩٬'))) if lang == 'ar' else (lambda n: f'{n:,}')
    creds = '\n'.join(f'            <li>{ic("check")}{x}</li>' for x in c['creds'])
    def shot(case, side, alt):
        return f'''<div class="result__img"><picture><source srcset="{pre}img/results/{case}-{side}.webp" type="image/webp"><img src="{pre}img/results/{case}-{side}.jpg" width="600" height="500" alt="{esc(alt)}" loading="lazy"></picture><span class="result__tag result__tag--{side}">{c[side]}</span></div>'''
    results = '\n'.join(f'''          <li data-reveal style="--i: {i}">
            <figure class="result">
              <div class="result__pair">
                {shot(case, 'before', c['alt_b'].format(num(i + 1)))}
                {shot(case, 'after', c['alt_a'].format(num(i + 1), num(n)))}
              </div>
              <figcaption><span class="result__n">{num(n)}</span> {c['fibres']}</figcaption>
            </figure>
          </li>''' for i, (case, n) in enumerate(RESULTS))
    faq3 = [FAQ[lang][0][2][0], FAQ[lang][0][2][3], FAQ[lang][1][2][4]]
    body = f'''    <section class="hero porcelain-2" aria-labelledby="hero-head">
      <div class="container hero__grid">
        <div class="hero__text">
          <h1 id="hero-head" class="unveil">{c['h1']}</h1>
          <span class="rule-gold" aria-hidden="true"></span>
          <p class="lead rise" style="--i: 1">{c['lead']}</p>
          <div class="actions rise" style="--i: 2">
            {wa_btn(t)}
            {call_btn(t)}
          </div>
          <ul class="creds rise" style="--i: 3">
{creds}
          </ul>
        </div>
        <div class="concierge rise" style="--i: 3">
          <p class="concierge__title">{c['c_title']}</p>
          <ul class="concierge__list">
{chips}
          </ul>
          <p class="concierge__note">{c['c_note']}</p>
        </div>
      </div>
    </section>

    <section class="section porcelain" aria-labelledby="bio">
      <div class="container feature">
        <figure class="arch" data-slot="consultation" data-alt="{esc(t['photo_slot_alt'])}">
          {PHOTO_IMG.format(alt=esc(t['photo_alt']), pre=pre)}
        </figure>
        <div class="feature__text">
          <h2 id="bio">{c['f_h2']}</h2>
          <p class="lead">{c['f_p']}</p>
          <ul class="points">
{points}
          </ul>
          <a class="btn btn--line" href="services.html#biofibre">{c['f_btn']}</a>
        </div>
      </div>
    </section>

    <section class="section porcelain-2" id="results" aria-labelledby="res">
      <div class="container">
        <div class="head">
          <h2 id="res">{c['r_h2']}</h2>
          <p class="lead">{c['r_lead']}</p>
        </div>
        <ul class="results">
{results}
        </ul>
      </div>
    </section>

    <section class="section treatments-band pine" id="treatments" aria-labelledby="tr">
      <div class="container">
        <div class="head">
          <h2 id="tr">{c['t_h2']}</h2>
          <p class="lead">{c['t_lead']}</p>
        </div>
        <ul class="tiles">
{chr(10).join(tiles)}
        </ul>
      </div>
    </section>

    <section class="section sage" aria-labelledby="steps">
      <div class="container">
        <div class="head">
          <h2 id="steps">{c['s_h2']}</h2>
          <p class="lead">{c['s_lead']}</p>
        </div>
        <ol class="steps">
{steps}
        </ol>
        <div class="actions">
          {wa_btn(t)}
          {call_btn(t)}
        </div>
      </div>
    </section>

    <section class="section porcelain" aria-labelledby="faq-h">
      <div class="container faq-wrap">
        <div class="faq-wrap__head">
          <h2 id="faq-h">{c['q_h2']}</h2>
          <a class="link" href="faq.html">{c['q_link']}</a>
        </div>
        <div class="qa">
{qa_list(faq3)}
        </div>
      </div>
    </section>

{visit_section(t, lang, c['v_h2'], c['v_lead'], c['v_card'], c['v_text'])}'''
    page(lang, 'index.html', c['title'], c['desc'], body, credit=True, slots=True)

# ---------------- SERVICES ----------------
SERV = {
 'en': dict(title='Our treatments, Chaker Center', desc='All eight treatments at Chaker Center in Egypt: BioFibre hair implants, stem cell treatment, MesoBotox, carboxytherapy, Botox and fillers, under eye filler, chemical peeling and dark circles.',
            h1='Our treatments', lead='Tap a treatment to read about it, then ask us on WhatsApp.',
            note='Every treatment begins with a consultation at the clinic, 500 Egyptian pounds. Your doctor explains the number of sessions, the aftercare and the price before you decide.',
            for_l='For', area_l='Area', steps_l='Your BioFibre visits', grid_l='The eight treatments',
            close='Close', prev='Previous', next='Next', prev_l='Previous treatment: {}', next_l='Next treatment: {}', count='{} of {}',
            close_h2='Not sure which one?', close_lead='Tell us what bothers you and we will book a consultation to find out.'),
 'ar': dict(title='علاجاتنا، مركز شاكر', desc='العلاجات الثمانية في مركز شاكر بمصر: زراعة ألياف بيوفايبر، الخلايا الجذعية، الميزوبوتوكس، الكربوكسي، البوتوكس والفيلر، فيلر تحت العين، التقشير الكيميائي وعلاج الهالات السوداء.',
            h1='علاجاتنا', lead='اضغط على أي علاج لتقرأ عنه، ثم اسألنا عبر واتساب.',
            note='يبدأ كل علاج باستشارة في العيادة بـ ٥٠٠ جنيه مصري، يشرح لك فيها طبيبك عدد الجلسات والعناية بعدها والسعر قبل أن تقرر.',
            for_l='مناسب لـ', area_l='المنطقة', steps_l='زيارات بيوفايبر', grid_l='العلاجات الثمانية',
            close='إغلاق', prev='السابق', next='التالي', prev_l='العلاج السابق: {}', next_l='العلاج التالي: {}', count='{} من {}',
            close_h2='لست متأكدًا من العلاج المناسب؟', close_lead='أخبرنا بما يزعجك، وسنحجز لك استشارة لمعرفة ذلك.'),
}

AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
def num(lang, n):
    return str(n).translate(AR_DIGITS) if lang == 'ar' else str(n)

def treatment_card(tr, i, lang):
    lead = i == 0
    kind = HOME[lang]['lead_kind'] if lead else tr['kind_' + lang]
    return f'''          <li{' class="is-lead"' if lead else ''}>
            <a class="tile{' tile--lead' if lead else ''} rise" style="--i: {i % 4}" href="#{tr['id']}" data-sheet="{tr['id']}" aria-haspopup="dialog">
              <span class="tile__top"><span class="tile__name">{tr['name_' + lang]}</span><span class="tile__line">{tr['tile_' + lang]}</span></span>
              <span class="tile__foot"><span class="tile__kind">{kind}</span><span class="tile__go">{ic('plus')}</span></span>
            </a>
          </li>'''

def treatment_sheet(tr, i, lang, s, t):
    n = len(TR)
    prev, nxt = TR[(i - 1) % n], TR[(i + 1) % n]
    kind = HOME[lang]['lead_kind'] if i == 0 else tr['kind_' + lang]
    paras = '\n'.join(f'        <p>{p}</p>' for p in tr['body_' + lang])
    steps = ''
    if tr.get('steps_' + lang):
        items = '\n'.join(f'          <li><span><b>{a}:</b> {b}</span></li>' for a, b in tr['steps_' + lang])
        steps = f'''
        <ol class="treatment__steps" aria-label="{s['steps_l']}">
{items}
        </ol>'''
    return f'''    <dialog class="sheet" id="{tr['id']}" aria-labelledby="h-{tr['id']}">
      <div class="sheet__head">
        <div class="sheet__title">
          <h2 id="h-{tr['id']}">{tr['name_' + lang]}</h2>
          <p class="sheet__kind">{kind}</p>
        </div>
        <button class="sheet__close" type="button" data-close aria-label="{s['close']}">{ic('x')}</button>
      </div>
      <div class="sheet__body">
        <dl class="treatment__facts"><div><dt>{s['for_l']}</dt><dd>{tr['for_' + lang]}</dd></div><div><dt>{s['area_l']}</dt><dd>{tr['area_' + lang]}</dd></div></dl>
{paras}{steps}
        <p class="sheet__note">{ic('info')}<span>{s['note']}</span></p>
      </div>
      <div class="sheet__foot">
        <div class="actions">
          <a class="btn btn--primary" href="contact.html#book" data-wa="{esc(tr['wa_' + lang])}">{ic('wa')}{tr['ask_' + lang]}</a>
          {call_btn(t)}
        </div>
        <div class="pager">
          <button class="pager__btn" type="button" data-go="{prev['id']}" aria-label="{esc(s['prev_l'].format(prev['name_' + lang]))}">{ic('prev')}<span>{s['prev']}</span></button>
          <span class="pager__count">{s['count'].format(num(lang, i + 1), num(lang, n))}</span>
          <button class="pager__btn" type="button" data-go="{nxt['id']}" aria-label="{esc(s['next_l'].format(nxt['name_' + lang]))}"><span>{s['next']}</span>{ic('next')}</button>
        </div>
      </div>
    </dialog>'''

def services(lang):
    t, s = T[lang], SERV[lang]
    cards = '\n'.join(treatment_card(tr, i, lang) for i, tr in enumerate(TR))
    sheets = '\n'.join(treatment_sheet(tr, i, lang, s, t) for i, tr in enumerate(TR))
    body = f'''    <section class="banner banner--slim porcelain-2" aria-labelledby="page-head">
      <div class="container banner__text">
        <h1 id="page-head" class="rise">{s['h1']}</h1>
        <p class="lead rise" style="--i: 1">{s['lead']}</p>
      </div>
    </section>

    <section class="section menu-band porcelain" aria-label="{s['grid_l']}">
      <div class="container">
        <ul class="menu-grid">
{cards}
          <li class="menu-ask rise" style="--i: 3">
            <p class="menu-ask__title">{s['close_h2']}</p>
            <p>{s['close_lead']}</p>
            <div class="actions">
              {wa_btn(t, 'btn btn--primary btn--small')}
              {call_btn(t, 'btn btn--line btn--small')}
            </div>
          </li>
        </ul>
      </div>
    </section>

    <div class="sheets">
{sheets}
    </div>'''
    page(lang, 'services.html', s['title'], s['desc'], body)

# ---------------- ABOUT ----------------
ABOUT = {
 'en': dict(title='About Chaker Center and its team', desc='Chaker Center pairs BioFibre hair implants with seven treatments for scalp and skin. Meet the team who treat you.',
            h1='Hair and skin, in one clinic.', lead='BioFibre hair implants and seven treatments for scalp and skin, in Heliopolis and Mohandeseen.',
            what='What the clinic treats', hair='Hair and scalp', skin='Face and skin',
            st='Every treatment here starts with a consultation.', st_body='Your doctor examines the scalp or skin first, explains the options and what to expect, and only then sets a plan with you.',
            team='The doctors who treat you', team_lead='More than 20 years of experience, and the only accredited BioFibre agent.',
            doctors=[('Dr Cherine Chaker', ['Consultant in head and neck surgery, Rouen University, France', 'Diploma in hair transplant surgery, Milan, Italy']),
                     ('Dr Ghada Mokhtar', ['Consultant in dermatology, Kasr Al Ainy, Cairo University', 'Diploma in hair transplant surgery, Milan, Italy'])],
            v_h2='Visit Chaker Center', v_lead='We will confirm your appointment time on WhatsApp or by phone.', v_card='Ready to book?', v_text='Choose WhatsApp or a phone call, whichever is easier for you.'),
 'ar': dict(title='عن مركز شاكر وفريقه', desc='يجمع مركز شاكر بين زراعة ألياف بيوفايبر وسبعة علاجات لفروة الرأس والبشرة. تعرّف على الفريق الذي يعالجك.',
            h1='الشعر والبشرة في عيادة واحدة.', lead='زراعة ألياف بيوفايبر وسبعة علاجات لفروة الرأس والبشرة، في مصر الجديدة والمهندسين.',
            what='ما تعالجه العيادة', hair='الشعر وفروة الرأس', skin='الوجه والبشرة',
            st='يبدأ كل علاج هنا باستشارة.', st_body='يفحص طبيبك فروة الرأس أو البشرة أولًا، ويشرح لك الخيارات وما يمكن توقعه، ثم يضع معك الخطة.',
            team='الأطباء الذين يعالجونك', team_lead='خبرة أكثر من ٢٠ عامًا، والوكيل الوحيد المعتمد لبيوفايبر.',
            doctors=[('د. شيرين شاكر', ['استشاري جراحة الرأس والرقبة، جامعة روان، فرنسا', 'دبلوم جراحة زراعة الشعر، ميلانو، إيطاليا']),
                     ('د. غادة مختار', ['استشاري الأمراض الجلدية، قصر العيني، جامعة القاهرة', 'دبلوم جراحة زراعة الشعر، ميلانو، إيطاليا'])],
            v_h2='زوروا مركز شاكر', v_lead='نؤكد موعدك عبر واتساب أو بالهاتف.', v_card='جاهز للحجز؟', v_text='اختر واتساب أو مكالمة هاتفية، أيهما أسهل لك.'),
}

def about(lang):
    t, a = T[lang], ABOUT[lang]
    li = lambda trs: '\n'.join(f'                <li><a class="link" href="services.html#{tr["id"]}">{tr["name_" + lang]}</a></li>' for tr in trs)
    team = '\n'.join(f'          <li><h3>{n}</h3><ul class="team__roles">' + ''.join(f'<li>{r}</li>' for r in roles) + '</ul></li>' for n, roles in a['doctors'])
    body = f'''    <section class="banner porcelain-2" aria-labelledby="page-head">
      <div class="container banner__grid">
        <div class="banner__text">
          <h1 id="page-head" class="rise">{a['h1']}</h1>
          <span class="rule-gold" aria-hidden="true"></span>
          <p class="lead rise" style="--i: 1">{a['lead']}</p>
        </div>
        <div class="actions rise" style="--i: 2">
          {wa_btn(t)}
        </div>
      </div>
    </section>

    <section class="section porcelain" aria-labelledby="what">
      <div class="container split-head">
        <h2 id="what">{a['what']}</h2>
        <table class="disciplines">
          <tbody>
            <tr>
              <th scope="row">{a['hair']}</th>
              <td><ul>
{li(TR[:2])}
              </ul></td>
            </tr>
            <tr>
              <th scope="row">{a['skin']}</th>
              <td><ul>
{li(TR[2:])}
              </ul></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="section pine" aria-label="{a['st']}">
      <div class="container">
        <p class="statement__line">{a['st']}</p>
        <p class="statement__body">{a['st_body']}</p>
      </div>
    </section>

    <section class="section porcelain" aria-labelledby="team">
      <div class="container split-head">
        <div class="faq-wrap__head">
          <h2 id="team">{a['team']}</h2>
          <p class="lead">{a['team_lead']}</p>
        </div>
        <ul class="team">
{team}
        </ul>
      </div>
    </section>

{visit_section(t, lang, a['v_h2'], a['v_lead'], a['v_card'], a['v_text'])}'''
    page(lang, 'clinic.html', a['title'], a['desc'], body)

# ---------------- FAQ ----------------
FAQP = {
 'en': dict(title='Questions about BioFibre and our treatments, Chaker Center', desc='Plain answers about BioFibre hair implants, the seven skin and scalp treatments, and booking at Chaker Center.',
            h1='Questions, answered plainly.', lead='About BioFibre, the seven treatments, and booking a visit.',
            close='Still have a question?', close_lead='Ask us on WhatsApp or call the clinic. A member of the team will answer.'),
 'ar': dict(title='أسئلة عن بيوفايبر وعلاجاتنا، مركز شاكر', desc='إجابات واضحة عن زراعة ألياف بيوفايبر، والعلاجات السبعة للبشرة وفروة الرأس، والحجز في مركز شاكر.',
            h1='أسئلة، وإجابات واضحة.', lead='عن بيوفايبر، والعلاجات السبعة، وحجز الزيارة.',
            close='ما زال لديك سؤال؟', close_lead='اسألنا عبر واتساب أو اتصل بالعيادة، وسيجيبك أحد أفراد الفريق.'),
}

def faq(lang):
    t, f = T[lang], FAQP[lang]
    groups = []
    for i, (name, gid, items) in enumerate(FAQ[lang]):
        bg = 'porcelain' if i % 2 == 0 else 'porcelain-2'
        groups.append(f'''    <section class="section {bg}" id="{gid}" aria-labelledby="q-{gid}">
      <div class="container faq-wrap">
        <div class="faq-wrap__head">
          <h2 id="q-{gid}">{name}</h2>
        </div>
        <div class="qa">
{qa_list(items)}
        </div>
      </div>
    </section>''')
    body = f'''    <section class="banner porcelain-2" aria-labelledby="page-head">
      <div class="container banner__grid">
        <div class="banner__text">
          <h1 id="page-head" class="rise">{f['h1']}</h1>
          <span class="rule-gold" aria-hidden="true"></span>
          <p class="lead rise" style="--i: 1">{f['lead']}</p>
        </div>
        <div class="actions rise" style="--i: 2">
          {wa_btn(t, msg=t['wa_q'])}
        </div>
      </div>
    </section>

{chr(10).join(groups)}

    <section class="section--s pine" aria-labelledby="close">
      <div class="container banner__grid">
        <div class="banner__text">
          <h2 id="close">{f['close']}</h2>
          <p class="lead">{f['close_lead']}</p>
        </div>
        <div class="actions">
          {wa_btn(t, msg=t['wa_q'])}
          {call_btn(t)}
        </div>
      </div>
    </section>'''
    page(lang, 'faq.html', f['title'], f['desc'], body)

# ---------------- CONTACT ----------------
CON = {
 'en': dict(title='Book a consultation, Chaker Center', desc='Book a consultation at Chaker Center on WhatsApp or by phone: choose a treatment and a day, and your message is written for you.',
            h1='Book a consultation.', lead='Fill in the card and WhatsApp opens with your message ready to send. We reply quickly. Prefer to talk? Call us.',
            card='Consultation card', name='Your name', treat='Treatment', choose='Choose one', unsure='Not sure yet',
            branch='Branch', either='Either branch', fee='Consultation at the clinic: 500 Egyptian pounds.', day='Preferred day', time='Preferred time', any='Any time',
            times=['Morning', 'Afternoon', 'Evening'], note='Anything we should know', submit='Open WhatsApp',
            intro='Hello Chaker Center, I would like to book a consultation.', invalid='Please add your name and choose a treatment.',
            unset='Nothing was sent: the clinic’s WhatsApp number is not connected yet.', opened='WhatsApp is open with your message. Press send there to reach the clinic.',
            v_h2='Our two clinics', both_open='Both are open Saturday to Wednesday, 10 am to 9 pm, and closed Thursday and Friday.', abroad_h='Also in Dubai and France',
            abroad=[('Dubai Healthcare City', None, ['01005183943', '01222148466']), ('Cannes, France', "13 rue d’Antibes, 06400 Cannes", None)]),
 'ar': dict(title='احجز استشارة، مركز شاكر', desc='احجز استشارة في مركز شاكر عبر واتساب أو بالهاتف: اختر العلاج واليوم، وتُكتب رسالتك تلقائيًا.',
            h1='احجز استشارة.', lead='املأ البطاقة ليفتح واتساب ورسالتك جاهزة للإرسال. نرد بسرعة. تفضّل الحديث؟ اتصل بنا.',
            card='بطاقة الاستشارة', name='اسمك', treat='العلاج', choose='اختر علاجًا', unsure='لست متأكدًا بعد',
            branch='الفرع', either='أي فرع', fee='الاستشارة في العيادة: ٥٠٠ جنيه مصري.', day='اليوم المفضل', time='الوقت المفضل', any='أي وقت',
            times=['صباحًا', 'بعد الظهر', 'مساءً'], note='ما يجب أن نعرفه', submit='افتح واتساب',
            intro='مرحبًا مركز شاكر، أودّ حجز استشارة.', invalid='يُرجى كتابة اسمك واختيار العلاج.',
            unset='لم يُرسَل شيء: رقم واتساب العيادة غير مُضاف بعد.', opened='تم فتح واتساب ورسالتك جاهزة. اضغط إرسال هناك للتواصل مع العيادة.',
            v_h2='عيادتانا', both_open='الفرعان مفتوحان من السبت إلى الأربعاء، من ١٠ صباحًا حتى ٩ مساءً، والخميس والجمعة إجازة.', abroad_h='ونستقبلكم أيضًا في دبي وفرنسا',
            abroad=[('مدينة دبي الطبية', None, ['01005183943', '01222148466']), ('كان، فرنسا', "13 rue d’Antibes, 06400 Cannes", None)]),
}

def contact(lang):
    t, c = T[lang], CON[lang]
    opts = '\n'.join(f'                  <option>{tr["name_" + lang]}</option>' for tr in TR)
    times = '\n'.join(f'                  <option>{x}</option>' for x in c['times'])
    branches = '\n'.join(f'              <option>{br["name_" + lang]}</option>' for br in BRANCHES)
    def branch_card(br):
        q = urllib.parse.quote(br['map'])
        phones = ''.join(f'<li><a href="tel:{tel(n)}" dir="ltr">{ic("phone")}{fmt(n)}</a></li>' for n in br['phones'])
        return f'''        <article class="branch" aria-labelledby="b-{br['id']}">
          <div class="branch__map"><iframe src="https://www.google.com/maps?q={q}&amp;output=embed" title="{esc(t['map_title'].format(br['name_' + lang]))}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
          <div class="branch__body">
            <h3 id="b-{br['id']}">{t['branch_l'].format(br['name_' + lang])}</h3>
            <p class="branch__line">{ic('pin')}<span>{br['addr_' + lang]}</span></p>
            <ul class="branch__phones">{phones}</ul>
            <a class="link" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">{t['maps']}</a>
          </div>
        </article>'''
    cards = '\n'.join(branch_card(br) for br in BRANCHES)
    def abroad_item(name, addr, nums):
        bits = [f'<span dir="ltr">{addr}</span>'] if addr else []
        bits += [f'<a href="tel:{tel(n)}" dir="ltr">{fmt(n)}</a>' for n in (nums or [])]
        if name.startswith('Cannes') or name.startswith('كان'):
            bits.append('<a href="tel:+33619875898" dir="ltr">+33 6 19 87 58 98</a>')
        return f'<div><dt>{name}</dt><dd>{" · ".join(bits)}</dd></div>'
    abroad = ''.join(abroad_item(*x) for x in c['abroad'])
    body = f'''    <section class="banner porcelain-2" aria-labelledby="page-head">
      <div class="container booking">
        <div class="booking__text">
          <h1 id="page-head" class="rise">{c['h1']}</h1>
          <span class="rule-gold" aria-hidden="true"></span>
          <p class="lead rise" style="--i: 1">{c['lead']}</p>
          <div class="actions rise" style="--i: 2">
            {call_btn(t)}
          </div>
        </div>
        <form class="book rise" style="--i: 2" id="book" data-book novalidate
          data-msg-intro="{esc(c['intro'])}"
          data-msg-invalid="{esc(c['invalid'])}"
          data-msg-unset="{esc(c['unset'])}"
          data-msg-opened="{esc(c['opened'])}">
          <p class="book__title">{c['card']}</p>
          <div class="fields-2">
            <div class="field">
              <label for="b-name">{c['name']}</label>
              <input id="b-name" name="name" type="text" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="b-treat">{c['treat']}</label>
              <select id="b-treat" name="treatment" required>
                <option value="">{c['choose']}</option>
{opts}
                  <option>{c['unsure']}</option>
              </select>
            </div>
          </div>
          <div class="fields-3">
            <div class="field">
              <label for="b-branch">{c['branch']}</label>
              <select id="b-branch" name="branch">
                <option value="">{c['either']}</option>
{branches}
              </select>
            </div>
            <div class="field">
              <label for="b-date">{c['day']}</label>
              <input id="b-date" name="date" type="date">
            </div>
            <div class="field">
              <label for="b-time">{c['time']}</label>
              <select id="b-time" name="time">
                <option value="">{c['any']}</option>
{times}
              </select>
            </div>
          </div>
          <div class="field">
            <label for="b-note">{c['note']}</label>
            <textarea id="b-note" name="note" rows="2"></textarea>
          </div>
          <p class="book__fee">{ic('info')}<span>{c['fee']}</span></p>
          <button class="btn btn--primary" type="submit">{ic('wa')}{c['submit']}</button>
          <p class="book__help" id="book-help" aria-live="polite"></p>
        </form>
      </div>
    </section>

    <section class="section porcelain-2" id="find" aria-labelledby="visit">
      <div class="container">
        <div class="head">
          <h2 id="visit">{c['v_h2']}</h2>
          <p class="lead">{c['both_open']}</p>
        </div>
        <div class="branches">
{cards}
        </div>
        <div class="elsewhere">
          <h3>{c['abroad_h']}</h3>
          <dl>{abroad}<div><dt>{t['email_l']}</dt><dd><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></dd></div></dl>
        </div>
      </div>
    </section>'''
    page(lang, 'contact.html', c['title'], c['desc'], body)

for lang in ('en', 'ar'):
    home(lang); services(lang); about(lang); faq(lang); contact(lang)

def write(name, text):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('wrote', name)

if SITE_URL:
    urls = []
    for lang, slug in PAGES:
        other = T[lang]['other']
        urls.append(f'  <url><loc>{page_url(lang, slug)}</loc>'
                    f'<xhtml:link rel="alternate" hreflang="{lang}" href="{page_url(lang, slug)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="{other}" href="{page_url(other, slug)}"/></url>')
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    write('sitemap.xml', head + '\n'.join(urls) + '\n</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')

# Security headers for Cloudflare (_headers is read at deploy, never served).
# The content security policy allows inline scripts only by their exact hash,
# so any script injected into a page is refused by the browser.
inline = set()
for lang, slug in PAGES:
    with open(os.path.join(OUT, 'ar' if lang == 'ar' else '', slug), encoding='utf-8') as f:
        inline.update(re.findall(r'<script>(.*?)</script>', f.read(), flags=re.S))
script_hashes = ' '.join(sorted(
    "'sha256-" + base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode() + "'" for s in inline))
CSP = '; '.join([
    "default-src 'self'",
    f"script-src 'self' {script_hashes}",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://api.fontshare.com",
    "font-src https://fonts.gstatic.com https://cdn.fontshare.com",
    "img-src 'self' data:",
    "frame-src https://www.google.com https://maps.google.com",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
])
write('_headers', '\n'.join([
    '/*',
    '  Strict-Transport-Security: max-age=31536000; includeSubDomains',
    f'  Content-Security-Policy: {CSP}',
    '  X-Frame-Options: DENY',
    '  X-Content-Type-Options: nosniff',
    '  Referrer-Policy: strict-origin-when-cross-origin',
    '  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()',
    '  Cross-Origin-Opener-Policy: same-origin',
    '',
]))
