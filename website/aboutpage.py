from media_sections import render_story_gallery


def render_about(t, url, btn, icon):
    milestones = [
        (
            t('AGE 19 · ABU DHABI', 'بعمر الـ١٩ · أبو ظبي'),
            t('Running a restaurant at 19', 'مدير مطعم بعمر الـ١٩'),
            t(
                'At Al Tarboush, Richard managed a team of around 30 people. He was the youngest one there.',
                'بمطعم الطربوش، ريشار كان يدير فريق من حوالي ٣٠ شخص، وكان أصغر واحد فيهن.',
            ),
        ),
        (
            t('BACK IN LEBANON', 'رجعة ع لبنان'),
            t('Falafel Zeinoun becomes a family business', 'فلافل زينون، شغل العيلة'),
            t(
                'Richard opened Falafel Zeinoun with his parents and brother. When he moved to Canada in 1993, his family kept the shop going.',
                'فتح ريشار فلافل زينون مع بيّه وإمّه وخيّه. ولمّا سافر ع كندا سنة ١٩٩٣، العيلة كمّلت بالمحلّ.',
            ),
        ),
        (
            t('CANADA · FROM 1993', 'كندا · من ١٩٩٣'),
            t('From washing dishes to opening Habibi’s', 'من جلي الصحون لافتتاح «حبيبيز»'),
            t(
                'Richard delivered newspapers and washed dishes before working his way back into restaurant management. He went on to open Habibi’s, a vegetarian Lebanese restaurant in Vancouver. He brought plates and coffee pots from Lebanon, and his hummus eventually made it onto grocery shelves after customers began asking local stores for it.',
                'بكندا، بلّش ريشار يوزّع جرايد ويجلي صحون، لحدّ ما رجع يشتغل بإدارة المطاعم. بعدها فتح «حبيبيز»، مطعم لبناني نباتي بفانكوفر، وجاب معه صحون وركاوي قهوة من لبنان. ولمّا بلّش الزباين يسألوا عن حمّصه بالسوبرماركت، وصل الحمّص من مطبخ المطعم لرفوف المحلّات.',
            ),
        ),
        (
            t('SEPTEMBER 2026 · DEKWANEH', 'أيلول ٢٠٢٦ · الدكوانة'),
            t('A new place with his name on the door', 'محلّ جديد باسمه'),
            t(
                'Richard returned to Lebanon and opened his own restaurant in Dekwaneh, next door to Falafel Zeinoun. The new kitchen serves Lebanese breakfast, shawarma, sandwiches and burgers.',
                'رجع ريشار ع لبنان وفتح مطعم باسمه بالدكوانة، حدّ فلافل زينون. بالمطعم الجديد، في فطور لبناني وشاورما وسندويشات وبرغر.',
            ),
        ),
    ]
    chapters = ''.join(
        f'''<li>
            <p class="eyebrow">{place}</p>
            <h3>{heading}</h3>
            <p>{description}</p>
        </li>'''
        for place, heading, description in milestones
    )

    return f'''<section class="about-hero">
        <img class="about-hero-photo" src="/assets/chicken-shawarma.webp" width="1000" height="749" alt="" fetchpriority="high" decoding="async">
        <div class="shell about-hero-inner">
            <div class="about-hero-copy">
                <p class="eyebrow">{t('OUR STORY', 'قصّتنا')}</p>
                <h1>{t('IT STARTED<br><em>AFTER SCHOOL.</em>', 'القصّة بلّشت<br><em>بعد المدرسة.</em>')}</h1>
                <p>{t(
                    'Before Richard Zeinoun put his name on a restaurant in Dekwaneh, he learned the trade in a falafel shop, managed a restaurant in Abu Dhabi, and opened a Lebanese restaurant in Vancouver.',
                    'قبل ما يفتح ريشار زينون مطعم باسمه بالدكوانة، تعلّم الشغل بمحلّ فلافل، وأدار مطعم بأبو ظبي، وفتح مطعم لبناني بفانكوفر.',
                )}</p>
                <a class="text-link" href="#our-journey">{t('FOLLOW HIS STORY', 'تابعوا قصّته')} {icon['arrow']}</a>
            </div>
        </div>
    </section>
    <section class="shell about-founder">
        <figure class="about-portrait">
            <img src="/assets/richard-zeinoun-portrait.jpg" width="1000" height="1000" alt="{t('Portrait of Richard Zeinoun', 'صورة شخصية لريشـار زينون')}" loading="lazy" decoding="async">
            <figcaption>{t('Richard Zeinoun', 'ريشـار زينون')}</figcaption>
        </figure>
        <div class="about-editorial">
            <h2>{t('MEET RICHARD ZEINOUN.', 'تعرّفوا على ريشار زينون.')}</h2>
            <p>{t(
                'Richard was 13 when he started helping at Falafel Abou André. For about three years, he went in after class and learned the work a little at a time. His father knew that kitchen too. Richard remembers him coming in early to make the falafel mix and tarator before reporting for army duty.',
                'كان عمر ريشار ١٣ سنة لمّا بلّش يساعد بفلافل أبو أندريه. حوالي ثلاث سنين، كان يروح عالمحلّ بعد المدرسة ويتعلّم الشغل شوي شوي. وبيّه كان بيعرف هالمطبخ كمان. بيتذكّر كيف كان يجي بكّير يحضّر خلطة الفلافل والطرطور قبل ما يروح ع خدمته بالجيش.',
            )}</p>
        </div>
    </section>
    <section class="about-milestones" id="our-journey" aria-labelledby="about-journey-title">
        <div class="shell about-milestones-inner">
            <h2 id="about-journey-title">{t('FROM ONE KITCHEN<br><em>TO THE NEXT.</em>', 'من مطبخ<br><em>لمطبخ.</em>')}</h2>
            <ol class="about-chapters" role="list">{chapters}</ol>
        </div>
    </section>
    {render_story_gallery(t)}
    <section class="shell about-table">
        <img src="/assets/foul-mdammas.webp" width="1000" height="750" alt="{t('Foul mdammas with vegetables, olives and pickles', 'فول مدمّس مع خضرة وزيتون ومخلّل')}" loading="lazy" decoding="async">
        <div class="about-editorial">
            <h2>{t('COME EAT WITH US.', 'تفضّلوا ع سفرتنا.')}</h2>
            <p>{t(
                'Start the morning with foul mdammas, hummus or fatteh. Come back for a shawarma sandwich or bring friends for lunch. You’ll find us in Dekwaneh, next to Falafel Zeinoun.',
                'بلّشوا نهاركن بفول مدمّس أو حمّص أو فتّة. ومرقوا عالغدا لسندويشة شاورما أو لقمة مع أصحابكن. بتلاقونا بالدكوانة، حدّ فلافل زينون.',
            )}</p>
            <div class="button-group">
                {btn(url('menu'), t('VIEW THE MENU', 'شوفوا قائمة الطعام'))}
                {btn(url('contact'), t('PLAN YOUR VISIT', 'تفضّلوا لعنا'), 'outline', 'pin')}
            </div>
        </div>
    </section>'''
