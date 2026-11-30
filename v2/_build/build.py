# Builds Chaker Center v2 (English + Arabic) into C:/Dev/WebDesign/v2 and v2/ar
# Run: python v2/_build/build.py
import os, html
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))

ICONS = {
  'wa': '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>',
  'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
  'pin': '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
  'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
  'search': '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
  'menu': '<line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/>',
  'globe': '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
}
def ic(n): return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'
def esc(s): return html.escape(s, quote=True)
CUR = ' aria-current="page"'

PHOTO = 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/Close-up_of_a_stethoscope_chest_piece_in_a_womans_hand_with_a_blurry_background.jpg/{w}px-Close-up_of_a_stethoscope_chest_piece_in_a_womans_hand_with_a_blurry_background.jpg'
PHOTO_PAGE = 'https://commons.wikimedia.org/wiki/File:Close-up_of_a_stethoscope_chest_piece_in_a_womans_hand_with_a_blurry_background.jpg'

# ------------------------------------------------------------------ strings
S = {
 'en': dict(
  dir='ltr', other='ar', other_label='العربية', other_lang='ar',
  fonts='<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@400;600;700&display=swap" rel="stylesheet">',
  skip='Skip to content', brand='Chaker Center', home_label='Chaker Center, home', main_nav='Main', menu='Menu',
  nav=[('index.html#treatments', 'Treatments', None), ('index.html#biofibre', 'BioFibre', None), ('faq.html', 'Questions', 'faq.html'), ('contact.html', 'Contact', 'contact.html')],
  book='Book on WhatsApp', call='Call the clinic', wa_short='WhatsApp', call_short='Call', bar_label='Book a consultation',
  wa_book='Hello Chaker Center, I would like to book a consultation.', wa_q='Hello Chaker Center, I have a question.',
  colophon='<b>Chaker Center</b> is a hair and skin clinic in Egypt. Results differ from person to person; your doctor explains what to expect at consultation.',
  credit=f' Photograph: <a href="{PHOTO_PAGE}">Shixart1985</a> (CC BY 2.0), Wikimedia Commons.',
  f_links=[('index.html', 'Home'), ('index.html#treatments', 'Treatments'), ('faq.html', 'Questions'), ('contact.html', 'Contact')],
  addr_l='Address', addr='Clinic address to be added', hours_l='Opening hours', hours='Opening days and hours to be added', phone_l='Phone', phone='Clinic number to be added',
  # home
  h_title='Chaker Center, BioFibre hair implants in Egypt', h_desc='Chaker Center in Egypt: BioFibre hair implants and seven skin and scalp treatments. Book by WhatsApp, the contact form or a phone call.',
  h1='BioFibre hair implants in Egypt', h_lead='Fuller hair the day you leave, and seven skin treatments. Book by WhatsApp or phone.',
  photo_alt='A hand holding a stethoscope chest piece', photo_slot='A Chaker Center doctor with a patient in the consultation room',
  tr_h2='Eight treatments for hair and skin', tr_lead='Type what bothers you, or tap Ask to message us about it.',
  find_l='Find a treatment', find_ph='Hair loss, wrinkles, dark circles', find_count='{shown} of {total} treatments match',
  lead_tag='Lead treatment', ask='Ask', ask_aria='Ask about {name} on WhatsApp', ask_msg='Hello Chaker Center, I would like to ask about {name}.',
  empty='Nothing matches that yet. <a href="contact.html#book" data-wa="{wa_q}">Ask us on WhatsApp</a> and we will tell you which treatment fits.',
  bf_h2='What is BioFibre?', bf_lead='A hair implant made of biocompatible fibres, placed into the scalp one at a time under local anaesthesia.',
  benefits=[('Visible the same day', 'The new hair is in place when you leave.'), ('No donor hair needed', 'It suits people with little hair of their own to move.'), ('Matched to your hair', 'Colour, length and texture chosen with you.'), ('A short, local procedure', 'Local anaesthesia, and home the same day.'), ('Good to know', 'Some fibres shed; a short session replaces them.')],
  how_h2='From first visit to new hair',
  steps=[('Consultation', 'We examine your scalp and say if BioFibre fits.'), ('Tolerance test', 'A few fibres first, to check your scalp.'), ('Implant day', 'Fibres placed by hand, colour and length agreed.'), ('Upkeep', 'A short top-up when fibres shed.')],
  faq_h2='Questions people ask', faq_all='All questions', where_h2='Where to find us', where_link='Map and directions',
  close_h2='Book your consultation', close_lead='Message us on WhatsApp or call. We reply to confirm a time.',
  # faq
  q_title='Questions about BioFibre and booking, Chaker Center', q_desc='Plain answers about BioFibre hair implants, the other treatments, and booking a consultation at Chaker Center in Egypt.',
  q_h1='Questions, answered plainly.', q_lead='About BioFibre, the other treatments, and booking a visit.', q_aria='Questions',
  q_close='Still have a question?', q_close_lead='Ask us on WhatsApp or call the clinic.', q_ask='Ask on WhatsApp',
  # contact
  c_title='Contact and booking, Chaker Center', c_desc='Book a consultation at Chaker Center by WhatsApp, the contact form or a phone call, and find the clinic on the map.',
  c_h1='Contact Chaker Center', c_lead='Three ways to book: WhatsApp, a phone call, or the form below.', ways_h='Ways to book',
  ways=[('WhatsApp', 'Message us and we reply to confirm a time.', 'Open WhatsApp'), ('Phone', 'Speak to the clinic during opening hours.', None), ('Visit', 'The map, address and hours are below.', 'Map and directions')],
  form_h='Book with the form', form_p='Fill this in and WhatsApp opens with your message written.',
  f_name='Your name', f_phone='Your phone number', f_treat='Treatment', f_choose='Choose one', f_unsure='Not sure yet', f_day='Preferred day', f_time='Preferred time', f_any='Any time',
  f_times=['Morning', 'Afternoon', 'Evening'], f_note='Anything we should know', f_send='Send on WhatsApp',
  m_invalid='Please add your name and choose a treatment.', m_unset='Nothing was sent: the clinic’s WhatsApp number is not connected yet.', m_opened='WhatsApp is open with your message. Press send there to reach the clinic.',
  map_h='Find the clinic', map_title='Map showing Chaker Center', map_empty='The map appears here once the clinic address is added.', map_open='Open in Google Maps',
 ),
 'ar': dict(
  dir='rtl', other='en', other_label='English', other_lang='en',
  fonts='<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">',
  skip='انتقل إلى المحتوى', brand='مركز شاكر', home_label='مركز شاكر، الصفحة الرئيسية', main_nav='القائمة الرئيسية', menu='القائمة',
  nav=[('index.html#treatments', 'العلاجات', None), ('index.html#biofibre', 'بيوفايبر', None), ('faq.html', 'الأسئلة', 'faq.html'), ('contact.html', 'تواصل معنا', 'contact.html')],
  book='احجز عبر واتساب', call='اتصل بالعيادة', wa_short='واتساب', call_short='اتصال', bar_label='احجز استشارة',
  wa_book='مرحبًا مركز شاكر، أودّ حجز استشارة.', wa_q='مرحبًا مركز شاكر، لديّ سؤال.',
  colophon='<b>مركز شاكر</b> عيادة للشعر والبشرة في مصر. تختلف النتائج من شخص لآخر، ويشرح لك طبيبك ما يمكن توقعه خلال الاستشارة.',
  credit=f' الصورة: <a href="{PHOTO_PAGE}" lang="en">Shixart1985</a> (CC BY 2.0)، ويكيميديا كومنز.',
  f_links=[('index.html', 'الرئيسية'), ('index.html#treatments', 'العلاجات'), ('faq.html', 'الأسئلة'), ('contact.html', 'تواصل معنا')],
  addr_l='العنوان', addr='عنوان العيادة يُضاف لاحقًا', hours_l='مواعيد العمل', hours='أيام ومواعيد العمل تُضاف لاحقًا', phone_l='الهاتف', phone='رقم العيادة يُضاف لاحقًا',
  h_title='مركز شاكر، زراعة شعر بيوفايبر في مصر', h_desc='مركز شاكر في مصر: زراعة شعر بيوفايبر وسبعة علاجات للبشرة وفروة الرأس. احجز عبر واتساب أو نموذج التواصل أو بالهاتف.',
  h1='زراعة شعر بيوفايبر في مصر', h_lead='شعر أكثف يوم مغادرتك، وسبعة علاجات للبشرة. احجز عبر واتساب أو بالهاتف.',
  photo_alt='يد تمسك سماعة طبية', photo_slot='طبيب في مركز شاكر مع مريض في غرفة الاستشارة',
  tr_h2='ثمانية علاجات للشعر والبشرة', tr_lead='اكتب ما يزعجك، أو اضغط «اسأل» لمراسلتنا عنه.',
  find_l='ابحث عن علاج', find_ph='تساقط الشعر، التجاعيد، الهالات', find_count='{shown} من {total} علاجات مطابقة',
  lead_tag='العلاج الرئيسي', ask='اسأل', ask_aria='اسأل عن {name} عبر واتساب', ask_msg='مرحبًا مركز شاكر، أودّ الاستفسار عن {name}.',
  empty='لا يوجد تطابق بعد. <a href="contact.html#book" data-wa="{wa_q}">اسألنا عبر واتساب</a> وسنخبرك بالعلاج المناسب.',
  bf_h2='ما هو بيوفايبر؟', bf_lead='زراعة شعر بألياف متوافقة حيويًا، تُزرع في فروة الرأس واحدةً تلو الأخرى تحت تخدير موضعي.',
  benefits=[('يظهر في اليوم نفسه', 'يكون الشعر الجديد في مكانه عند مغادرتك.'), ('لا حاجة لشعر مانح', 'يناسب من لديهم شعر قليل لا يكفي للنقل.'), ('مطابق لشعرك', 'اللون والطول والملمس تختارها معنا.'), ('إجراء قصير وموضعي', 'تخدير موضعي، والعودة إلى المنزل في اليوم نفسه.'), ('من المهم أن تعرف', 'تتساقط بعض الألياف، وتعوّضها جلسة قصيرة.')],
  how_h2='من الزيارة الأولى إلى الشعر الجديد',
  steps=[('الاستشارة', 'نفحص فروة رأسك ونخبرك إن كان بيوفايبر مناسبًا.'), ('اختبار التحمّل', 'بضع ألياف أولًا لفحص فروة رأسك.'), ('يوم الزراعة', 'تُزرع الألياف يدويًا باللون والطول المتفق عليهما.'), ('المتابعة', 'جلسة قصيرة لتعويض ما يتساقط.')],
  faq_h2='أسئلة يطرحها الناس', faq_all='كل الأسئلة', where_h2='أين تجدنا', where_link='الخريطة والاتجاهات',
  close_h2='احجز استشارتك', close_lead='راسلنا عبر واتساب أو اتصل بنا، وسنرد لتأكيد الموعد.',
  q_title='أسئلة عن بيوفايبر والحجز، مركز شاكر', q_desc='إجابات واضحة عن زراعة شعر بيوفايبر، والعلاجات الأخرى، وحجز استشارة في مركز شاكر بمصر.',
  q_h1='أسئلة، وإجابات واضحة.', q_lead='عن بيوفايبر، والعلاجات الأخرى، وحجز الزيارة.', q_aria='الأسئلة',
  q_close='ما زال لديك سؤال؟', q_close_lead='اسألنا عبر واتساب أو اتصل بالعيادة.', q_ask='اسأل عبر واتساب',
  c_title='التواصل والحجز، مركز شاكر', c_desc='احجز استشارة في مركز شاكر عبر واتساب أو نموذج التواصل أو بالهاتف، واعثر على العيادة على الخريطة.',
  c_h1='تواصل مع مركز شاكر', c_lead='ثلاث طرق للحجز: واتساب، أو مكالمة هاتفية، أو النموذج أدناه.', ways_h='طرق الحجز',
  ways=[('واتساب', 'راسلنا وسنرد لتأكيد الموعد.', 'افتح واتساب'), ('الهاتف', 'تحدّث مع العيادة خلال مواعيد العمل.', None), ('الزيارة', 'الخريطة والعنوان ومواعيد العمل أدناه.', 'الخريطة والاتجاهات')],
  form_h='احجز عبر النموذج', form_p='املأ النموذج ليفتح واتساب ورسالتك مكتوبة.',
  f_name='اسمك', f_phone='رقم هاتفك', f_treat='العلاج', f_choose='اختر علاجًا', f_unsure='لست متأكدًا بعد', f_day='اليوم المفضل', f_time='الوقت المفضل', f_any='أي وقت',
  f_times=['صباحًا', 'بعد الظهر', 'مساءً'], f_note='ما يجب أن نعرفه', f_send='أرسل عبر واتساب',
  m_invalid='يُرجى كتابة اسمك واختيار العلاج.', m_unset='لم يُرسَل شيء: رقم واتساب العيادة غير مُضاف بعد.', m_opened='تم فتح واتساب ورسالتك جاهزة. اضغط إرسال هناك للتواصل مع العيادة.',
  map_h='اعثر على العيادة', map_title='خريطة توضح موقع مركز شاكر', map_empty='تظهر الخريطة هنا بعد إضافة عنوان العيادة.', map_open='افتح في خرائط Google',
 ),
}

