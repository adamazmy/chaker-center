# Builds the Chaker Center static pages (EN + AR) into C:/Dev/WebDesign
import os, html
OUT = r"C:/Dev/WebDesign/v1"

ICONS = {
  'wa': '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>',
  'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
  'pin': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
  'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
  'go': '<line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/>',
  'check': '<polyline points="20 6 9 17 4 12"/>',
  'info': '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/>',
  'globe': '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
  'menu': '<line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/>',
}
def ic(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

PHOTO_IMG = '<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/The_Stethoscope%2C_Peru.jpg/1280px-The_Stethoscope%2C_Peru.jpg" srcset="https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/The_Stethoscope%2C_Peru.jpg/960px-The_Stethoscope%2C_Peru.jpg 960w, https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/The_Stethoscope%2C_Peru.jpg/1280px-The_Stethoscope%2C_Peru.jpg 1280w, https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/The_Stethoscope%2C_Peru.jpg/1920px-The_Stethoscope%2C_Peru.jpg 1920w" sizes="(min-width: 60rem) 40vw, 100vw" width="4113" height="2742" alt="{alt}" loading="lazy" style="object-position: 50% 45%">'
SLOT_SCRIPT = """  <script>window.hallmarkSlots = (m) => { for (const [k, v] of Object.entries(m)) { const s = document.querySelector(`[data-slot="${k}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img').forEach((o) => o.remove()); s.prepend(im); } };
document.querySelectorAll('[data-slot] img').forEach((i) => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove(), { once: true }); });</script>
"""

T = {}
T['en'] = dict(
  dir='ltr', other='ar', mono='C', brand='Chaker Center', home_label='Chaker Center, home', skip='Skip to content',
  fonts='<link rel="preconnect" href="https://api.fontshare.com">\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://api.fontshare.com/v2/css?f[]=gambetta@400&display=swap" rel="stylesheet">\n  <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600&display=swap" rel="stylesheet">',
  nav=[('index.html', 'Home'), ('services.html', 'Services'), ('clinic.html', 'About us'), ('faq.html', 'FAQ'), ('contact.html', 'Contact')],
  lang_label='العربية', lang_attr='ar', menu='Menu',
  book='Book on WhatsApp', call='Call the clinic', call_short='Call', wa_short='WhatsApp',
  wa_book='Hello Chaker Center, I would like to book a consultation.',
  wa_q='Hello Chaker Center, I have a question.',
  f_about='Hair restoration and aesthetic treatments in Egypt, booked with one message.',
  f_pages='Pages', f_contact='Get in touch', f_legal='Chaker Center, Egypt. Results differ from person to person; your doctor explains what to expect at consultation.',
  credit='Photograph: <a href="https://commons.wikimedia.org/wiki/File:The_Stethoscope,_Peru.jpg">Alex Proimos</a> (CC BY 2.0), Wikimedia Commons',
  addr_l='Address', addr='Clinic address to be added', hours_l='Opening hours', hours='Opening days and hours to be added', phone_l='Phone', phone='Clinic number to be added',
  learn='Learn more', photo_alt="A doctor's hands folding a stethoscope", photo_slot_alt="A Chaker Center doctor examining a patient's scalp in the consultation room",
)
T['ar'] = dict(
  dir='rtl', other='en', mono='ش', brand='مركز شاكر', home_label='مركز شاكر، الصفحة الرئيسية', skip='انتقل إلى المحتوى',
  fonts='<link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Naskh+Arabic:wght@500&display=swap" rel="stylesheet">',
  nav=[('index.html', 'الرئيسية'), ('services.html', 'خدماتنا'), ('clinic.html', 'من نحن'), ('faq.html', 'الأسئلة الشائعة'), ('contact.html', 'تواصل معنا')],
  lang_label='English', lang_attr='en', menu='القائمة',
  book='احجز عبر واتساب', call='اتصل بالعيادة', call_short='اتصال', wa_short='واتساب',
  wa_book='مرحبًا مركز شاكر، أودّ حجز استشارة.',
  wa_q='مرحبًا مركز شاكر، لديّ سؤال.',
  f_about='علاجات استعادة الشعر والتجميل في مصر، والحجز برسالة واحدة.',
  f_pages='الصفحات', f_contact='تواصل معنا', f_legal='مركز شاكر، مصر. تختلف النتائج من شخص لآخر، ويشرح لك طبيبك ما يمكن توقعه خلال الاستشارة.',
  credit='الصورة: <a href="https://commons.wikimedia.org/wiki/File:The_Stethoscope,_Peru.jpg" lang="en">Alex Proimos</a> (CC BY 2.0)، ويكيميديا كومنز',
  addr_l='العنوان', addr='عنوان العيادة يُضاف لاحقًا', hours_l='مواعيد العمل', hours='أيام ومواعيد العمل تُضاف لاحقًا', phone_l='الهاتف', phone='رقم العيادة يُضاف لاحقًا',
  learn='اعرف المزيد', photo_alt='يدا طبيب تطويان سماعة طبية', photo_slot_alt='طبيب في مركز شاكر يفحص فروة رأس مريض في غرفة الاستشارة',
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

    ('How do I book?', 'Send us a WhatsApp message with the treatment you are interested in and a day that suits you, or call the clinic.'),
    ('What does a treatment cost?', 'Prices depend on your plan, so they are given at consultation, before you commit to anything.'),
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

    ('كيف أحجز؟', 'أرسل لنا رسالة على واتساب بالعلاج الذي يهمك واليوم المناسب لك، أو اتصل بالعيادة.'),
    ('كم تكلفة العلاج؟', 'تعتمد الأسعار على خطتك، لذلك نوضحها في الاستشارة قبل أن تلتزم بأي شيء.'),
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
      <a class="brand" href="index.html" aria-label="{t['home_label']}"><span class="monogram" aria-hidden="true">{t['mono']}</span><span class="brand__name">{t['brand']}</span></a>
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
        <a class="brand" href="index.html" aria-label="{t['home_label']}"><span class="monogram" aria-hidden="true">{t['mono']}</span><span class="brand__name">{t['brand']}</span></a>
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
    alt_href = ('../' if lang == 'ar' else 'ar/') + slug
    pre = '../' if lang == 'ar' else ''
    doc = f'''<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="alternate" hreflang="{t['other']}" href="{alt_href}">
  {t['fonts']}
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

def facts_dl(t):
    return f'''<dl class="facts">
            <div>{ic('pin')}<dt>{t['addr_l']}</dt><dd><span class="fill" data-fill="address">{t['addr']}</span></dd></div>
            <div>{ic('clock')}<dt>{t['hours_l']}</dt><dd><span class="fill" data-fill="hours">{t['hours']}</span></dd></div>
            <div>{ic('phone')}<dt>{t['phone_l']}</dt><dd><span class="fill" data-fill="phone">{t['phone']}</span></dd></div>
          </dl>'''

def visit_section(t, lang, title, lead, card_title, card_text, sid='visit'):
    return f'''    <section class="section porcelain-2" id="find" aria-labelledby="{sid}">
      <div class="container visit">
        <div class="visit__text">
          <h2 id="{sid}">{title}</h2>
          <p class="lead">{lead}</p>
          {facts_dl(t)}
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
   s_h2='Booking takes one message', s_lead='No forms and no accounts. Just WhatsApp or a phone call.',
   steps=[('Message us', 'Send your name and what you would like to treat on WhatsApp.'), ('Meet your doctor', 'A consultation to examine you and explain your options.'), ('Begin treatment', 'Your treatment starts once you agree on a plan together.')],
   q_h2='Questions people ask', q_link='See all questions',
   v_h2='Visit Chaker Center', v_lead='We will confirm your appointment time on WhatsApp or by phone.', v_card='Ready to book?', v_text='Choose WhatsApp or a phone call, whichever is easier for you.',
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
   s_h2='الحجز برسالة واحدة', s_lead='بلا استمارات وبلا حسابات. واتساب أو مكالمة هاتفية فقط.',
   steps=[('راسلنا', 'أرسل اسمك وما تودّ علاجه عبر واتساب.'), ('قابل طبيبك', 'استشارة لفحصك وشرح الخيارات المتاحة لك.'), ('ابدأ العلاج', 'يبدأ علاجك بعد أن تتفقا معًا على الخطة.')],
   q_h2='أسئلة يطرحها الناس', q_link='كل الأسئلة',
   v_h2='زوروا مركز شاكر', v_lead='نؤكد موعدك عبر واتساب أو بالهاتف.', v_card='جاهز للحجز؟', v_text='اختر واتساب أو مكالمة هاتفية، أيهما أسهل لك.',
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
          {PHOTO_IMG.format(alt=esc(t['photo_alt']))}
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
            h1='Our treatments', lead='Eight treatments for hair and skin. Read, then ask us on WhatsApp.',
            note='Every treatment begins with a consultation. Your doctor explains the number of sessions, the aftercare and the price before you decide.',
            hair='For hair', skin='For skin', for_l='For', area_l='Area', steps_l='Your BioFibre visits',
            close_h2='Not sure which treatment is right?', close_lead='Tell us what bothers you, and we will book you a consultation to find out.'),
 'ar': dict(title='علاجاتنا، مركز شاكر', desc='العلاجات الثمانية في مركز شاكر بمصر: زراعة ألياف بيوفايبر، الخلايا الجذعية، الميزوبوتوكس، الكربوكسي، البوتوكس والفيلر، فيلر تحت العين، التقشير الكيميائي وعلاج الهالات السوداء.',
            h1='علاجاتنا', lead='ثمانية علاجات للشعر والبشرة. اقرأ، ثم اسألنا عبر واتساب.',
            note='يبدأ كل علاج باستشارة، يشرح لك فيها طبيبك عدد الجلسات والعناية بعدها والسعر قبل أن تقرر.',
            hair='للشعر', skin='للبشرة', for_l='مناسب لـ', area_l='المنطقة', steps_l='زيارات بيوفايبر',
            close_h2='لست متأكدًا من العلاج المناسب؟', close_lead='أخبرنا بما يزعجك، وسنحجز لك استشارة لمعرفة ذلك.'),
}

