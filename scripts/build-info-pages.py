#!/usr/bin/env python3
"""Generate the bilingual About / Contact / policy pages.

Run from the repository root:  python3 scripts/build-info-pages.py
Each page is written to <slug>/index.html so it is served at /<slug>/.
Edit the PAGES content below, then re-run the script and commit the output.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://alafandichicken.com"
UPDATED_EN = "28 November 2026"
UPDATED_AR = "28 نوفمبر 2026"
ASSET_V = "20261128a"
EMAIL = "info@alafandichicken.com"
INSTAGRAM = "https://www.instagram.com/alafandi_chicken.uae"

# Same branch data as app.js (names, phones, map links).
BRANCHES = [
    dict(ar="دبي - الجداف", en="Dubai - Al Jaddaf", soon=True, phone="971528666619", display="052 866 6619",
         map="https://maps.app.goo.gl/TgLsfQvtVpJHdTkt8?g_st=ic"),
    dict(ar="الشارقة - المجاز", en="Sharjah - Al Majaz", phone="971555570560", display="055 557 0560",
         map="https://maps.app.goo.gl/uVXgZeUQVsB3db3t8?g_st=ic"),
    dict(ar="الشارقة - التعاون", en="Sharjah - Al Taawun", phone="971564087870", display="056 408 7870",
         map="https://maps.google.com/?q=25.309641,55.372841"),
    dict(ar="عجمان - مرسى عجمان", en="Ajman - Marsa Ajman", phone="971564088288", display="056 408 8288",
         map="https://maps.google.com/?q=25.421204,55.443203"),
    dict(ar="عجمان - الراشدية", en="Ajman - Al Rashidiya", phone="971554505712", display="055 450 5712",
         map="https://maps.app.goo.gl/QiVmUfQxMzwx8WG16?g_st=awb"),
]

HOURS_EN = "Daily, 2:00 PM – 12:00 AM (midnight)"
HOURS_AR = "يومياً، 2:00 م – 12:00 منتصف الليل"

FEE_TABLE_EN = """<table class="fee-table"><thead><tr><th>Distance from the branch</th><th>Delivery fee</th></tr></thead>
<tbody><tr><td>Up to 5 km</td><td>AED 5</td></tr><tr><td>More than 5 km up to 10 km</td><td>AED 10</td></tr><tr><td>More than 10 km</td><td>AED 15</td></tr></tbody></table>"""
FEE_TABLE_AR = """<table class="fee-table"><thead><tr><th>المسافة من الفرع</th><th>رسوم التوصيل</th></tr></thead>
<tbody><tr><td>حتى 5 كم</td><td>5 درهم</td></tr><tr><td>أكثر من 5 إلى 10 كم</td><td>10 درهم</td></tr><tr><td>أكثر من 10 كم</td><td>15 درهم</td></tr></tbody></table>"""


def branch_cards(lang):
    out = []
    for b in BRANCHES:
        name = b[lang]
        if b.get("soon"):
            status = '<span class="soon">%s</span>' % ("COMING SOON" if lang == "en" else "قريباً الافتتاح")
            links = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (b["map"], "Location ↗" if lang == "en" else "الموقع ↗")
            out.append('<div class="contact-card"><h3>%s</h3><p>%s</p><div class="links">%s</div></div>' % (name, status, links))
            continue
        hours = HOURS_EN if lang == "en" else HOURS_AR
        links = "".join([
            '<a href="tel:+%s" dir="ltr">%s</a>' % (b["phone"], "Call" if lang == "en" else "اتصال"),
            '<a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp</a>' % b["phone"],
            '<a href="%s" target="_blank" rel="noopener">%s</a>' % (b["map"], "Location ↗" if lang == "en" else "الموقع ↗"),
        ])
        out.append('<div class="contact-card"><h3>%s</h3><p dir="ltr" style="text-align:start">%s</p><p>%s</p><div class="links">%s</div></div>'
                   % (name, b["display"], hours, links))
    return '<div class="contact-grid">%s</div>' % "".join(out)


PAGES = [
    dict(
        slug="about-us", en_title="About Us", ar_title="من نحن",
        en_desc="Al Afandi Chicken serves broasted chicken, grills, burgers and wraps across Dubai, Sharjah and Ajman.",
        ar_desc="الأفندي تشيكن يقدم البروستد والمشاوي والبرجر والراب في دبي والشارقة وعجمان.",
        en=f"""