# id, en name, ar name, en line, ar line, keywords (both languages so either can be typed)
TREAT = [
  ('biofibre', 'BioFibre hair implant', 'زراعة شعر بيوفايبر', 'Fibres placed one by one, visible the same day.', 'ألياف تُزرع واحدةً تلو الأخرى، وتظهر في اليوم نفسه.', 'hair loss bald baldness thinning implant transplant fibres crown hairline تساقط الشعر صلع خفة زراعة ألياف'),
  ('stem', 'Stem cell treatment', 'علاج الخلايا الجذعية', 'A regenerative treatment for thinning hair.', 'علاج تجديدي لضعف الشعر.', 'hair loss thinning shedding weak hair regrow تساقط خفة ضعف الشعر'),
  ('mesobotox', 'MesoBotox', 'ميزوبوتوكس', 'Micro-doses that soften fine lines.', 'جرعات دقيقة لتنعيم الخطوط الرفيعة.', 'fine lines wrinkles pores face neck خطوط تجاعيد مسام الوجه الرقبة'),
  ('carboxy', 'Carboxytherapy', 'العلاج بالكربوكسي', 'Medical CO₂ to support circulation.', 'ثاني أكسيد كربون طبي لدعم الدورة الدموية.', 'circulation skin quality face body scalp الدورة الدموية جودة البشرة'),
  ('botox', 'Botox and fillers', 'البوتوكس والفيلر', 'Lines relaxed, lost volume restored.', 'تخفيف التجاعيد واستعادة الامتلاء.', 'wrinkles lines forehead volume cheeks lips تجاعيد خطوط الجبهة امتلاء الخدود الشفاه'),
  ('undereye', 'Under eye filler', 'فيلر تحت العين', 'Eases hollows beneath the eyes.', 'يخفف تجاويف ما تحت العين.', 'eyes tired hollows tear trough العين تعب تجاويف'),
  ('peel', 'Chemical peeling', 'التقشير الكيميائي', 'Evens tone and smooths texture.', 'يوحّد اللون وينعّم الملمس.', 'pigmentation marks dull tone texture تصبغات بقع لون البشرة ملمس'),
  ('circles', 'Dark circles treatment', 'علاج الهالات السوداء', 'Matched to the cause of the shadows.', 'خطة تناسب سبب الهالات.', 'eyes dark circles shadows pigment العين الهالات السوداء ظلال'),
]

