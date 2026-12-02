import json
from pathlib import Path
from html import escape
from homepage import render_home
from aboutpage import render_about

ROOT = Path(__file__).parent
DIST = ROOT / 'dist'
BASE = 'https://richard-zeinoun.mario-koubayati.chatgpt.site'
MAP = 'https://maps.app.goo.gl/LvfU7q7EC56XsxoN6'
WA = 'https://wa.me/96181148802'

# Menu prices in thousands of LBP, transcribed from the owner's corrected menu PDF (December 2026).
categories = [
 ('sandwiches','Sandwiches','سندويشات',[
 ('Fries','بطاطا',300),('Cauliflower','قرنبيط',300),('Eggplant','باذنجان',300),('Soujouk','سجق',500),('Makanek','مقانق',500),('Chicken liver','قصبة دجاج',450),('Kafta','كفتة',450),('Kebab','كباب',450),('Shanklish from Qobayat','شنكليش (القبيات)',250),('Fajita','فاهيتا',550),('Crispy chicken','كريسبي',600),('Tawouk','طاووق',550),('Philadelphia','فيلادلفيا',550),('Chicken sub','تشيكن ساب',550),('Mixed fried vegetables','مقالي مشكّل',330),('Pulled chicken','دجاج مسحّب',450),('Hummus with tahini','حمص بالطحينة',200)]),
 ('shawarma','Shawarma','شاورما',[
 ('Chicken shawarma · small','شاورما دجاج (صغير)',400),('Chicken shawarma · large','شاورما دجاج (كبير)',500),('Beef shawarma · small','شاورما لحم (صغير)',450),('Beef shawarma · large','شاورما لحم (كبير)',600),('Beef shawarma saj','شاورما لحم عربي (خبز صاج)',650),('Chicken shawarma saj','شاورما دجاج عربي (خبز صاج)',550)]),
 ('breakfast','Lebanese breakfast','فطور لبناني',[
 ('Foul medames','فول مدمّس',500),('Foul with tahini','فول مدمّس بالطحينة',550),('Hummus with tahini','حمص بالطحينة',500),('Hummus with basil & garlic','حمص بالحبق والثوم',550),('Spicy jalapeño hummus','حمص حار (هالابينو)',550),('Baba ghanouj','بابا غنوج',550),('Fatteh with yogurt','فتّة باللبن',750),('Fatteh with tahini','فتّة بالطحينة',700),('Balila with olive oil','بليلة بالزيت',500),('Msabbaha with tahini','مسبّحة (بليلة بالطحينة)',550),('Shanklish from Qobayat','شنكليش (القبيات)',550)]),
 ('burgers','Burgers','برغر',[
 ('Beef burger','برغر لحم',500),('Cheeseburger','تشيز برغر',550),('Chicken burger','برغر دجاج',500)]),
 ('platters','Platters','صحون',[
 ('Chicken shawarma platter','صحن شاورما دجاج',750),('Beef shawarma platter','صحن شاورما لحم',850),('Cauliflower platter','صحن قرنبيط',500),('Eggplant platter','صحن باذنجان',450),('Soujouk platter','صحن سجق',700),('Makanek platter','صحن مقانق',700),('Chicken liver platter','صحن قصبة دجاج',600),('Kafta platter','صحن كفتة',650),('Kebab platter','صحن كباب',600),('Mixed shawarma platter','صحن شاورما مشكّل',850),('Tawouk platter','صحن طاووق',700),('Mixed fried vegetables platter','صحن مقالي مشكّل',500),('Crispy chicken platter','صحن كريسبي دجاج',800)]),
 ('combos','Combos','وجبات كومبو',[
 ('Beef shawarma combo','شاورما لحم كومبو',750),('Chicken shawarma combo','شاورما دجاج كومبو',650),('Chicken burger combo','برغر دجاج كومبو',650),('Breakfast combo','فطور كومبو',1950),('Fajita combo','فاهيتا كومبو',700),('Chicken sub combo','تشيكن ساب كومبو',700),('Crispy chicken combo','كريسبي كومبو',700),('Philadelphia combo','فيلادلفيا كومبو',750),('Beef burger combo','برغر لحم كومبو',650),('Tawouk combo','طاووق كومبو',750),('Beef shawarma saj combo','شاورما لحم صاج كومبو',850),('Chicken shawarma saj combo','شاورما دجاج صاج كومبو',750)]),
 ('salads','Salads','سلطات',[
 ('Tabbouleh','تبولة',450),('Fattoush','فتوش',450),('Green salad','سلطة خضار',400)]),
 ('sides','Sides','طلبات جانبية',[
 ('French fries · small','بطاطا مقلية · صغير',250),('French fries · medium','بطاطا مقلية · وسط',350),('French fries · large','بطاطا مقلية · كبير',450),('Garlic sauce · small','علبة ثوم · صغير',80),('Garlic sauce · medium','علبة ثوم · وسط',100),('Garlic sauce · large','علبة ثوم · كبير',200),('Tarator · small','علبة طرطور · صغير',80),('Tarator · medium','علبة طرطور · وسط',100),('Tarator · large','علبة طرطور · كبير',200)]),
 ('drinks','Drinks','مشروبات',[
 ('Soft drink','مشروبات غازية',100),('Soft drink · returnable bottle','مشروبات غازية (شربها وردّها)',50),('Soft drink · jumbo','مشروبات غازية (جامبو)',150),('Ayran','لبن عيران',100),('Traditional ayran','لبن عيران بلدي',100),('Water · small','مياه (صغير)',30),('Water · large','مياه (كبير)',50),('Iced tea','شاي مثلّج',100),('Sparkling water','مياه غازية',100)]),
 ('desserts','Desserts','حلويات',[
 ('Rice pudding','رز بحليب',100),('Chocolate custard','كاسترد بالشوكولاتة',100),('Mhalabieh','مهلبيّة',150),('Meghli','مغلي',100)])
]