<p class="lead">Al Afandi Chicken is a family-favourite restaurant serving crispy broasted chicken, charcoal-style grills, burgers, wraps and seafood, made fresh to order every day.</p>
<h2>Our story</h2>
<p>We started with one simple idea: chicken you can hear crunch and a taste that brings you back. Every meal is prepared in our branch kitchens using our own marinades, our signature garlic cream and the Al Afandi secret sauce, and is served with generous sides — fries, bread, coleslaw, hummus and pickles.</p>
<h2>Where to find us</h2>
<p>We serve customers from branches in Sharjah (Al Majaz and Al Taawun) and Ajman (Marsa Ajman and Al Rashidiya), and our Dubai branch in Al Jaddaf is opening soon. Order for delivery, takeaway or dine-in — your order goes directly to the branch you choose.</p>
<h2>What we stand for</h2>
<div class="values">
<div><b>Fresh every day</b>Meals are cooked to order, never pre-packed.</div>
<div><b>Complete meals</b>Clear AED prices with sides already included.</div>
<div><b>Fast &amp; simple</b>Order online in a few taps and send it straight to the branch.</div>
<div><b>Clean kitchens</b>We follow UAE municipality food-safety and hygiene requirements.</div>
</div>
<h2>Get in touch</h2>
<p>Questions, feedback or large orders for events? Visit our <a href="/contact-us/">Contact Us</a> page or email <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
        ar=f"""
<p class="lead">الأفندي تشيكن مطعم تحبه العائلات، يقدم البروستد المقرمش والمشاوي والبرجر والراب والمأكولات البحرية، تُحضّر طازجة عند الطلب كل يوم.</p>
<h2>قصتنا</h2>
<p>بدأنا بفكرة بسيطة: دجاج تسمع قرمشته وطعم يرجعك له. كل وجبة تُحضّر في مطابخ فروعنا بتتبيلاتنا الخاصة وكريم التوم المميز وصوص الأفندي السري، وتُقدّم مع إضافات سخية — بطاطا، خبز، كولسلو، حمص ومخلل.</p>
<h2>أين تجدنا</h2>
<p>نخدم عملاءنا من فروعنا في الشارقة (المجاز والتعاون) وعجمان (مرسى عجمان والراشدية)، وفرعنا في دبي - الجداف قريباً الافتتاح. اطلب توصيل أو استلام أو داخل المطعم — طلبك يصل مباشرة إلى الفرع الذي تختاره.</p>
<h2>ما نؤمن به</h2>
<div class="values">
<div><b>طازج كل يوم</b>الوجبات تُطبخ عند الطلب، وليست مُعلّبة مسبقاً.</div>
<div><b>وجبات كاملة</b>أسعار واضحة بالدرهم والإضافات مشمولة.</div>
<div><b>سريع وسهل</b>اطلب أونلاين بخطوات بسيطة وأرسله مباشرة إلى الفرع.</div>
<div><b>مطابخ نظيفة</b>نلتزم بمتطلبات سلامة الغذاء والنظافة الصادرة عن البلديات في الإمارات.</div>
</div>
<h2>تواصل معنا</h2>
<p>لديك سؤال أو ملاحظة أو طلب كبير لمناسبة؟ زر صفحة <a href="/contact-us/">اتصل بنا</a> أو راسلنا على <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
    ),
    dict(
        slug="contact-us", en_title="Contact Us", ar_title="اتصل بنا",
        en_desc="Contact Al Afandi Chicken: branch phone numbers, WhatsApp, locations, opening hours and email.",
        ar_desc="تواصل مع الأفندي تشيكن: أرقام الفروع، واتساب، المواقع، ساعات العمل والبريد الإلكتروني.",
        en=f"""
<p class="lead">We would love to hear from you. For orders and order questions, contact your branch directly by phone or WhatsApp. For everything else, email us.</p>
<h2>Email</h2>
<p><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a> — we aim to reply within one business day.</p>
<h2>Branches</h2>
{branch_cards("en")}
<h2>Opening hours</h2>
<p>{HOURS_EN}. Hours may change on public holidays and during Ramadan; your branch will confirm.</p>
<h2>Social media</h2>
<p>Instagram: <a href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">@alafandi_chicken.uae ↗</a></p>
<h2>Order issues &amp; refunds</h2>
<p>If something is wrong with your order, please contact the branch that prepared it as soon as possible. See our <a href="/refund-policy/">Refund Policy</a> for details.</p>
""",
        ar=f"""
<p class="lead">يسعدنا تواصلك. للطلبات والاستفسارات عنها، تواصل مع الفرع مباشرة عبر الهاتف أو واتساب. ولأي أمر آخر راسلنا عبر البريد الإلكتروني.</p>
<h2>البريد الإلكتروني</h2>
<p><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a> — نحرص على الرد خلال يوم عمل واحد.</p>
<h2>الفروع</h2>
{branch_cards("ar")}
<h2>ساعات العمل</h2>
<p>{HOURS_AR}. قد تتغير الساعات في العطل الرسمية وخلال شهر رمضان، وسيؤكدها لك الفرع.</p>
<h2>وسائل التواصل</h2>
<p>إنستغرام: <a href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">@alafandi_chicken.uae ↗</a></p>
<h2>مشاكل الطلب والاسترداد</h2>
<p>إذا كان هناك خطأ في طلبك، تواصل مع الفرع الذي حضّره بأسرع وقت. اطلع على <a href="/refund-policy/">سياسة الاسترداد</a> لمزيد من التفاصيل.</p>
""",
    ),
    dict(
        slug="terms-and-conditions", en_title="Terms & Conditions", ar_title="الشروط والأحكام",
        en_desc="Terms and conditions for ordering from Al Afandi Chicken online.",
        ar_desc="الشروط والأحكام الخاصة بالطلب من الأفندي تشيكن عبر الموقع.",
        en=f"""