FAQ = {
 'en': [
  ('BioFibre', 'q-biofibre', [
    ('Is BioFibre the same as a hair transplant?', 'No. A transplant moves your own follicles. BioFibre implants biocompatible fibres, so it can work when there is little donor hair to move.'),
    ('Will I see the result straight away?', 'Yes. The fibres are in place when you leave the clinic. The scalp then needs time to settle, and your doctor tells you what to expect.'),
    ('Why is there a test first?', 'A small number of fibres is placed to see how your scalp responds before the full session is planned.'),
    ('Does it hurt?', 'The scalp is numbed with local anaesthesia before any fibre is placed.'),
    ('Do the fibres need upkeep?', 'Yes. Some fibres shed over time and a short session replaces them. Gentle care and regular check-ups help them last.'),
  ]),
  ('Treatments and booking', 'q-booking', [
    ('Which treatment is right for me?', 'That is what the consultation is for. Your doctor examines your hair or skin and explains the options before anything is booked.'),
    ('Can treatments be combined?', 'Some can. Your doctor says which, and in what order, as part of your plan.'),
    ('Is there any recovery time?', 'It depends on the treatment. You hear what to expect, and how to care for the area afterwards, before you agree to it.'),
    ('How do I book?', 'Message us on WhatsApp, fill in the form on the contact page, or call the clinic.'),
    ('What does a treatment cost?', 'Prices depend on your plan, so they are given at consultation, before you commit to anything.'),
  ]),
 ],
 'ar': [
  ('بيوفايبر', 'q-biofibre', [
    ('هل بيوفايبر هو نفسه زراعة الشعر؟', 'لا. زراعة الشعر تنقل بصيلاتك الطبيعية، أما بيوفايبر فيزرع أليافًا متوافقة حيويًا، لذا قد يناسبك حتى لو كان الشعر المانح قليلًا.'),
    ('هل أرى النتيجة فورًا؟', 'نعم. تكون الألياف في مكانها عند مغادرتك العيادة، ثم تحتاج فروة الرأس إلى بعض الوقت لتهدأ، ويشرح لك طبيبك ما يمكن توقعه.'),
    ('لماذا يُجرى اختبار أولًا؟', 'يُزرع عدد صغير من الألياف لمعرفة استجابة فروة رأسك قبل التخطيط للجلسة الكاملة.'),
    ('هل الإجراء مؤلم؟', 'تُخدَّر فروة الرأس موضعيًا قبل زراعة أي ليفة.'),
    ('هل تحتاج الألياف إلى متابعة؟', 'نعم. تتساقط بعض الألياف مع الوقت وتعوّضها جلسة قصيرة، وتساعد العناية اللطيفة والمراجعات المنتظمة على بقائها.'),
  ]),
  ('العلاجات والحجز', 'q-booking', [
    ('ما العلاج المناسب لي؟', 'هذا هو الهدف من الاستشارة: يفحص طبيبك شعرك أو بشرتك ويشرح لك الخيارات قبل حجز أي شيء.'),
    ('هل يمكن الجمع بين أكثر من علاج؟', 'بعضها نعم. يحدد طبيبك أيها وبأي ترتيب ضمن خطتك.'),
    ('هل هناك فترة تعافٍ؟', 'يعتمد ذلك على العلاج. ستعرف ما يمكن توقعه وكيف تعتني بالمنطقة بعده قبل أن توافق عليه.'),
    ('كيف أحجز؟', 'راسلنا عبر واتساب، أو املأ النموذج في صفحة التواصل، أو اتصل بالعيادة.'),
    ('كم تكلفة العلاج؟', 'تعتمد الأسعار على خطتك، لذلك نوضحها في الاستشارة قبل أن تلتزم بأي شيء.'),
  ]),
 ],
}