# Attach photos to named dishes. The shawarma wrap photos represent the
# two fillings, so they sit above the size and bread options.
menu_photos = {
 'Cheeseburger': 'cheeseburger',
 'Fajita': 'fajita',
 'Philadelphia': 'philadelphia',
 'Crispy chicken': 'crispy-chicken',
 'Foul medames': 'foul-mdammas',
 'Chicken shawarma platter': 'chicken-shawarma-platter',
 'Beef shawarma combo': 'beef-shawarma-combo',
 'Chicken shawarma combo': 'chicken-shawarma-combo',
 'Fajita combo': 'fajita-combo',
 'Philadelphia combo': 'philadelphia-combo',
 'Crispy chicken combo': 'crispy-chicken-combo',
}

shawarma_photos = (
 ('beef-shawarma', 'Beef shawarma', 'شاورما لحم'),
 ('chicken-shawarma', 'Chicken shawarma', 'شاورما دجاج'),
)

icon = {
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 12h14M12 5l7 7-7 7"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'wa':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M20.5 11.5a8.5 8.5 0 0 1-12.8 7.3L3 20l1.2-4.6A8.5 8.5 0 1 1 20.5 11.5Z"/><path d="M8 7c-2 3 3 8 6 8l2-2-3-1-1 1-2-2 1-1-1-3Z"/></svg>',
 'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="m7 3 3 5-2 2c1 3 3 5 6 6l2-2 5 3-1 4C10 22 2 14 3 4Z"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/></svg>'
}