<p class="lead">These terms apply when you use alafandichicken.com (the “Website”) or place an order with Al Afandi Chicken (“we”, “us”, “our”). By using the Website or placing an order you agree to them.</p>
<h2>1. Orders</h2>
<ul>
<li>You can order for delivery, takeaway or dine-in from any open branch listed on the Website.</li>
<li>Your order is sent to the branch you select (currently via WhatsApp). An order is accepted only when the branch confirms it.</li>
<li>We may decline or cancel an order, for example if an item is unavailable, the delivery address is outside our service area, or the order details cannot be confirmed. If you have already paid, you will receive a full refund.</li>
<li>Please check your order, contact number and delivery location before sending. You are responsible for the accuracy of the information you provide.</li>
</ul>
<h2>2. Prices &amp; payment</h2>
<ul>
<li>All prices are in UAE Dirhams (AED) and include VAT where applicable. Delivery fees are shown at checkout before you send your order.</li>
<li>Prices, menu items and offers may change without notice. The price that applies is the one shown when you place your order.</li>
<li>Payment is currently cash on delivery / at the branch. When online card payment is available, we will accept Visa and Mastercard credit/debit cards, Apple Pay and Google Pay in AED.</li>
<li>Card payments are processed by a secure third-party payment gateway. We do not see or store your full card details.</li>
<li>If you make a payment for our products or services on our Website, the details you are asked to submit will be provided directly to our payment provider via a secured connection.</li>
<li>The cardholder must retain a copy of transaction records and the Website's policies and rules.</li>
</ul>
<h2>3. Delivery</h2>
<p>Delivery areas, fees and timings are described in our <a href="/shipping-policy/">Shipping Policy</a>. Estimated times are a guide and are not guaranteed.</p>
<h2>4. Cancellations &amp; refunds</h2>
<p>Cancellations and refunds are handled according to our <a href="/refund-policy/">Refund Policy</a>. Refunds will be made only through the original mode of payment.</p>
<h2>5. Allergens &amp; food information</h2>
<p>Our food is prepared in kitchens that handle gluten, dairy, eggs, sesame, fish, shellfish, soy and other allergens. We cannot guarantee any item is free from allergens. Please tell the branch about any allergy before ordering. Menu photos are for illustration; actual presentation may vary.</p>
<h2>6. Eligibility</h2>
<p>You must be at least 18 years old to place an order or make a payment, or have the permission of a parent or guardian. Minors under the age of 18 are not permitted to register as users of the Website or transact on it.</p>
<h2>7. Acceptable use</h2>
<p>You agree not to misuse the Website, place false or prank orders, or attempt to interfere with its operation. We may refuse service to anyone who does.</p>
<h2>8. Intellectual property</h2>
<p>The Al Afandi Chicken name, logo, photos, menu and Website content belong to us and may not be copied or used without our written permission.</p>
<h2>9. Liability</h2>
<p>To the extent permitted by UAE law, we are not liable for indirect or consequential losses, or for delays caused by events outside our reasonable control (such as traffic, weather or network outages). Nothing in these terms limits rights you have under UAE consumer protection law.</p>
<h2>10. Sanctions</h2>
<p>We will not trade with or provide any services to OFAC-sanctioned or UN-sanctioned persons or countries.</p>
<h2>11. Governing law</h2>
<p>These terms are governed by the laws of the United Arab Emirates. The United Arab Emirates is our country of domicile, and any dispute will be subject to the jurisdiction of the competent UAE courts.</p>
<h2>12. Changes</h2>
<p>We may update these terms from time to time. The latest version will always be on this page with its “last updated” date.</p>
<h2>13. Contact</h2>
<p>Questions about these terms: <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
        ar=f"""
<p class="lead">تنطبق هذه الشروط عند استخدامك موقع alafandichicken.com (“الموقع”) أو تقديم طلب لدى الأفندي تشيكن (“نحن”). باستخدامك الموقع أو تقديم طلب فإنك توافق عليها.</p>
<h2>1. الطلبات</h2>
<ul>
<li>يمكنك الطلب توصيل أو استلام أو داخل المطعم من أي فرع مفتوح مذكور على الموقع.</li>
<li>يُرسل طلبك إلى الفرع الذي تختاره (حالياً عبر واتساب). ولا يُعتبر الطلب مقبولاً إلا بعد تأكيده من الفرع.</li>
<li>يحق لنا رفض الطلب أو إلغاؤه، مثلاً عند عدم توفر صنف، أو إذا كان عنوان التوصيل خارج منطقة الخدمة، أو تعذّر تأكيد بيانات الطلب. وإذا كنت قد دفعت، فسيُرد لك المبلغ كاملاً.</li>
<li>يرجى مراجعة الطلب ورقم التواصل وموقع التوصيل قبل الإرسال، فأنت مسؤول عن صحة المعلومات التي تقدمها.</li>
</ul>
<h2>2. الأسعار والدفع</h2>
<ul>
<li>جميع الأسعار بالدرهم الإماراتي وتشمل ضريبة القيمة المضافة حيث تنطبق. تظهر رسوم التوصيل عند إكمال الطلب قبل الإرسال.</li>
<li>قد تتغير الأسعار والأصناف والعروض دون إشعار مسبق، ويُعتمد السعر الظاهر وقت تقديم الطلب.</li>
<li>الدفع حالياً نقداً عند الاستلام أو في الفرع. وعند تفعيل الدفع الإلكتروني سنقبل بطاقات فيزا وماستركارد الائتمانية والمدينة وApple Pay وGoogle Pay بالدرهم الإماراتي.</li>
<li>تتم معالجة الدفع بالبطاقة عبر بوابة دفع آمنة تابعة لطرف ثالث، ولا نطّلع على بيانات بطاقتك الكاملة ولا نحتفظ بها.</li>
<li>عند الدفع على الموقع، تُرسل البيانات المطلوبة مباشرة إلى مزوّد خدمة الدفع عبر اتصال آمن.</li>
<li>على حامل البطاقة الاحتفاظ بنسخة من سجلات المعاملة وسياسات الموقع وقواعده.</li>
</ul>
<h2>3. التوصيل</h2>
<p>مناطق التوصيل ورسومه وأوقاته موضحة في <a href="/shipping-policy/">سياسة الشحن والتوصيل</a>. الأوقات المقدّرة استرشادية وغير مضمونة.</p>
<h2>4. الإلغاء والاسترداد</h2>
<p>يتم التعامل مع الإلغاء والاسترداد وفق <a href="/refund-policy/">سياسة الاسترداد</a>. ويتم الاسترداد فقط عبر وسيلة الدفع الأصلية.</p>
<h2>5. مسببات الحساسية ومعلومات الطعام</h2>
<p>تُحضّر أطعمتنا في مطابخ تتعامل مع الغلوتين والألبان والبيض والسمسم والأسماك والقشريات والصويا وغيرها من مسببات الحساسية، ولا يمكننا ضمان خلو أي صنف منها. يرجى إبلاغ الفرع بأي حساسية قبل الطلب. صور المنيو للتوضيح وقد يختلف التقديم الفعلي.</p>
<h2>6. الأهلية</h2>
<p>يجب ألا يقل عمرك عن 18 عاماً لتقديم طلب أو إجراء دفع، أو أن يكون لديك إذن من ولي الأمر. ولا يُسمح لمن هم دون 18 عاماً بالتسجيل كمستخدمين للموقع أو إجراء معاملات عليه.</p>
<h2>7. الاستخدام المقبول</h2>
<p>توافق على عدم إساءة استخدام الموقع أو تقديم طلبات وهمية أو محاولة تعطيل عمله، ويحق لنا رفض الخدمة لمن يفعل ذلك.</p>
<h2>8. الملكية الفكرية</h2>
<p>اسم الأفندي تشيكن وشعاره وصوره ومنيوه ومحتوى الموقع ملك لنا، ولا يجوز نسخها أو استخدامها دون إذن كتابي منا.</p>
<h2>9. المسؤولية</h2>
<p>في الحدود التي يسمح بها القانون الإماراتي، لا نتحمل المسؤولية عن الخسائر غير المباشرة أو التبعية، ولا عن التأخير الناتج عن ظروف خارجة عن سيطرتنا المعقولة (مثل الازدحام المروري أو الطقس أو انقطاع الشبكة). ولا يحدّ أي بند من هذه الشروط من حقوقك بموجب قانون حماية المستهلك الإماراتي.</p>
<h2>10. العقوبات</h2>
<p>لن نتعامل أو نقدم أي خدمات لأي أشخاص أو دول خاضعة لعقوبات مكتب مراقبة الأصول الأجنبية (OFAC) أو الأمم المتحدة.</p>
<h2>11. القانون الحاكم</h2>
<p>تخضع هذه الشروط لقوانين دولة الإمارات العربية المتحدة، وهي بلد إقامتنا، ويختص بأي نزاع المحاكم الإماراتية المختصة.</p>
<h2>12. التعديلات</h2>
<p>قد نُحدّث هذه الشروط من وقت لآخر، وستكون أحدث نسخة دائماً على هذه الصفحة مع تاريخ آخر تحديث.</p>
<h2>13. التواصل</h2>
<p>للاستفسار عن هذه الشروط: <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
    ),
    dict(
        slug="privacy-policy", en_title="Privacy Policy", ar_title="سياسة الخصوصية",
        en_desc="How Al Afandi Chicken collects, uses and protects your personal information.",
        ar_desc="كيف يجمع الأفندي تشيكن معلوماتك الشخصية ويستخدمها ويحميها.",
        en=f"""