# ------------------------------------------------------------------ parts
def wa(t, label=None, cls='btn btn--primary', msg=None):
    return f'<a class="{cls}" href="contact.html#book" data-wa="{esc(msg or t["wa_book"])}">{ic("wa")}{label or t["book"]}</a>'
def call(t, label=None, cls='btn'):
    return f'<a class="{cls}" href="contact.html#ways" data-tel>{ic("phone")}{label or t["call"]}</a>'

def other_href(lang, slug):
    return ('ar/' if lang == 'en' else '../') + slug

def nav(t, lang, slug):
    links = '\n'.join(f'        <li><a href="{h}"{CUR if p == slug else ""}>{l}</a></li>' for h, l, p in t['nav'])
    mlinks = '\n'.join(f'            <li><a href="{h}"{CUR if p == slug else ""}>{l}</a></li>' for h, l, p in t['nav'])
    return f'''  <div class="nav-wrap">
    <nav class="nav" aria-label="{t['main_nav']}">
      <a class="wordmark" href="index.html" aria-label="{t['home_label']}">{t['brand']}</a>
      <ul class="nav__links">
{links}
      </ul>
      <a class="lang" href="{other_href(lang, slug)}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{ic('globe')}{t['other_label']}</a>
      {wa(t, cls='btn btn--primary btn--small')}
      <details class="menu">
        <summary>{ic('menu')}{t['menu']}</summary>
        <ul>
{mlinks}
            <li class="menu__lang"><a href="{other_href(lang, slug)}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_label']}</a></li>
        </ul>
      </details>
    </nav>
  </div>'''