def treatment_article(tr, lang, s):
    sfx = lang
    paras = '\n'.join(f'            <p>{p}</p>' for p in tr['body_' + sfx])
    steps = ''
    if tr.get('steps_' + sfx):
        items = '\n'.join(f'              <li><span><b>{a}:</b> {b}</span></li>' for a, b in tr['steps_' + sfx])
        steps = f'''
            <ol class="treatment__steps" aria-label="{s['steps_l']}">
{items}
            </ol>'''
    return f'''        <article class="treatment" id="{tr['id']}" aria-labelledby="h-{tr['id']}">
          <div class="treatment__side">
            <h3 class="treatment__name" id="h-{tr['id']}">{tr['name_' + sfx]}</h3>
            <dl class="treatment__facts"><div><dt>{s['for_l']}</dt><dd>{tr['for_' + sfx]}</dd></div><div><dt>{s['area_l']}</dt><dd>{tr['area_' + sfx]}</dd></div></dl>
          </div>
          <div class="treatment__body">
{paras}{steps}
            <a class="btn btn--line" href="contact.html#book" data-wa="{esc(tr['wa_' + sfx])}">{ic('wa')}{tr['ask_' + sfx]}</a>
          </div>
        </article>'''

def services(lang):
    t, s = T[lang], SERV[lang]
    jump = '\n'.join(f'          <li><a href="#{tr["id"]}">{tr["name_" + lang]}</a></li>' for tr in TR)
    hair = '\n'.join(treatment_article(tr, lang, s) for tr in TR[:2])
    skin = '\n'.join(treatment_article(tr, lang, s) for tr in TR[2:])
    body = f'''    <section class="banner porcelain-2" aria-labelledby="page-head">
      <div class="container">
        <div class="banner__text">
          <h1 id="page-head" class="rise">{s['h1']}</h1>
          <span class="rule-gold" aria-hidden="true"></span>
          <p class="lead rise" style="--i: 1">{s['lead']}</p>
        </div>
        <ul class="jump rise" style="--i: 2" aria-label="{s['h1']}">
{jump}
        </ul>
      </div>
    </section>

    <section class="section porcelain" aria-labelledby="g-hair">
      <div class="container">
        <p class="register__note">{ic('info')}<span>{s['note']}</span></p>
        <h2 class="group-head" id="g-hair">{s['hair']}</h2>
{hair}
      </div>
    </section>

    <section class="section porcelain-2" aria-labelledby="g-skin">
      <div class="container">
        <h2 class="group-head" id="g-skin">{s['skin']}</h2>
{skin}
      </div>
    </section>

    <section class="section--s pine" aria-labelledby="close">
      <div class="container banner__grid">
        <div class="banner__text">
          <h2 id="close">{s['close_h2']}</h2>
          <p class="lead">{s['close_lead']}</p>
        </div>
        <div class="actions">
          {wa_btn(t)}
          {call_btn(t)}
        </div>
      </div>
    </section>'''
    page(lang, 'services.html', s['title'], s['desc'], body)