<p class="lead">Your privacy matters to us. This policy explains what information we collect when you use alafandichicken.com or order from us, why we collect it and how we protect it, in line with UAE Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data.</p>
<h2>1. Information we collect</h2>
<ul>
<li><b>Order details:</b> your name, phone number, the items you order, order type, the branch you choose and, for delivery, your delivery address.</li>
<li><b>Location:</b> only if you tap to share your location at checkout, your browser shares your position so we can calculate the delivery fee and find your nearest branch. You can decline and type your address instead.</li>
<li><b>Usage information:</b> anonymous information about how the menu is used (for example items viewed or added to the cart), together with a random visitor ID stored in your browser. We use this to improve the menu and branch service.</li>
<li><b>Payment information:</b> when card payments are available, card details are entered with and processed by our payment gateway provider. We do not store your card number.</li>
</ul>
<h2>2. How we use your information</h2>
<ul>
<li>To prepare, deliver and support your order, and to contact you about it.</li>
<li>To calculate delivery fees and route your order to the right branch.</li>
<li>To handle feedback, complaints and refunds.</li>
<li>To understand how our Website is used and improve our menu, service and Website.</li>
<li>To meet legal, tax and accounting obligations.</li>
</ul>
<p>We do not sell your personal information, and we do not use it for marketing messages unless you have agreed to receive them.</p>
<h2>3. Sharing</h2>
<ul>
<li><b>The branch you choose</b> receives your order details so it can prepare and deliver it.</li>
<li><b>WhatsApp (Meta):</b> orders are currently sent through WhatsApp, so the message is handled under WhatsApp's own privacy policy.</li>
<li><b>Service providers</b> that host the Website, provide privacy-friendly analytics, or process payments — only as needed to provide their service to us.</li>
<li><b>Authorities</b> when required by law.</li>
</ul>
<h2>4. Cookies &amp; browser storage</h2>
<p>We use your browser's local storage to remember your language preference, keep your cart while you browse, and hold the random visitor ID described above. We use privacy-friendly website analytics that do not use advertising cookies. You can clear this data at any time from your browser settings.</p>
<h2>5. Security</h2>
<p>The Website is served over HTTPS. We restrict access to order and customer information to staff who need it. Card payments are handled by a PCI-DSS compliant payment gateway.</p>
<h2>6. How long we keep data</h2>
<p>We keep order information only for as long as needed to provide the service, handle any complaints and meet legal and accounting requirements, then delete or anonymise it.</p>
<h2>7. Your rights</h2>
<p>You can ask us to access, correct or delete your personal information, or object to how we use it, by emailing <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>. We will respond within a reasonable time.</p>
<h2>8. Children</h2>
<p>Our Website is not directed at children under 18 and we do not knowingly collect their information.</p>
<h2>9. Changes</h2>
<p>We may update this policy. Changes will be posted on this page with a new “last updated” date. Some requirements and terms may change, so please review this page from time to time.</p>
""",
        ar=f"""