def footer(t, lang, slug, credit):
    links = '\n'.join(f'        <li><a href="{h}">{l}</a></li>' for h, l in t['f_links'])
    return f'''  <footer class="footer">
    <div class="container footer__grid">
      <p class="colophon">{t['colophon']}<span data-credits>{t['credit'] if credit else ''}</span></p>
      <ul class="footer__links">
{links}
        <li><a href="{other_href(lang, slug)}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_label']}</a></li>
      </ul>
    </div>
  </footer>
  <div class="bookbar">
    <div class="bookbar__inner">
      <span class="bookbar__label">{t['bar_label']}</span>
      {wa(t, t['wa_short'])}
      {call(t, t['call_short'])}
    </div>
  </div>'''

SLOTS = """  <script>window.hallmarkSlots = (m) => { for (const [k, v] of Object.entries(m)) { const s = document.querySelector(`[data-slot="${k}"]`); if (!s) continue; const im = new Image(); im.src = typeof v === 'string' ? v : v.src; im.alt = (typeof v === 'object' && v.alt) || s.dataset.alt || ''; s.querySelectorAll(':scope > img').forEach((o) => o.remove()); s.prepend(im); } };
document.querySelectorAll('[data-slot] img').forEach((i) => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove(), { once: true }); });</script>
"""