# ---------------- ABOUT ----------------
ABOUT = {
 'en': dict(title='About Chaker Center and its team', desc='Chaker Center pairs BioFibre hair implants with seven treatments for scalp and skin. Meet the team who treat you.',
            h1='Hair and skin, in one clinic.', lead='BioFibre hair implants, with seven treatments for scalp and skin.',
            what='What the clinic treats', hair='Hair and scalp', skin='Face and skin',
            st='Every treatment here starts with a consultation.', st_body='Your doctor examines the scalp or skin first, explains the options and what to expect, and only then sets a plan with you.',
            team='The people who treat you', team_lead='The Chaker Center team.', n_doc='Doctor’s name', n_mem='Team member’s name', role='Role and qualifications',
            v_h2='Visit Chaker Center', v_lead='We will confirm your appointment time on WhatsApp or by phone.', v_card='Ready to book?', v_text='Choose WhatsApp or a phone call, whichever is easier for you.'),
 'ar': dict(title='عن مركز شاكر وفريقه', desc='يجمع مركز شاكر بين زراعة ألياف بيوفايبر وسبعة علاجات لفروة الرأس والبشرة. تعرّف على الفريق الذي يعالجك.',
            h1='الشعر والبشرة في عيادة واحدة.', lead='زراعة ألياف بيوفايبر، مع سبعة علاجات لفروة الرأس والبشرة.',
            what='ما تعالجه العيادة', hair='الشعر وفروة الرأس', skin='الوجه والبشرة',
            st='يبدأ كل علاج هنا باستشارة.', st_body='يفحص طبيبك فروة الرأس أو البشرة أولًا، ويشرح لك الخيارات وما يمكن توقعه، ثم يضع معك الخطة.',
            team='الفريق الذي يعالجك', team_lead='فريق مركز شاكر.', n_doc='اسم الطبيب', n_mem='اسم عضو الفريق', role='التخصص والمؤهلات',
            v_h2='زوروا مركز شاكر', v_lead='نؤكد موعدك عبر واتساب أو بالهاتف.', v_card='جاهز للحجز؟', v_text='اختر واتساب أو مكالمة هاتفية، أيهما أسهل لك.'),
}