<p class="lead">خصوصيتك تهمنا. توضح هذه السياسة المعلومات التي نجمعها عند استخدامك موقع alafandichicken.com أو الطلب منا، وسبب جمعها وكيف نحميها، وفقاً للمرسوم بقانون اتحادي رقم 45 لسنة 2021 بشأن حماية البيانات الشخصية.</p>
<h2>1. المعلومات التي نجمعها</h2>
<ul>
<li><b>بيانات الطلب:</b> اسمك ورقم هاتفك والأصناف المطلوبة وطريقة الاستلام والفرع المختار، وعنوان التوصيل في حال التوصيل.</li>
<li><b>الموقع الجغرافي:</b> فقط إذا اخترت مشاركة موقعك عند إكمال الطلب، يشارك متصفحك موقعك لحساب رسوم التوصيل وتحديد أقرب فرع. يمكنك الرفض وكتابة عنوانك بدلاً من ذلك.</li>
<li><b>بيانات الاستخدام:</b> معلومات مجهولة عن استخدام المنيو (مثل الأصناف التي شوهدت أو أضيفت للسلة) مع معرّف زائر عشوائي محفوظ في متصفحك، نستخدمها لتحسين المنيو وخدمة الفروع.</li>
<li><b>بيانات الدفع:</b> عند تفعيل الدفع بالبطاقة، تُدخل بيانات البطاقة لدى مزوّد بوابة الدفع ويعالجها هو، ولا نحتفظ برقم بطاقتك.</li>
</ul>
<h2>2. كيف نستخدم معلوماتك</h2>
<ul>
<li>لتحضير طلبك وتوصيله ومتابعته والتواصل معك بشأنه.</li>
<li>لحساب رسوم التوصيل وتوجيه الطلب إلى الفرع الصحيح.</li>
<li>للتعامل مع الملاحظات والشكاوى والاسترداد.</li>
<li>لفهم استخدام الموقع وتحسين المنيو والخدمة والموقع.</li>
<li>للالتزام بالمتطلبات القانونية والضريبية والمحاسبية.</li>
</ul>
<p>لا نبيع معلوماتك الشخصية، ولا نستخدمها لإرسال رسائل تسويقية إلا بموافقتك.</p>
<h2>3. مشاركة المعلومات</h2>
<ul>
<li><b>الفرع الذي تختاره</b> يستلم بيانات طلبك لتحضيره وتوصيله.</li>
<li><b>واتساب (ميتا):</b> تُرسل الطلبات حالياً عبر واتساب، وتخضع الرسالة لسياسة الخصوصية الخاصة بواتساب.</li>
<li><b>مزوّدو الخدمات</b> الذين يستضيفون الموقع أو يقدمون تحليلات تحترم الخصوصية أو يعالجون المدفوعات — بالقدر اللازم لتقديم خدمتهم فقط.</li>
<li><b>الجهات الرسمية</b> عندما يتطلب القانون ذلك.</li>
</ul>
<h2>4. ملفات تعريف الارتباط وتخزين المتصفح</h2>
<p>نستخدم التخزين المحلي في متصفحك لتذكّر اللغة المفضلة والاحتفاظ بالسلة أثناء التصفح وحفظ معرّف الزائر العشوائي المذكور أعلاه. ونستخدم تحليلات تحترم الخصوصية ولا تستخدم ملفات تعريف ارتباط إعلانية. يمكنك حذف هذه البيانات في أي وقت من إعدادات المتصفح.</p>
<h2>5. الأمان</h2>
<p>يعمل الموقع عبر اتصال HTTPS آمن، ويقتصر الوصول إلى بيانات الطلبات والعملاء على الموظفين المعنيين. وتتم معالجة الدفع بالبطاقة عبر بوابة دفع متوافقة مع معيار PCI-DSS.</p>
<h2>6. مدة الاحتفاظ بالبيانات</h2>
<p>نحتفظ ببيانات الطلبات فقط للمدة اللازمة لتقديم الخدمة ومعالجة الشكاوى والوفاء بالمتطلبات القانونية والمحاسبية، ثم نحذفها أو نجعلها مجهولة.</p>
<h2>7. حقوقك</h2>
<p>يمكنك طلب الاطلاع على معلوماتك الشخصية أو تصحيحها أو حذفها أو الاعتراض على طريقة استخدامها بمراسلتنا على <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>، وسنرد خلال مدة معقولة.</p>
<h2>8. الأطفال</h2>
<p>موقعنا غير موجّه لمن هم دون 18 عاماً، ولا نجمع معلوماتهم عن قصد.</p>
<h2>9. التعديلات</h2>
<p>قد نُحدّث هذه السياسة، وستُنشر التعديلات على هذه الصفحة مع تاريخ تحديث جديد. يرجى مراجعة هذه الصفحة من وقت لآخر.</p>
""",
    ),
    dict(
        slug="refund-policy", en_title="Refund Policy", ar_title="سياسة الاسترداد",
        en_desc="Al Afandi Chicken refund, cancellation and order-issue policy.",
        ar_desc="سياسة الاسترداد والإلغاء ومشاكل الطلبات لدى الأفندي تشيكن.",
        en=f"""