def page(lang, slug, title, desc, body, credit=False, slots=False):
    t = S[lang]
    pre = '../' if lang == 'ar' else ''
    doc = f'''<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="alternate" hreflang="{t['other_lang']}" href="{other_href(lang, slug)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  {t['fonts']}
  <link rel="stylesheet" href="{pre}css/site.css">
  <script>document.documentElement.classList.add('js');</script>
</head>
<body>
  <a class="skip" href="#main">{t['skip']}</a>
{nav(t, lang, slug)}

  <main id="main">
{body}
  </main>

{footer(t, lang, slug, credit)}
{SLOTS if slots else ''}  <script src="{pre}js/site.js" defer></script>
</body>
</html>
'''
    folder = os.path.join(OUT, 'ar') if lang == 'ar' else OUT
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, slug), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('wrote', ('ar/' if lang == 'ar' else '') + slug)

def qa(items):
    return '\n'.join(f'          <details><summary><span>{q}</span></summary><p>{a}</p></details>' for q, a in items)

def place(t):
    return f'''<dl class="place">
          <div>{ic('pin')}<dt>{t['addr_l']}</dt><dd><span class="fill" data-fill="address">{t['addr']}</span></dd></div>
          <div>{ic('clock')}<dt>{t['hours_l']}</dt><dd><span class="fill" data-fill="hours">{t['hours']}</span></dd></div>
          <div>{ic('phone')}<dt>{t['phone_l']}</dt><dd><span class="fill" data-fill="phone">{t['phone']}</span></dd></div>
        </dl>'''

def close(t, h2, lead, first):
    return f'''    <section class="section close" data-hide-bar aria-labelledby="book-h">
      <div class="container close__grid">
        <div class="close__text">
          <h2 id="book-h">{h2}</h2>
          <p class="lead">{lead}</p>
        </div>
        <div class="actions">
          {first}
          {call(t)}
        </div>
      </div>
    </section>'''