def about(lang):
    t, a = T[lang], ABOUT[lang]
    li = lambda trs: '\n'.join(f'                <li><a class="link" href="services.html#{tr["id"]}">{tr["name_" + lang]}</a></li>' for tr in trs)
    team = '\n'.join(f'          <li><h3><span class="fill" data-fill="team-{i}-name">{n}</span></h3><p><span class="fill" data-fill="team-{i}-role">{a["role"]}</span></p></li>' for i, n in enumerate([a['n_doc'], a['n_doc'], a['n_mem']], 1))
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
            h1='Book a consultation.', lead='Fill in the card and WhatsApp opens with your message ready to send. Prefer to talk? Call us.',
            card='Consultation card', name='Your name', treat='Treatment', choose='Choose one', unsure='Not sure yet', day='Preferred day', time='Preferred time', any='Any time',
            times=['Morning', 'Afternoon', 'Evening'], note='Anything we should know', submit='Open WhatsApp',
            intro='Hello Chaker Center, I would like to book a consultation.', invalid='Please add your name and choose a treatment.',
            unset='Nothing was sent: the clinic’s WhatsApp number is not connected yet.', opened='WhatsApp is open with your message. Press send there to reach the clinic.',
            v_h2='Finding the clinic', v_lead='Address, opening hours and phone number.', v_card='Prefer to talk?', v_text='Call the clinic, or send a WhatsApp message any time.'),
 'ar': dict(title='احجز استشارة، مركز شاكر', desc='احجز استشارة في مركز شاكر عبر واتساب أو بالهاتف: اختر العلاج واليوم، وتُكتب رسالتك تلقائيًا.',
            h1='احجز استشارة.', lead='املأ البطاقة ليفتح واتساب ورسالتك جاهزة للإرسال. تفضّل الحديث؟ اتصل بنا.',
            card='بطاقة الاستشارة', name='اسمك', treat='العلاج', choose='اختر علاجًا', unsure='لست متأكدًا بعد', day='اليوم المفضل', time='الوقت المفضل', any='أي وقت',
            times=['صباحًا', 'بعد الظهر', 'مساءً'], note='ما يجب أن نعرفه', submit='افتح واتساب',
            intro='مرحبًا مركز شاكر، أودّ حجز استشارة.', invalid='يُرجى كتابة اسمك واختيار العلاج.',
            unset='لم يُرسَل شيء: رقم واتساب العيادة غير مُضاف بعد.', opened='تم فتح واتساب ورسالتك جاهزة. اضغط إرسال هناك للتواصل مع العيادة.',
            v_h2='الوصول إلى العيادة', v_lead='العنوان ومواعيد العمل ورقم الهاتف.', v_card='تفضّل الحديث؟', v_text='اتصل بالعيادة، أو أرسل رسالة واتساب في أي وقت.'),
}

def contact(lang):
    t, c = T[lang], CON[lang]
    opts = '\n'.join(f'                  <option>{tr["name_" + lang]}</option>' for tr in TR)
    times = '\n'.join(f'                  <option>{x}</option>' for x in c['times'])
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
          <div class="fields-2">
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
          <button class="btn btn--primary" type="submit">{ic('wa')}{c['submit']}</button>
          <p class="book__help" id="book-help" aria-live="polite"></p>
        </form>
      </div>
    </section>

{visit_section(t, lang, c['v_h2'], c['v_lead'], c['v_card'], c['v_text'], sid='visit')}'''
    page(lang, 'contact.html', c['title'], c['desc'], body)

for lang in ('en', 'ar'):
    home(lang); services(lang); about(lang); faq(lang); contact(lang)