<p class="lead">We want every meal to be right. Because our food is freshly prepared and perishable, we cannot accept returns, but we will always put things right if there is a problem with your order.</p>
<h2>1. Cancelling an order</h2>
<ul>
<li>You can cancel free of charge by contacting the branch <b>before it starts preparing</b> your order.</li>
<li>Once preparation has started, or the order is out for delivery, it cannot be cancelled or refunded.</li>
<li>If we cancel your order (for example because an item is unavailable or we cannot deliver to your address), you will receive a full refund of any amount paid.</li>
</ul>
<h2>2. Problems with your order</h2>
<p>If your order is incorrect, incomplete, or there is a quality issue, please contact the branch that prepared it <b>within 2 hours of receiving it</b>, by phone or WhatsApp, with:</p>
<ul>
<li>your name and the phone number used for the order;</li>
<li>a short description of the problem; and</li>
<li>a photo of the item(s), where possible.</li>
</ul>
<p>After reviewing your request we will offer, as appropriate, a replacement of the affected item, a credit toward your next order, or a full or partial refund.</p>
<h2>3. When refunds are not given</h2>
<ul>
<li>Change of mind after preparation has started.</li>
<li>Delays caused by an incorrect address or phone number, or because the customer could not be reached at delivery.</li>
<li>Matters of personal taste where the item was prepared as described on the menu.</li>
<li>Requests made more than 2 hours after delivery or collection.</li>
</ul>
<h2>4. How refunds are paid</h2>
<ul>
<li>Refunds will be made only through the original mode of payment.</li>
<li><b>Card payments:</b> approved refunds are sent back to the same card. Depending on your bank, it can take <b>5–10 working days</b> to appear on your statement.</li>
<li><b>Cash payments:</b> approved refunds are given in cash at the branch, or as a replacement or credit, as agreed with you.</li>
</ul>
<h2>5. Contact</h2>
<p>Branch numbers are on our <a href="/contact-us/">Contact Us</a> page. If your issue is not resolved by the branch, email <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
        ar=f"""
<p class="lead">نريد أن تكون كل وجبة كما يجب. ولأن طعامنا يُحضّر طازجاً وسريع التلف، لا يمكننا قبول الإرجاع، لكننا سنصحح الأمر دائماً إذا كانت هناك مشكلة في طلبك.</p>
<h2>1. إلغاء الطلب</h2>
<ul>
<li>يمكنك الإلغاء مجاناً بالتواصل مع الفرع <b>قبل أن يبدأ تحضير</b> طلبك.</li>
<li>بعد بدء التحضير أو خروج الطلب للتوصيل، لا يمكن إلغاؤه أو استرداد قيمته.</li>
<li>إذا ألغينا نحن الطلب (مثلاً لعدم توفر صنف أو تعذّر التوصيل إلى عنوانك)، فسيُرد لك أي مبلغ مدفوع كاملاً.</li>
</ul>
<h2>2. مشاكل الطلب</h2>
<p>إذا كان طلبك غير صحيح أو ناقصاً أو هناك مشكلة في الجودة، يرجى التواصل مع الفرع الذي حضّره <b>خلال ساعتين من استلامه</b> عبر الهاتف أو واتساب، مع:</p>
<ul>
<li>اسمك ورقم الهاتف المستخدم في الطلب؛</li>
<li>وصف مختصر للمشكلة؛</li>
<li>صورة للصنف أو الأصناف إن أمكن.</li>
</ul>
<p>بعد مراجعة طلبك سنقدّم، حسب الحالة، استبدال الصنف المتأثر، أو رصيداً لطلبك القادم، أو استرداداً كاملاً أو جزئياً.</p>
<h2>3. حالات لا يشملها الاسترداد</h2>
<ul>
<li>تغيير الرأي بعد بدء التحضير.</li>
<li>التأخير الناتج عن عنوان أو رقم هاتف غير صحيح، أو تعذّر الوصول إلى العميل عند التوصيل.</li>
<li>الذوق الشخصي إذا حُضّر الصنف كما هو موصوف في المنيو.</li>
<li>الطلبات المقدّمة بعد أكثر من ساعتين من التوصيل أو الاستلام.</li>
</ul>
<h2>4. طريقة الاسترداد</h2>
<ul>
<li>يتم الاسترداد فقط عبر وسيلة الدفع الأصلية.</li>
<li><b>الدفع بالبطاقة:</b> يُعاد المبلغ المعتمد إلى البطاقة نفسها، وقد يستغرق ظهوره في كشف الحساب <b>من 5 إلى 10 أيام عمل</b> حسب البنك.</li>
<li><b>الدفع النقدي:</b> يُعاد المبلغ المعتمد نقداً في الفرع، أو كاستبدال أو رصيد حسب ما يُتفق عليه معك.</li>
</ul>
<h2>5. التواصل</h2>
<p>أرقام الفروع موجودة في صفحة <a href="/contact-us/">اتصل بنا</a>. وإذا لم يُحل الأمر مع الفرع، راسلنا على <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>.</p>
""",
    ),
    dict(
        slug="shipping-policy", en_title="Shipping Policy", ar_title="سياسة الشحن والتوصيل",
        en_desc="Al Afandi Chicken delivery areas, fees, timings, takeaway and dine-in.",
        ar_desc="مناطق التوصيل والرسوم والأوقات والاستلام لدى الأفندي تشيكن.",
        en=f"""
<p class="lead">We deliver hot, freshly prepared food from our branches to customers nearby. We do not ship products by courier or outside the United Arab Emirates.</p>
<h2>1. Ways to receive your order</h2>
<ul>
<li><b>Delivery</b> — from the branch you choose to your address.</li>
<li><b>Takeaway</b> — collect from the branch when the branch tells you it is ready. No fee.</li>
<li><b>Dine-in</b> — enjoy your meal at the branch. No fee.</li>
</ul>
<h2>2. Delivery areas</h2>
<p>We deliver within the UAE from our open branches in Sharjah (Al Majaz, Al Taawun) and Ajman (Marsa Ajman, Al Rashidiya). Our Dubai – Al Jaddaf branch is opening soon. The branch will confirm whether your address can be served when it confirms your order.</p>
<h2>3. Delivery fees</h2>
<p>The delivery fee depends on the straight-line distance between your location and the branch you choose, and is shown at checkout before you send your order:</p>
{FEE_TABLE_EN}
<h2>4. Delivery times</h2>
<ul>
<li>Delivery is available during branch opening hours: {HOURS_EN}.</li>
<li>Most orders arrive within about 30–60 minutes of confirmation. The branch will give you an estimate when it confirms your order.</li>
<li>Times can be longer at busy periods, in heavy traffic or bad weather, and for large orders. Estimated times are not guaranteed.</li>
</ul>
<h2>5. Your responsibilities</h2>
<ul>
<li>Please provide an accurate address or shared location, building and flat number, and a phone number we can reach.</li>
<li>Please be available to receive the order. If our rider cannot reach you after reasonable attempts, the order may be returned to the branch and treated as delivered.</li>
<li>Please check your order on arrival and tell the branch about any problem — see our <a href="/refund-policy/">Refund Policy</a>.</li>
</ul>
<h2>6. Food safety</h2>
<p>Orders are packed in sealed, food-safe packaging and should be eaten promptly. If the packaging seal is broken when you receive your order, please do not accept it and contact the branch.</p>
<h2>7. Contact</h2>
<p>For questions about a delivery, contact your branch — see <a href="/contact-us/">Contact Us</a>.</p>
""",
        ar=f"""
<p class="lead">نوصل الطعام الساخن والمحضّر طازجاً من فروعنا إلى العملاء القريبين منها. لا نشحن المنتجات عبر شركات الشحن ولا خارج دولة الإمارات العربية المتحدة.</p>
<h2>1. طرق استلام الطلب</h2>
<ul>
<li><b>توصيل</b> — من الفرع الذي تختاره إلى عنوانك.</li>
<li><b>استلام</b> — من الفرع عندما يبلغك بأن الطلب جاهز، بدون رسوم.</li>
<li><b>داخل المطعم</b> — استمتع بوجبتك في الفرع، بدون رسوم.</li>
</ul>
<h2>2. مناطق التوصيل</h2>
<p>نوصل داخل الإمارات من فروعنا المفتوحة في الشارقة (المجاز، التعاون) وعجمان (مرسى عجمان، الراشدية)، وفرع دبي - الجداف قريباً الافتتاح. سيؤكد لك الفرع إمكانية التوصيل إلى عنوانك عند تأكيد الطلب.</p>
<h2>3. رسوم التوصيل</h2>
<p>تعتمد رسوم التوصيل على المسافة المباشرة بين موقعك والفرع الذي تختاره، وتظهر عند إكمال الطلب قبل الإرسال:</p>
{FEE_TABLE_AR}
<h2>4. أوقات التوصيل</h2>
<ul>
<li>التوصيل متاح خلال ساعات عمل الفروع: {HOURS_AR}.</li>
<li>تصل معظم الطلبات خلال 30 إلى 60 دقيقة تقريباً من التأكيد، وسيعطيك الفرع وقتاً تقديرياً عند تأكيد الطلب.</li>
<li>قد تطول المدة في أوقات الذروة أو الازدحام المروري أو سوء الطقس أو للطلبات الكبيرة، والأوقات التقديرية غير مضمونة.</li>
</ul>
<h2>5. مسؤولياتك</h2>
<ul>
<li>يرجى تقديم عنوان دقيق أو مشاركة الموقع مع رقم المبنى والشقة ورقم هاتف يمكن التواصل معك عليه.</li>
<li>يرجى التواجد لاستلام الطلب. إذا تعذّر على السائق الوصول إليك بعد محاولات معقولة، قد يُعاد الطلب إلى الفرع ويُعتبر مُسلّماً.</li>
<li>يرجى فحص الطلب عند الوصول وإبلاغ الفرع بأي مشكلة — راجع <a href="/refund-policy/">سياسة الاسترداد</a>.</li>
</ul>
<h2>6. سلامة الغذاء</h2>
<p>تُغلّف الطلبات بعبوات مغلقة وآمنة للطعام ويُفضّل تناولها فوراً. إذا وصلك الطلب والغلاف مفتوح، يرجى عدم استلامه والتواصل مع الفرع.</p>
<h2>7. التواصل</h2>
<p>لأي استفسار عن التوصيل تواصل مع الفرع — راجع صفحة <a href="/contact-us/">اتصل بنا</a>.</p>
""",
    ),
]


