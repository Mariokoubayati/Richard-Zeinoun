def render_burger_details(t, url, btn):
    layers = [
        (17, t('Sesame top bun', 'خبز السمسم العلوي'),
         t('A golden bun topped with sesame seeds.', 'خبز ذهبي مرشوش بالسمسم.')),
        (35, t('Melted cheese', 'جبنة ذايبة'),
         t('A creamy layer that melts over the beef.', 'طبقة كريمية بتدوب فوق اللحمة.')),
        (47, t('Beef patty', 'قطعة برغر لحم'),
         t('Seared beef at the center of the burger.', 'لحمة محمّرة بقلب البرغر.')),
        (58, t('Tomato slices', 'شرحات بندورة'),
         t('Juicy slices brighten each bite.', 'شرحات عصيرية بتعطي كل لقمة نكهة منعشة.')),
        (70, t('Crisp lettuce', 'خس مقرمش'),
         t('A cool, crisp layer under the tomato.', 'طبقة خس باردة ومقرمشة تحت البندورة.')),
        (84, t('Toasted bottom bun', 'الخبز السفلي المحمّص'),
         t('A toasted base that holds the layers together.', 'خبز محمّص بيحمل كل الطبقات.')),
    ]
    markers = []
    callouts = []
    for index, (position, title, detail) in enumerate(layers, 1):
        markers.append(f'<span class="burger-marker" style="--layer-position:{position}%">{index}</span>')
        callouts.append(f'''<li class="burger-layer" style="--layer-position:{position}%">
            <h3><span class="burger-layer-number" aria-hidden="true">{index}</span>{title}</h3>
            <p>{detail}</p>
        </li>''')

    return f'''<section class="bite-section" id="burger-details" aria-labelledby="burger-details-title">
        <div class="shell">
            <div class="bite-title">
                <p class="eyebrow">{t('THE ZEINOUN CHEESEBURGER', 'تشيز برغر زينون')}</p>
                <h2 id="burger-details-title">{t('EVERY BITE.<br><em>ALL THE DETAILS.</em>', 'كل لقمة.<br><em>بتفاصيلها الحلوة.</em>')}</h2>
            </div>
            <div class="burger-diagram">
                <div class="burger-visual">
                    <img src="/assets/cheeseburger-layers.webp" width="1086" height="1448" alt="{t('The six layers of the Zeinoun cheeseburger, shown from top to bottom', 'طبقات تشيز برغر زينون الستّ من الأعلى للأسفل')}" loading="lazy" decoding="async">
                    <div aria-hidden="true">{''.join(markers)}</div>
                </div>
                <ol class="burger-layers">{''.join(callouts)}</ol>
            </div>
            <div class="bite-bottom">{btn(url('menu') + '?category=burgers', t('SEE THE BURGER MENU', 'شوف قائمة البرغر'), 'cream')}</div>
        </div>
    </section>'''


def render_kitchen_clips(t):
    clips = [
        ('shawarma-slicing', 'shawarma-slicing-hd', 720, 1280, '01', t('ON THE ROTISSERIE', 'عالسيخ'), t('Shawarma being sliced in the restaurant kitchen.', 'تقطيع الشاورما في مطبخ المطعم.')),
        ('griddle-cooking', 'griddle-cooking', 464, 832, '02', t('ON THE GRIDDLE', 'عالصاج'), t('Meat, peppers and onions coming together on the griddle.', 'لحم وفليفلة وبصل عم يتحضّروا عالصاج.')),
        ('sandwich-cut', 'sandwich-cut', 464, 832, '03', t('THE FINAL CUT', 'آخر لمسة'), t('A sesame sandwich cut in half on our branded paper.', 'تقطيع سندويش بالسمسم على ورق المطعم.')),
    ]
    films = ''
    for slug, asset, width, height, num, title, description in clips:
        films += f'''<figure class="kitchen-film"><div class="film-screen"><video id="{slug}" controls playsinline muted loop preload="none" poster="/assets/{asset}-poster.webp" width="{width}" height="{height}" aria-label="{description}"><source src="/assets/{asset}.mp4" type="video/mp4"><a href="/assets/{asset}.mp4">{t('Watch the kitchen clip', 'شاهد الفيديو')}</a></video></div><figcaption><div><span class="film-number">{num}</span><h3>{title}</h3></div><button class="film-toggle" data-film-toggle="{slug}" data-play-label="{t('Play clip', 'شاهد الفيديو')}" data-pause-label="{t('Pause clip', 'أوقف الفيديو')}" aria-controls="{slug}">{t('Play clip', 'شاهد الفيديو')}</button></figcaption><p>{description}</p></figure>'''
    return f'''<section class="shell kitchen-section" id="kitchen"><div class="block-heading"><div><p class="eyebrow">{t('A FEW MOMENTS FROM OUR KITCHEN', 'لحظات من مطبخنا')}</p><h2>{t('SEE IT<br><em>COME TOGETHER.</em>', 'شوف اللقمة<br><em>كيف بتحضّر.</em>')}</h2></div><div><p>{t('The rotisserie, the griddle, the finishing touch. Take a closer look behind the counter at Richard Zeinoun.', 'من سيخ الشاورما للصاج وآخر لمسة. قرّب وشوف شو بيصير ورا الكونتوار عند ريشار زينون.')}</p></div></div><div class="kitchen-films">{films}</div></section>'''


def render_story_gallery(t):
    return f'''<section class="shell story-gallery" aria-labelledby="story-gallery-title">
        <div class="story-gallery-copy">
            <h2 id="story-gallery-title">{t('PHOTOS FROM THE FAMILY.<br><em>CLIPPINGS FROM VANCOUVER.</em>', 'صور من العيلة.<br><em>وقصاصات من فانكوفر.</em>')}</h2>
            <p>{t(
                'Framed photos and newspaper clippings trace Richard’s story from Lebanon to Vancouver.',
                'صور مؤطّرة وقصاصات صحف تروي حكاية ريشـار من لبنان إلى فانكوفر.'
            )}</p>
        </div>
        <div class="story-gallery-images">
            <figure>
                <img src="/assets/restaurant-memory-wall.jpg" width="1400" height="1050" alt="{t('Framed family photographs and newspaper clippings on the restaurant’s marble wall', 'صور عائلية وقصاصات صحف مؤطّرة على جدار المطعم الرخامي')}" loading="lazy" decoding="async">
                <figcaption>{t('Photos and clippings from the restaurant wall', 'صور وقصاصات من جدار المطعم')}</figcaption>
            </figure>
            <figure class="story-gallery-clipping">
                <img src="/assets/habibis-newspaper-clipping.jpg" width="354" height="450" alt="{t('Framed newspaper feature on Habibi’s with the headline Lebanese home cooking good and cheap', 'مقال صحفي مؤطّر عن مطعم حبيبيز بعنوان طبخ لبناني منزلي طيّب وبسعر معقول')}" loading="lazy" decoding="async">
                <figcaption>{t('Habibi’s in the Vancouver press', 'مطعم حبيبيز في صحافة فانكوفر')}</figcaption>
            </figure>
        </div>
    </section>'''