for lang in ['en','ar']:
 ar=lang=='ar'
 def t(en,arabic): return arabic if ar else en
 def url(page='',other=False):
  l=('en' if ar else 'ar') if other else lang
  return ('/ar/' if l=='ar' else '/') + (page+'/' if page else '')
 name=t('Richard Zeinoun','ريشار زينون')
 nav=[('',t('Home','الرئيسية')),('menu',t('Menu','قائمة الطعام')),('about',t('About us','من نحن')),('contact',t('Contact us','تواصل معنا'))]
 loc=t('Dekwaneh, Metn','الدكوانة، المتن')
 address=t('Dekwaneh, Metn, Lebanon · Next to Falafel Zeinoun','الدكوانة، المتن، لبنان · بجانب فلافل زينون')
 hours=t('Tuesday–Sunday, 10 am–10 pm','من الثلاثاء إلى الأحد، ١٠ صباحاً–١٠ مساءً')
 closed=t('Monday: closed','الإثنين: مغلق')
 wa=WA+'?text='+('Hello%20Richard%20Zeinoun!%20I%20have%20a%20question.' if not ar else '%D9%85%D8%B1%D8%AD%D8%A8%D8%A7%D9%8B%D8%8C%20%D8%B9%D9%86%D8%AF%D9%8A%20%D8%B3%D8%A4%D8%A7%D9%84.')
 btn=lambda href,label,cls='primary',ico='arrow':f'<a class="button {cls}" href="{href}">{label}{icon[ico]}</a>'
 photo=f'<img src="/assets/zeinoun-meal.webp" width="1536" height="1024" alt="{t("Richard Zeinoun sesame sandwich with fries, pickles and sauces","سندويش ريشار زينون بالسمسم مع البطاطا والمخلل والصلصات")}" fetchpriority="high">'
 logo=f'<img src="/assets/logo.png" alt="{name}" width="1059" height="1480">'

 for page,label in nav:
  navhtml=''.join(f'<a href="{url(p)}" '+('aria-current="page"' if p==page else '')+f'>{l}</a>' for p,l in nav)
  header=f'''<a class="skip" href="#main">{t('Skip to content','انتقل إلى المحتوى')}</a>
  <div class="utility-bar"><div class="shell"><span>{t('DEKWANEH, METN · LEBANESE KITCHEN','الدكوانة، المتن · المطبخ اللبناني')}</span><a href="tel:+96181148802" dir="ltr">+961 81 148 802</a></div></div><header class="header"><div class="shell header-inner"><a class="brand" href="{url()}">{logo}<span><strong>{name}</strong><small>{t('LEBANESE KITCHEN','المطبخ اللبناني')}</small></span></a>
  <nav class="desktop-nav" aria-label="{t('Main navigation','التنقل الرئيسي')}">{navhtml}</nav>
  <div class="header-actions"><a class="language" href="{url(page,True)}" lang="{t('ar','en')}" aria-label="{t('Switch to Arabic','Switch to English')}">{t('العربية','EN')}</a><a class="header-wa" href="{wa}">{icon['wa']}<span>WhatsApp</span></a><button class="nav-toggle" aria-label="{t('Open menu','افتح القائمة')}" aria-expanded="false" aria-controls="mobile-nav"><span></span><span></span></button></div></div>
  <nav id="mobile-nav" class="mobile-nav" aria-label="{t('Mobile navigation','التنقل على الهاتف')}" hidden>{navhtml}</nav></header>'''
  footer=f'''<footer><div class="shell footer-top"><a class="brand footer-brand" href="{url()}">{logo}<span><strong>{name}</strong><small>{t('A little taste of Lebanon.','طعم لبنان، بكل بساطة.')}</small></span></a><div><p class="eyebrow">{t('COME SAY HELLO','أهلاً وسهلاً')}</p><p>{address}</p><a class="text-link" href="{MAP}" target="_blank" rel="noopener">{t('Get directions','كيف تصل إلينا')} {icon['arrow']}</a></div><div><p class="eyebrow">{t('KEEP IN TOUCH','خلّينا على تواصل')}</p><a href="tel:+96181148802" dir="ltr">+961 81 148 802</a><p>{hours}</p><p>{closed}</p></div></div><div class="shell footer-bottom"><span>© 2026 {name}</span><nav aria-label="{t('Footer navigation','روابط أسفل الصفحة')}">{navhtml}</nav></div></footer>
  <a class="floating-wa" href="{wa}" aria-label="{t('Contact Richard Zeinoun on WhatsApp','تواصل مع ريشار زينون عبر واتساب')}">{icon['wa']}</a>'''
  if page=='':
   content=render_home(t,url,btn,icon,photo,logo,wa,MAP,loc,address,hours,closed)
  elif page=='menu':
   chips=''.join(f'<button class="filter" data-category="{c[0]}" aria-pressed="false">{c[2] if ar else c[1]}</button>' for c in categories)
   groups=''
   for i,c in enumerate(categories):
    rows=[]
    for en,arabic,p in c[3]:
     photo_slug=menu_photos.get(en)
     thumbnail=(
      f'<img class="menu-item-photo" src="/assets/{photo_slug}.webp" width="120" height="90" alt="" loading="lazy" decoding="async">'
      if photo_slug else ''
     )
     rows.append(f'<li class="menu-item" data-search="{escape(en+" "+arabic,quote=True)}"><div class="menu-item-main">{thumbnail}<div><h3>{t(en,arabic)}</h3><span class="item-secondary" lang="{t("ar","en")}">{t(arabic,en)}</span></div></div><span class="price" dir="ltr">{p*1000:,}<small>LBP</small></span></li>')
    photo_strip=''
    if c[0]=='shawarma':
     figures=''.join(
      f'<figure data-search="{escape(en+" "+arabic,quote=True)}"><img src="/assets/{slug}.webp" width="320" height="240" alt="" loading="lazy" decoding="async"><figcaption>{t(en,arabic)}</figcaption></figure>'
      for slug,en,arabic in shawarma_photos
     )
     photo_strip=f'<div class="menu-photo-strip">{figures}</div>'
    groups+=f'<section class="menu-group" data-group="{c[0]}"><div class="menu-group-heading"><span class="row-number">{i+1:02d}</span><h2>{t(c[1],c[2])}</h2><span class="menu-group-sub">{t(c[2],c[1])}</span></div>{photo_strip}<ul class="menu-items">{"".join(rows)}</ul></section>'
   content=f'''<section class="shell page-heading menu-heading"><div><p class="eyebrow">{t('PICK YOUR NEXT BITE','اختار لقمتك الجايي')}</p><h1>{t('The <em>menu.</em>','قائمة <em>الطعام.</em>')}</h1><p>{t('From a Lebanese breakfast to your next shawarma fix.','من الفطور اللبناني للشاورما اللي عبالك فيها.')}</p></div><button class="text-link" id="open-menu">{t('View original menu','شوف صور القائمة')} {icon['arrow']}</button></section>
   <section class="shell menu-browser" aria-label="{t('Food menu','قائمة المأكولات')}"><div class="menu-toolbar"><label class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg><input id="menu-search" type="search" placeholder="{t('What are you craving?','شو عبالك تاكل؟')}" aria-label="{t('Search menu in English or Arabic','ابحث في القائمة بالعربية أو الإنجليزية')}"></label><p class="price-note">{t('Prices in Lebanese pounds (LBP).<br>Prices may change. Please contact us to confirm.','الأسعار بالليرة اللبنانية.<br>الأسعار قابلة للتغيير. تواصل معنا للتأكيد.')}</p></div><div class="menu-filters" role="group" aria-label="{t('Filter by category','اختر نوع الطعام')}"><button class="filter active" data-category="all" aria-pressed="true">{t('All','الكل')}</button>{chips}</div><p id="results-status" class="sr-only" aria-live="polite"></p><div id="menu-groups">{groups}</div><div id="no-results" hidden><h2>{t('Nothing on the menu by that name.','ما لقينا هالاسم بالقائمة.')}</h2><p>{t('Try another search or choose a different category.','جرّب كلمة تانية أو اختار قسم مختلف.')}</p><button class="button primary" id="reset-menu">{t('Show all dishes','عرض كل الأطباق')}</button></div></section>
   <section class="shell menu-question"><div><h2>{t('A question before you choose?','عندك سؤال قبل ما تختار؟')}</h2><p>{t('Ask us about a dish, its ingredients, or today’s availability.','اسألنا عن الأطباق، المكوّنات أو شو متوفّر اليوم.')}</p></div>{btn(wa,t('Chat on WhatsApp','احكينا على واتساب'),'primary','wa')}</section>
   <dialog id="menu-dialog" aria-label="{t('Original menu images','صور قائمة الطعام الأصلية')}"><div class="dialog-top"><h2>{t('Original menu','قائمة الطعام الأصلية')}</h2><button id="close-menu" aria-label="{t('Close original menu','إغلاق صور القائمة')}">×</button></div><p>{t('The supplied menu, in its original format.','قائمة الطعام المرفقة بصيغتها الأصلية.')}</p><a href="/assets/menu-1.png" target="_blank" rel="noopener"><img src="/assets/menu-1.png" width="1754" height="2481" alt="{t('Original menu page 1: sandwiches, shawarma and breakfast. Open full size.','القائمة الأصلية، الصفحة الأولى: سندويشات وشاورما وفطور. افتح بالحجم الكامل.')}"></a><a href="/assets/menu-2.png" target="_blank" rel="noopener"><img src="/assets/menu-2.png" width="1754" height="2481" alt="{t('Original menu page 2: burgers, platters, combos, salads, sides, drinks and desserts. Open full size.','القائمة الأصلية، الصفحة الثانية: برغر وصحون وكومبو وسلطات وطلبات جانبية ومشروبات وحلويات. افتح بالحجم الكامل.')}"></a></dialog>'''
  elif page=='about':
   content=render_about(t,url,btn,icon)
  else:
   content=f'''<section class="shell page-heading"><p class="eyebrow">{t('WE’D LOVE TO HEAR FROM YOU','منفرح بتواصلك معنا')}</p><h1>{t('Let’s <em>talk.</em>','خلّينا <em>نحكي.</em>')}</h1><p>{t('A question about the menu? Planning a visit? We’re a message away.','عندك سؤال عن القائمة؟ ناوي تمرق؟ احكينا ومنساعدك.')}</p></section><section class="shell contact-layout"><div class="contact-details"><article class="contact-row"><span class="contact-icon">{icon['wa']}</span><div><h2>{t('WhatsApp us','راسلنا على واتساب')}</h2><p>{t('Ask about the menu, ingredients or availability.','اسألنا عن القائمة، المكوّنات أو الأطباق المتوفّرة.')}</p><a class="text-link" href="{wa}">{t('Start a conversation','بلّش المحادثة')} {icon['arrow']}</a></div></article><article class="contact-row"><span class="contact-icon">{icon['phone']}</span><div><h2>{t('Give us a call','اتّصل فينا')}</h2><a class="phone-number" href="tel:+96181148802" dir="ltr">+961 81 148 802</a></div></article><article class="contact-row"><span class="contact-icon">{icon['clock']}</span><div><h2>{t('Opening hours','أوقات العمل')}</h2><p>{hours}</p><p class="muted">{closed}</p></div></article></div><aside class="location-card"><span class="location-top">{icon['pin']} {t('FIND US HERE','بتلاقينا هون')}</span><div class="location-word" aria-hidden="true">{t('Hello,<br>Dekwaneh.','أهلاً،<br>دكوانة.')}</div><h2>{name}</h2><p>{address}</p>{btn(MAP,t('Open in Google Maps','افتح الموقع على خرائط غوغل'),'cream','arrow')}<span class="location-coordinates">{t('DEKWANEH · METN · LEBANON','الدكوانة · المتن · لبنان')}</span></aside></section><section class="shell contact-bottom"><p>{t('Deciding what to eat?','بعدك عم تختار شو تاكل؟')}</p><a class="text-link" href="{url('menu')}">{t('Take a look at our menu','تصفّح قائمة الطعام')} {icon['arrow']}</a></section>'''
  title=t('Richard Zeinoun · Lebanese Kitchen in Dekwaneh','ريشار زينون · المطبخ اللبناني في الدكوانة') if page=='' else f'{label} | {name}'
  description=t('Discover Richard Zeinoun in Dekwaneh, Metn. Browse our Lebanese breakfast, shawarma, sandwiches and burgers, and contact us on WhatsApp.','اكتشف مطعم ريشار زينون في الدكوانة، المتن. تصفّح الفطور اللبناني والشاورما والسندويشات والبرغر وتواصل معنا عبر واتساب.')
  if page=='about':
   description=t('Meet Richard Zeinoun. Follow his story from Falafel Abou André to Abu Dhabi and Habibi’s in Vancouver, then home to his Lebanese restaurant in Dekwaneh.','تعرّفوا على ريشار زينون وقصّته من فلافل أبو أندريه لأبو ظبي ومطعم حبيبيز بفانكوفر، وصولاً لمطعمه بالدكوانة.')
  html=f'''<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><meta name="description" content="{description}"><meta name="theme-color" content="#8d2435"><link rel="canonical" href="{BASE+url(page)}"><link rel="alternate" hreflang="en" href="{BASE+('/'+page+'/' if page else '/')}"><link rel="alternate" hreflang="ar" href="{BASE+'/ar/'+(page+'/' if page else '')}"><meta property="og:title" content="{title}"><meta property="og:description" content="{description}"><meta property="og:image" content="{BASE}/assets/zeinoun-share-logo.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{t('Richard Zeinoun logo', 'شعار ريشار زينون')}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/assets/zeinoun-share-logo.jpg"><meta name="twitter:image:alt" content="{t('Richard Zeinoun logo', 'شعار ريشار زينون')}"><meta property="og:type" content="website"><link rel="icon" href="/assets/logo.png"><link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/theme.css"><script src="/app.js" defer></script></head><body data-page="{page or 'home'}">{header}<main id="main">{content}</main>{footer}</body></html>'''
  dest=DIST/url(page).strip('/')
  dest.mkdir(parents=True,exist_ok=True)
  (dest/'index.html').write_text(html)

(DIST/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
urls=[BASE+('/ar/' if l=='ar' else '/')+(p+'/' if p else '') for l in ['en','ar'] for p in ['','menu','about','contact']]
(DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
print(f'Built 8 pages, {sum(len(c[3]) for c in categories)} menu items per language.')