def tabs(current):
    items = []
    for p in PAGES:
        cur = ' aria-current="page"' if p["slug"] == current else ""
        items.append('<a href="/%s/"%s><span data-lang="ar">%s</span><span data-lang="en">%s</span></a>'
                     % (p["slug"], cur, p["ar_title"], p["en_title"]))
    return '<nav class="info-tabs" aria-label="Information pages">%s</nav>' % "".join(items)


def footer_links():
    return "".join('<li><a href="/%s/"><span data-lang="ar">%s</span><span data-lang="en">%s</span></a></li>'
                   % (p["slug"], p["ar_title"], p["en_title"]) for p in PAGES)


def render(p):
    url = f"{SITE}/{p['slug']}/"
    en_full = f"{p['en_title']} | AL AFANDI CHICKEN Dubai"
    ar_full = f"{p['ar_title']} | الأفندي تشيكن"
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-title-ar="{ar_full}" data-title-en="{en_full}">
<head>
<meta charset="utf-8">
<script>
try {{
  var q = new URLSearchParams(location.search).get('lang');
  if (q === 'en' || q === 'ar') localStorage.setItem('affandi-lang-v2', q);
  if ((q || localStorage.getItem('affandi-lang-v2')) === 'en') {{
    document.documentElement.lang = 'en';
    document.documentElement.dir = 'ltr';
  }}
}} catch (_) {{}}
</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{en_full}</title>
<meta name="description" content="{p['en_desc']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Al Afandi Chicken">
<meta property="og:title" content="{en_full}">
<meta property="og:description" content="{p['en_desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/menu/affandi-logo.jpeg">
<link rel="icon" type="image/x-icon" sizes="32x32" href="/favicon.ico?v=afandi-20260915">
<link rel="apple-touch-icon" sizes="180x180" href="/afandi-icon-v1.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;600;700;800&family=Oswald:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/info-pages.css?v={ASSET_V}">
</head>
<body>
<header class="site-header">
  <a class="brand" href="/" aria-label="Al Afandi Chicken Dubai — Home"><img decoding="async" src="/assets/menu/affandi-logo.jpeg" alt="Al Afandi Chicken"></a>
  <div class="header-actions">
    <button class="language-switch" id="languageSwitch" type="button" aria-label="Change language">EN</button>
    <a class="order-link" href="/#menu"><span data-lang="ar">اطلب الآن</span><span data-lang="en">Order now</span></a>
  </div>