# ------------------------------------------------------------------ pages
def home(lang):
    t = S[lang]; ar = lang == 'ar'
    rows = []
    for tid, en, arn, enl, arl, keys in TREAT:
        name, line = (arn, arl) if ar else (en, enl)
        tag = f' <span class="tag tag--on">{t["lead_tag"]}</span>' if tid == 'biofibre' else ''
        rows.append(f'''        <li id="t-{tid}" data-keys="{esc(keys + ' ' + en)}">
          <div class="shelf__name"><h3>{name}</h3>{tag}</div>
          <p>{line}</p>
          <a class="btn btn--small" href="contact.html#book" data-wa="{esc(t['ask_msg'].format(name=name))}" aria-label="{esc(t['ask_aria'].format(name=name))}">{ic('wa')}{t['ask']}</a>
        </li>''')
    srcset = ', '.join(f'{PHOTO.format(w=w)} {w}w' for w in (960, 1280, 1920))
    benefits = '\n'.join(f'          <li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['benefits'])
    steps = '\n'.join(f'          <li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['steps'])
    f = FAQ[lang]
    body = f'''    <section class="marquee" data-hide-bar aria-labelledby="hero-head">
      <div class="container marquee__grid">
        <div class="marquee__text">
          <h1 id="hero-head">{t['h1']}</h1>
          <p class="lead">{t['h_lead']}</p>
          <div class="actions">
            {wa(t)}
            {call(t)}
          </div>
        </div>
        <figure class="photo" data-slot="hero" data-alt="{esc(t['photo_slot'])}">
          <img src="{PHOTO.format(w=1280)}" srcset="{srcset}" sizes="(min-width: 60rem) 40vw, 100vw" width="5725" height="3822" alt="{esc(t['photo_alt'])}" fetchpriority="high" style="object-position: 50% 40%">
        </figure>
      </div>
    </section>

    <section class="section" id="treatments" aria-labelledby="tr">
      <div class="container">
        <div class="head">
          <h2 id="tr">{t['tr_h2']}</h2>
          <p class="lead">{t['tr_lead']}</p>
        </div>
        <div class="finder" data-finder="shelf" data-count="{esc(t['find_count'])}">
          <label for="find">{t['find_l']}</label>
          <div class="finder__field">{ic('search')}<input id="find" type="search" placeholder="{esc(t['find_ph'])}" autocomplete="off"></div>
          <p class="finder__count" aria-live="polite"></p>
        </div>
        <ul class="shelf" id="shelf">
{chr(10).join(rows)}
          <li class="shelf__empty" data-empty hidden>{t['empty'].format(wa_q=esc(t['wa_q']))}</li>
        </ul>
      </div>
    </section>

    <section class="section well-band" id="biofibre" aria-labelledby="bf">
      <div class="container">
        <h2 id="bf">{t['bf_h2']}</h2>
        <p class="explain__lead">{t['bf_lead']}</p>
        <ul class="benefits">
{benefits}
        </ul>
      </div>
    </section>

    <section class="section sage-band" aria-labelledby="how">
      <div class="container">
        <div class="head">
          <h2 id="how">{t['how_h2']}</h2>
        </div>
        <ol class="notice">
{steps}
        </ol>
      </div>
    </section>

    <section class="section well-band" aria-labelledby="faq-h">
      <div class="container">
        <div class="head">
          <h2 id="faq-h">{t['faq_h2']}</h2>
          <p class="lead"><a href="faq.html">{t['faq_all']}</a></p>
        </div>
        <div class="qa">
{qa([f[0][2][0], f[0][2][3], f[1][2][4]])}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="where">
      <div class="container">
        <div class="head">
          <h2 id="where">{t['where_h2']}</h2>
          <p class="lead"><a href="contact.html#map">{t['where_link']}</a></p>
        </div>
        {place(t)}
      </div>
    </section>

{close(t, t['close_h2'], t['close_lead'], wa(t))}'''
    page(lang, 'index.html', t['h_title'], t['h_desc'], body, credit=True, slots=True)

def faq(lang):
    t = S[lang]
    groups = '\n\n'.join(f'''        <div class="faq-group" id="{gid}">
          <h2>{name}</h2>
          <div class="qa">
{qa(items)}
          </div>
        </div>''' for name, gid, items in FAQ[lang])
    body = f'''    <section class="banner" aria-labelledby="page-head">
      <div class="container banner__grid">
        <h1 id="page-head">{t['q_h1']}</h1>
        <p class="lead">{t['q_lead']}</p>
      </div>
    </section>

    <section class="section" aria-label="{t['q_aria']}">
      <div class="container">
{groups}
      </div>
    </section>

{close(t, t['q_close'], t['q_close_lead'], wa(t, t['q_ask'], msg=t['wa_q']))}'''
    page(lang, 'faq.html', t['q_title'], t['q_desc'], body)

def contact(lang):
    t = S[lang]; ar = lang == 'ar'
    opts = '\n'.join(f'              <option>{arn if ar else en}</option>' for _, en, arn, _, _, _ in TREAT)
    times = '\n'.join(f'                <option>{x}</option>' for x in t['f_times'])
    (w1, w1p, w1b), (w2, w2p, _), (w3, w3p, w3b) = t['ways']
    body = f'''    <section class="banner" aria-labelledby="page-head">
      <div class="container banner__grid">
        <h1 id="page-head">{t['c_h1']}</h1>
        <p class="lead">{t['c_lead']}</p>
      </div>
    </section>

    <section class="section--s" id="ways" data-hide-bar aria-labelledby="ways-h">
      <div class="container">
        <h2 class="visually-hidden" id="ways-h">{t['ways_h']}</h2>
        <ul class="ways">
          <li><h3>{w1}</h3><p>{w1p}</p>{wa(t, w1b)}</li>
          <li><h3>{w2}</h3><p>{w2p}</p>{call(t)}</li>
          <li><h3>{w3}</h3><p>{w3p}</p><a class="btn" href="#map">{ic('pin')}{w3b}</a></li>
        </ul>
      </div>
    </section>

    <section class="section well-band" data-hide-bar aria-labelledby="form-h">
      <div class="container book-grid">
        <form class="form" id="book" data-book novalidate
          data-msg-intro="{esc(t['wa_book'])}"
          data-msg-invalid="{esc(t['m_invalid'])}"
          data-msg-unset="{esc(t['m_unset'])}"
          data-msg-opened="{esc(t['m_opened'])}">
          <h2 class="form__title" id="form-h">{t['form_h']}</h2>
          <p>{t['form_p']}</p>
          <div class="fields-2">
            <div class="field">
              <label for="b-name">{t['f_name']}</label>
              <input id="b-name" name="name" type="text" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="b-phone">{t['f_phone']}</label>
              <input id="b-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" dir="ltr">
            </div>
          </div>
          <div class="field">
            <label for="b-treat">{t['f_treat']}</label>
            <select id="b-treat" name="treatment" required>
              <option value="">{t['f_choose']}</option>
{opts}
              <option>{t['f_unsure']}</option>
            </select>
          </div>
          <div class="fields-2">
            <div class="field">
              <label for="b-date">{t['f_day']}</label>
              <input id="b-date" name="date" type="date">
            </div>
            <div class="field">
              <label for="b-time">{t['f_time']}</label>
              <select id="b-time" name="time">
                <option value="">{t['f_any']}</option>
{times}
              </select>
            </div>
          </div>
          <div class="field">
            <label for="b-note">{t['f_note']}</label>
            <textarea id="b-note" name="note" rows="3"></textarea>
          </div>
          <div class="actions"><button class="btn btn--primary" type="submit">{ic('wa')}{t['f_send']}</button></div>
          <p class="form__help" id="book-help" aria-live="polite"></p>
        </form>
        <div class="map" id="map">
          <h2 class="form__title">{t['map_h']}</h2>
          <div class="map__frame" data-map data-map-title="{esc(t['map_title'])}">
            <div class="map__empty">{ic('pin')}<p>{t['map_empty']}</p></div>
          </div>
          <p><a href="#map" data-directions>{t['map_open']}</a></p>
          {place(t)}
        </div>
      </div>
    </section>'''
    page(lang, 'contact.html', t['c_title'], t['c_desc'], body)

for lang in ('en', 'ar'):
    home(lang); faq(lang); contact(lang)
