from media_sections import render_burger_details, render_kitchen_clips

def render_home(t, url, btn, icon, photo, logo, wa, maps, loc, address, hours, closed):
    cards = [
        ('shawarma', 'beef-shawarma', t('Shawarma', 'شاورما'),
         t('Chicken or beef. Small, large, or wrapped in saj.', 'دجاج أو لحم. صغير، كبير، أو بخبز الصاج.'),
         t('Beef shawarma wrap', 'سندويش شاورما لحم'), t('FROM 400,000 LBP', 'ابتداءً من ٤٠٠٬٠٠٠ ل.ل.')),
        ('combos', 'crispy-chicken-combo', t('Combos', 'وجبات كومبو'),
         t('Shawarma, crispy chicken, fajita, Philadelphia and more.', 'شاورما، كريسبي، فاهيتا، فيلادلفيا وأكتر.'),
         t('Crispy chicken combo with fries and a drink', 'كومبو كريسبي مع بطاطا ومشروب'), t('EXPLORE COMBOS', 'اكتشف وجبات الكومبو')),
        ('sandwiches', 'philadelphia', t('Sandwiches', 'سندويشات'),
         t('From kafta and tawouk to fajita and Philadelphia.', 'من الكفتة والطاووق، للفاهيتا والفيلادلفيا.'),
         t('Philadelphia sandwich on sesame bread', 'سندويش فيلادلفيا بخبز السمسم'), t('EXPLORE THE LINE-UP', 'اكتشف كل الخيارات')),
    ]
    cards_html = ''
    for num, (category, slug, title, desc, alt, label) in enumerate(cards, start=1):
        cards_html += f'''<a class="food-card" href="{url('menu')}?category={category}">
            <div class="food-card-image"><img src="/assets/{slug}.webp" width="400" height="300" alt="{alt}" loading="lazy" decoding="async"><span class="food-card-arrow">{icon['arrow']}</span></div>
            <div class="food-card-copy"><p class="eyebrow">{num:02d} / {label}</p><h3>{title}</h3><p>{desc}</p></div>
        </a>'''

    faq_items=[
        (t('Where can I find you?','وين موقعكم؟'),t('We’re in Dekwaneh, Metn, next to Falafel Zeinoun. Use the directions link to open our exact location in Google Maps.','بتلاقينا بالدكوانة، المتن، بجانب فلافل زينون. اكبس على رابط الاتجاهات لتفتح موقعنا على خرائط غوغل.'),f'<a class="text-link" href="{maps}" target="_blank" rel="noopener">{t("Get directions","كيف تصل إلينا")} {icon["arrow"]}</a>'),
        (t('What are your opening hours?','شو أوقات العمل؟'),f'{hours}. {closed}.',''),
        (t('Can I order through the website?','فيني اطلب من الموقع؟'),t('For now, you can browse our menu here and contact the restaurant on WhatsApp. Online ordering is not available on the website yet.','حالياً فيك تتصفّح القائمة هون وتتواصل مع المطعم عبر واتساب. الطلب أونلاين من الموقع مش متوفّر بعد.'),f'<a class="text-link" href="{wa}">{t("Talk to us on WhatsApp","احكينا على واتساب")} {icon["wa"]}</a>'),
        (t('Can I ask about ingredients or allergies?','فيني اسأل عن المكوّنات أو الحساسية؟'),t('Of course. Contact us before choosing your meal so the restaurant can help with ingredients and any dietary questions.','أكيد. تواصل معنا قبل ما تختار أكلك لنساعـدك بمعلومات عن المكوّنات وأي استفسار عن نظامك الغذائي.'),''),
        (t('Are these the current menu prices?','هيدي أسعار القائمة الحالية؟'),t('The prices shown are from our supplied menu and may change. Please contact the restaurant to confirm prices and availability.','الأسعار المعروضة من قائمة الطعام المرفقة وممكن تتغيّر. تواصل مع المطعم لتتأكّد من الأسعار والأصناف المتوفّرة.'),'')
    ]
    faq=''.join(f'<details><summary>{q}<span aria-hidden="true">+</span></summary><div class="faq-answer"><p>{a}</p>{link}</div></details>' for q,a,link in faq_items)
    facts=[
        (t('10 AM → 10 PM','١٠ صباحاً ← ١٠ مساءً'),t('Monday to Saturday. Sundays are for family.','من الإثنين للسبت. والأحد للعائلة.')),
        (t('LEBANESE AT HEART','النكهة لبنانية'),t('Breakfast, shawarma, sandwiches, and more.','فطور، شاورما، سندويشات وأكتر.')),
        (t('RIGHT IN DEKWANEH','بقلب الدكوانة'),t('Find us next to Falafel Zeinoun.','بتلاقينا بجانب فلافل زينون.'))
    ]
    facts_html=''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a,b in facts)

    return f'''
    <section class="bold-hero"><div class="shell bold-hero-inner"><div class="bold-hero-copy"><p class="hero-kicker"><span></span>{t('YOUR DEKWANEH FOOD FIX','لقمتك الطيّبة بالدكوانة')}</p><h1>{t('BIG BITES.<br><em>LEBANESE</em><br>SOUL.','لقمة بتشبّع.<br><em>نكهة لبنانية.</em><br>من القلب.')}</h1><p>{t('Shawarma cravings. Loaded sandwiches. Lebanese mornings. There’s a whole lot to love at Richard Zeinoun.','شاورما عالذوق، سندويشات بتشبّع وفطور لبناني. عند ريشار زينون، في كتير أكلات رح تحبّها.')}</p><div class="button-group">{btn(url('menu'),t('CHECK OUT THE MENU','شوف قائمة الطعام'),'primary')}{btn(wa,t('WHATSAPP US','احكينا على واتساب'),'outline','wa')}</div></div><div class="bold-hero-visual"><span class="hero-wordmark" aria-hidden="true">ZEINOUN</span><img class="meal-cutout" src="/assets/meal-cutout.webp" width="1536" height="1024" alt="{t('Richard Zeinoun sesame sandwich, golden fries, pickles and sauces','سندويش ريشار زينون بالسمسم مع البطاطا والمخلل والصلصات')}" fetchpriority="high"><span class="hero-food-label">{t('THE REAL DEAL. YOUR NEXT BITE.','اللقمة الطيّبة. ناطرتك.')}<b aria-hidden="true">✳</b></span></div></div><div class="shell hero-facts">{facts_html}</div></section>

    <div class="new-ticker" aria-hidden="true"><div><span>{t('SHAWARMA','شاورما')}</span><b>✳</b><span>{t('SANDWICHES','سندويشات')}</span><b>✳</b><span>{t('BURGERS','برغر')}</span><b>✳</b><span>{t('LEBANESE BREAKFAST','فطور لبناني')}</span><b>✳</b><span>{t('BIG APPETITE ENERGY','تعال جوعان')}</span><b>✳</b></div></div>

    <section class="shell cravings-section" id="cravings"><div class="block-heading"><div><p class="eyebrow">{t('THE MENU LINE-UP','تعرّف على القائمة')}</p><h2>{t('FOLLOW YOUR<br><em>CRAVINGS.</em>','شو عبالك؟<br><em>عنا لقمتك.</em>')}</h2></div><div><p>{t('A little something for every appetite. Start here, then make your way through the full menu.','لكل جوع، في لقمة. بلّش من هون واكتشف كل الأصناف بقائمة الطعام.')}</p><a class="text-link" href="{url('menu')}">{t('VIEW ALL DISHES','شوف كل الأطباق')} {icon['arrow']}</a></div></div><div class="food-grid">{cards_html}</div><p class="section-fineprint">{t('Menu prices may change. Contact us for current prices and availability.','أسعار القائمة قابلة للتغيير. تواصل معنا لتأكيد الأسعار والأصناف المتوفّرة.')}</p></section>

    <section class="home-story">
        <div class="shell home-story-inner">
            <div class="home-story-logo">{logo}<span>{t('RICHARD ZEINOUN','ريشار زينون')}</span></div>
            <div>
                <p class="eyebrow">{t('OUR STORY','قصّتنا')}</p>
                <h2>{t('HIS NAME.<br><em>YOUR LOCAL SPOT.</em>','اسمه عالمحل.<br><em>ومطرحك عالسفرة.</em>')}</h2>
                <p>{t(
                    'At 13, Richard Zeinoun helped out at Falafel Abou André after school. Today, he welcomes you to the restaurant that bears his name in Dekwaneh.',
                    'بعمر الـ١٣، بلّش ريشار زينون يساعد بفلافل أبو أندريه بعد المدرسة. اليوم، بينطركن بمطعمه اللي بيحمل اسمه بالدكوانة.'
                )}</p>
                {btn(url('about'), t('Read Our Story', 'اقرأوا قصّتنا'))}
            </div>
        </div>
    </section>

    {render_burger_details(t, url, btn)}

    {render_kitchen_clips(t)}

    <section class="morning-section"><div class="shell morning-inner"><div class="morning-copy"><p class="eyebrow">{t('NOT JUST A LUNCH THING','مش بس للغدا')}</p><h2>{t('GOOD<br>MORNING.<br><em>GREAT BREAKFAST.</em>','صباح الخير.<br>والفطور<br><em>أطيب بكتير.</em>')}</h2><p>{t('Hummus. Foul. Fatteh. The Lebanese breakfast table has a place here too.','حمص، فول وفتة. الفطور اللبناني إلو محلّه عنا كمان.')}</p><a class="text-link" href="{url('menu')}?category=breakfast">{t('EXPLORE BREAKFAST','اكتشف الفطور')} {icon['arrow']}</a></div><figure class="breakfast-photo"><img src="/assets/foul-mdammas.webp" width="640" height="480" alt="{t('Foul mdammas surrounded by six small plates of vegetables, olives, and pickles','طبق فول مدمّس وحوله ست صحون صغيرة من الخضرة والزيتون والمخلّل')}" loading="lazy" decoding="async"><figcaption>{t('Foul mdammas', 'فول مدمّس')}</figcaption></figure></div></section>

    <section class="shell home-visit" id="visit"><div class="visit-title"><p class="eyebrow">{t('YOUR NEXT STOP','محطّتك الجايي')}</p><h2>{t('ALL ROADS LEAD<br>TO <em>DEKWANEH.</em>','ناطرينك<br><em>بالدكوانة.</em>')}</h2><p>{t('Come with an appetite. You’ll find us next to Falafel Zeinoun.','تعال جوعان. بتلاقينا بجانب فلافل زينون.')}</p><div class="button-group">{btn(maps,t('GET DIRECTIONS','كيف تصل إلينا'),'primary','pin')}{btn(wa,t('SAY HELLO','احكينا'),'outline','wa')}</div></div><div class="visit-info"><div class="visit-info-title">{icon['pin']}<h3>{t('DEKWANEH, METN','الدكوانة، المتن')}</h3></div><p>{address}</p><div class="visit-schedule"><span>{t('MONDAY — SATURDAY','الإثنين — السبت')}</span><strong>{t('10 AM — 10 PM','١٠ صباحاً — ١٠ مساءً')}</strong><span>{t('SUNDAY','الأحد')}</span><strong>{t('Closed · family day','مغلق · يوم العائلة')}</strong></div><a class="visit-phone" href="tel:+96181148802" dir="ltr">+961 81 148 802 {icon['phone']}</a></div></section>

    <section class="faq-section" id="faqs"><div class="shell faq-layout"><div><p class="eyebrow">{t('BEFORE YOU DROP BY','قبل ما تمرق')}</p><h2>{t('GOOD<br><em>QUESTIONS.</em>','أسئلة<br><em>وأجوبة.</em>')}</h2><p>{t('A few things you might want to know. Still curious? Talk to us.','شغلات ممكن تحب تعرفها. عندك سؤال تاني؟ احكينا.')}</p><a class="text-link" href="{wa}">{t('ASK US ON WHATSAPP','اسألنا على واتساب')} {icon['wa']}</a></div><div class="faq-list">{faq}</div></div></section>

    <section class="last-call"><div class="shell"><span aria-hidden="true">✳</span><h2>{t('HUNGRY YET?','جعت؟')}</h2>{btn(url('menu'),t('YOU KNOW WHAT TO DO','صار وقت تختار'),'cream')}</div></section>
    '''