</header>
{tabs(p['slug'])}
<main>
  <section class="info-hero">
    <span class="micro">AL AFANDI CHICKEN</span>
    <h1><span data-lang="ar">{p['ar_title']}</span><span data-lang="en">{p['en_title']}</span></h1>
    <p class="updated"><span data-lang="ar">آخر تحديث: {UPDATED_AR}</span><span data-lang="en">Last updated: {UPDATED_EN}</span></p>
  </section>
  <article class="info-body">
    <div data-lang="ar" lang="ar" dir="rtl">{p['ar']}</div>
    <div data-lang="en" lang="en" dir="ltr">{p['en']}</div>
  </article>
</main>
<footer class="site-footer">
  <ul class="footer-links">{footer_links()}</ul>
  <div class="footer-contact">
    <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>
    <a href="{INSTAGRAM}" target="_blank" rel="noopener" dir="ltr">Instagram @alafandi_chicken.uae ↗</a>
  </div>
  <p class="footer-copy" dir="ltr">© <span id="footerYear">2026</span> Al Afandi Chicken · Created by <a href="https://jahjahwebdigital.com/" target="_blank" rel="noopener noreferrer">Jahjah WebDigital ↗</a></p>
</footer>
<script src="/info-pages.js?v={ASSET_V}"></script>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
"""


def main():
    for p in PAGES:
        out = ROOT / p["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(render(p), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
