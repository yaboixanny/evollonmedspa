"""Build Evollon's promotional treatment pages. Edit OFFERS to change pricing."""

from html import escape
from pathlib import Path
from datetime import date
from calendar import monthrange

ROOT = Path(__file__).parent
CURRENT_MONTH = "__CURRENT_MONTH__"
CURRENT_MONTH_END = "__CURRENT_MONTH_END__"
OFFERS = {
    "botox": {
        "file": "index.html",
        "name": "Botox",
        "eyebrow": "A more rested look, still entirely you",
        "headline": "Get <em>25 units of Botox</em> for just <em>$189</em>.",
        "intro": "",
        "bullets": ["25 units for $189 — normally $300", "Just $7.56 per unit instead of $12", "Personalized treatment plan included", f"Limited {CURRENT_MONTH} availability"],
        "description": "Botox is an injectable treatment that temporarily relaxes certain facial muscles. During your consultation, you can discuss the areas that concern you, your health history, and whether treatment is appropriate for you.",
        "benefits": [
            ("01", "Start with a conversation", "Share the expressions and lines you would like to discuss."),
            ("02", "Make it personal", "Your provider can explain treatment options and an approach suited to your goals."),
            ("03", "Know what to expect", "Ask about the procedure, aftercare, timing, and possible side effects before deciding."),
        ],
        "faq": [
            ("What can Botox help with?", "Botox can help soften some facial lines and wrinkles for a limited time. At your visit, your provider will talk with you about the areas you want to treat."),
            ("Will I still look like myself?", "That is up to you and your provider. Tell them how much movement you want to keep. Your results may be different from someone else’s."),
            ("What should I expect after treatment?", "You may have redness, swelling, or bruising where you were treated. Botox also has important risks. Your provider will review the expected aftercare and risks with you before treatment."),
            ("How much does it cost?", "The regular price for 25 units is $300 at $12 per unit. This month’s promotional price is $189, or $7.56 per unit—a $111 savings. Ask your provider about the cost of any additional units before treatment."),
        ],
    },
    "lip-filler": {
        "file": "lip-filler.html",
        "name": "Lip Filler",
        "eyebrow": "Shape and definition, on your terms",
        "headline": "Get a <em>Half Syringe of Lip Filler</em> for Just <em>$289</em> This Month!",
        "intro": "Normally $498. This month, get a half syringe of lip filler for $289—that’s a $209 saving. We focus on natural shape and definition for a refined, balanced look.",
        "bullets": ["Personalized consultation and treatment plan", "Natural shape and definition—refined, never exaggerated", "Professional injectors and careful technique", f"New clients only · Offer ends {CURRENT_MONTH} {CURRENT_MONTH_END}"],
        "description": "Lip filler is an injectable treatment used to add fullness or definition to the lips. Your consultation is the time to talk through the look you want, the product your provider recommends, and the benefits and risks.",
        "benefits": [
            ("01", "Bring your inspiration", "Talk about the shape, definition, or volume you have in mind."),
            ("02", "Plan for balance", "Your provider can recommend an approach based on your features and goals."),
            ("03", "Feel informed", "Review the treatment process, recovery, and possible risks before deciding."),
        ],
        "faq": [
            ("What does lip filler do?", "Lip filler can add shape or fullness to your lips. Your provider can explain which option may fit your goals."),
            ("Can the result look natural?", "Yes. You can ask for a soft, natural look. Talk with your provider about the shape and amount of fullness you want."),
            ("What should I expect afterward?", "Your lips may feel tender, swollen, or bruised after treatment. These effects often improve in a few days or weeks. There are also rare but serious risks. Your provider will explain them before treatment."),
            ("How much does it cost?", "A half syringe of lip filler is $289 this month, down from the regular price of $498. That’s a $209 saving. Ask your provider whether a half syringe is appropriate for your treatment goals."),
        ],
    },
    "hydrodermabrasion": {
        "file": "hydrodermabrasion/index.html",
        "name": "Signature Hydrodermabrasion Facial",
        "eyebrow": "Deeply cleansed, polished, and replenished",
        "headline": "Reveal <em>Fresh, Luminous Skin</em> With Hydrodermabrasion Starting at <em>$99</em>",
        "intro": f"This {CURRENT_MONTH}, refresh your skin with a signature hydrodermabrasion facial starting at $99—plus a complimentary red light therapy session to support collagen and help maximize your results.",
        "bullets": [
            "Deep cleansing, gentle exfoliation, impurity extraction, and hydration infusion",
            "Advanced Nuba skin system with German-crafted diamond tips",
            "Powerful vacuum suction for exfoliation and deep pore cleansing",
            "Complimentary red light therapy session included this month",
        ],
        "description": "Our signature hydrodermabrasion facial combines gentle diamond-tip exfoliation, vacuum-assisted pore cleansing, impurity extraction, and an infusion of intense hydration. The goal is an immediately fresher, smoother, naturally luminous ‘baby skin’ finish.",
        "benefits": [
            ("01", "Polish away dullness", "German-crafted diamond tips gently exfoliate the skin’s surface for a smoother look and feel."),
            ("02", "Deep-clean the pores", "Powerful vacuum suction helps lift impurities while supporting a thorough, comfortable cleanse."),
            ("03", "Replenish and glow", "Hydration infusion and complimentary red light therapy complete the treatment for a fresh, luminous finish."),
        ],
        "faq": [
            ("What is hydrodermabrasion?", "Hydrodermabrasion is a multi-step facial that cleanses, exfoliates, extracts impurities, and infuses hydration. Your provider can tailor the treatment to your skin and goals."),
            ("What technology does Evollon use?", "Evollon uses the advanced Nuba skin system with German-crafted diamond tips and powerful vacuum suction for exfoliation and deep pore cleansing."),
            ("What results can I expect?", "The treatment is designed to reveal skin that looks fresh, smooth, hydrated, and naturally luminous right away. Individual results vary."),
            ("What is included in this month’s offer?", "Hydrodermabrasion starts at $99 this month and includes a complimentary red light therapy session to support collagen and help maximize results. Your provider will confirm the treatment plan and final price before treatment."),
        ],
    },
}


def render(key, d):
    title = f"{d['name']} Consultation | Evollon Med Spa"
    asset_prefix = "../" if "/" in d["file"] else ""
    canonical_link = '  <link rel="canonical" href="https://evollon.onlynearyou.com/hydrodermabrasion/">\n' if key == "hydrodermabrasion" else ""
    announcement = {
        "botox": "Botox Special: 25 Units for $189 · Save $111",
        "lip-filler": "Lip Filler Special: Half Syringe for $289 · Save $209",
        "hydrodermabrasion": f"{CURRENT_MONTH} Special: Hydrodermabrasion From $99 + Complimentary Red Light Therapy",
    }[key]
    form_name = {
        "botox": "botox-lead",
        "lip-filler": "lip-filler-lead",
        "hydrodermabrasion": "hydrodermabrasion-lead",
    }[key]
    offer_value = {
        "botox": "25 units for $189 (normally $300; save $111)",
        "lip-filler": "Half syringe for $289 (normally $498; save $209)",
        "hydrodermabrasion": "Starting at $99 with complimentary red light therapy",
    }[key]
    submit_text = {
        "botox": "Claim 25 units for $189",
        "lip-filler": "Claim half syringe for $289",
        "hydrodermabrasion": "Request the $99 hydrodermabrasion offer",
    }[key]
    form_heading = {
        "botox": "Claim Your 25-Unit Botox Offer",
        "lip-filler": "Claim Your Half-Syringe Offer",
        "hydrodermabrasion": "Request the $99 Hydrodermabrasion Offer",
    }[key]
    email_field = '<label for="email">Email <span class="required">*</span></label><input id="email" name="email" type="email" autocomplete="email" required placeholder="Email">'
    bullets = "\n".join(f"<li>{escape(x)}</li>" for x in d["bullets"])
    benefits = "\n".join(f'<article class="step"><span>{n}</span><h3>{escape(h)}</h3><p>{escape(p)}</p></article>' for n, h, p in d["benefits"])
    faqs = "\n".join(f'<details><summary>{escape(q)}</summary><div class="answer">{escape(a)}</div></details>' for q, a in d["faq"])
    treatment_video = {
        "botox": f'''<section class="treatment-video" aria-label="Botox treatment video"><video controls playsinline preload="none" poster="{asset_prefix}assets/evollon-treatment.webp"><source src="{asset_prefix}assets/evollon-botox.mp4" type="video/mp4">Your browser does not support this video.</video></section>''',
        "lip-filler": f'''<section class="treatment-video" aria-label="Lip filler treatment video"><video controls playsinline preload="none" poster="{asset_prefix}assets/evollon-treatment.webp"><source src="{asset_prefix}assets/evollon-lip-filler.mp4" type="video/mp4">Your browser does not support this video.</video></section>''',
        "hydrodermabrasion": f'''<section class="treatment-video" aria-label="Hydrodermabrasion treatment video"><video controls playsinline preload="none" poster="{asset_prefix}assets/evollon-wellness.webp"><source src="{asset_prefix}assets/evollon-hydrodermabrasion.mp4" type="video/mp4">Your browser does not support this video.</video></section>''',
    }[key]
    price_highlight = {
        "botox": f'''          <div class="offer-price" aria-label="Botox promotional pricing"><span class="offer-price-was"><small>Normally</small><s>$300</s></span><span class="offer-price-now"><small>{CURRENT_MONTH} special</small><strong>$189</strong></span><span class="offer-price-save">Save $111 · 25 units at $7.56 each</span></div>
''',
        "lip-filler": f'''          <div class="offer-price" aria-label="Lip filler promotional pricing"><span class="offer-price-was"><small>Normally</small><s>$498</s></span><span class="offer-price-now"><small>{CURRENT_MONTH} special</small><strong>$289</strong></span><span class="offer-price-save">Save $209 · Half syringe</span></div>
''',
        "hydrodermabrasion": f'''          <div class="offer-price" aria-label="Hydrodermabrasion promotional pricing"><span class="offer-price-now"><small>{CURRENT_MONTH} special · Starting at</small><strong>$99</strong></span><span class="offer-price-save">Complimentary red light therapy included</span></div>
''',
    }[key]
    hero_cta = {
        "botox": "Claim 25 Units for $189",
        "lip-filler": "Claim Half Syringe for $289",
        "hydrodermabrasion": "Request the $99 Hydrodermabrasion Offer",
    }[key]
    hero_phone = '            <a class="text-link" href="tel:+13477409508">Call (347) 740-9508</a>\n' if key == "botox" else ""
    hero_rating = '<a class="hero-rating" href="https://share.google/HnI1fnu7e6fAURrqr" target="_blank" rel="noopener noreferrer" aria-label="Read Evollon’s 5 out of 5 rating from 48 reviews on Google"><span aria-hidden="true">★★★★★</span> <strong>5.0</strong> from 48 Google reviews</a>'
    hero_actions = (
        '          <div class="hero-actions promo-hero-actions">\n'
        f'            <a class="button button-primary hero-primary-cta" href="#lead-form">{escape(hero_cta)}</a>\n'
        f'{hero_phone}'
        '          </div>\n'
        f'          {hero_rating}'
    )
    hero_details = (
        f'''          <ul class="check-list">{bullets}</ul>
{hero_actions}
'''
        if key == "botox"
        else f'''          <p class="intro">{escape(d["intro"])}</p>
          <ul class="check-list">{bullets}</ul>
{hero_actions}
'''
    ).rstrip()
    related_section = '''    <section class="other-treatment wrap"><div><div class="eyebrow">EXPLORE MORE AT EVOLLON</div><h2>Looking for another way to refresh your look?</h2></div><a class="button button-outline" href="../aesthetics/">Explore all med spa services</a></section>
''' if key == "hydrodermabrasion" else ""
    sticky_offer = {
        "botox": f'<a class="sticky-offer" href="#lead-form"><b>25 Units · $189 — Claim Offer</b><small>Save $111 this {CURRENT_MONTH}</small></a>',
        "lip-filler": f'<a class="sticky-offer" href="#lead-form"><b>Half Syringe · $289 — Claim Offer</b><small>Normally $498 · Save $209</small></a>',
        "hydrodermabrasion": f'<a class="sticky-offer" href="#lead-form"><b>From $99 + Red Light — Request Offer</b><small>{CURRENT_MONTH} special</small></a>',
    }[key]
    default_review_cards = '''<article class="review-card"><div class="review-head"><span class="review-avatar blue">M</span><div><strong>Moon</strong><small>4 reviews · 1 photo</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>a week ago</span><b>New</b></div><p>“Nadia did a phenomenal job with my lips. I didn’t feel pain, she has the most gentle hands, and she took her time to explain everything. She is so sweet and welcoming.”</p></article><article class="review-card"><div class="review-head"><span class="review-avatar green">J</span><div><strong>Jose Caba</strong><small>3 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>3 weeks ago</span><b>New</b></div><p>“Beautiful experience for my mother on her birthday for Botox treatment. Nadia was amazing, and my mom left very happy. Highly recommended!”</p></article><article class="review-card"><div class="review-head"><span class="review-avatar blue">S</span><div><strong>Stella Mullayev</strong><small>10 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>2 months ago</span></div><p>“Nadia was wonderful. She made me feel comfortable from the start, answered all of my questions, and explained everything thoroughly. Her professionalism and genuine care really stood out.”</p></article>'''
    botox_review_cards = '''<article class="review-card"><div class="review-head"><span class="review-avatar green">J</span><div><strong>Jose Caba</strong><small>3 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>3 weeks ago</span><b>New</b></div><p>“Beautiful experience for my mother on her birthday for Botox treatment. Nadia was amazing, and my mom left very happy. Highly recommended!”</p></article><article class="review-card"><div class="review-head"><span class="review-avatar blue">S</span><div><strong>Stella Mullayev</strong><small>10 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>2 months ago</span></div><p>“Nadia was wonderful. She made me feel comfortable from the start, answered all of my questions, and explained everything thoroughly. Her professionalism and genuine care really stood out.”</p></article><article class="review-card"><div class="review-head"><span class="review-avatar blue">M</span><div><strong>Moon</strong><small>4 reviews · 1 photo</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>a week ago</span><b>New</b></div><p>“Nadia did a phenomenal job with my lips. I didn’t feel pain, she has the most gentle hands, and she took her time to explain everything. She is so sweet and welcoming.”</p></article>'''
    lip_review_cards = '''<article class="review-card"><div class="review-head"><span class="review-avatar blue">M</span><div><strong>Moon</strong><small>4 reviews · 1 photo</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>a week ago</span><b>New</b></div><p>“Nadia did a phenomenal job with my lips. I didn’t feel pain, she has the most gentle hands, and she took her time to explain everything. She is so sweet and welcoming.”</p></article><article class="review-card"><div class="review-head"><span class="review-avatar blue">S</span><div><strong>Stella Mullayev</strong><small>10 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>2 months ago</span></div><p>“Nadia was wonderful. She made me feel comfortable from the start, answered all of my questions, and explained everything thoroughly. Her professionalism and genuine care really stood out.”</p></article>'''
    hydro_review_card = '''<article class="review-card"><div class="review-head"><span class="review-avatar blue">S</span><div><strong>Stella Mullayev</strong><small>10 reviews</small></div></div><div class="review-meta"><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span>2 months ago</span></div><p>“Nadia was wonderful. She made me feel comfortable from the start, answered all of my questions, and explained everything thoroughly. Her professionalism and genuine care really stood out.”</p></article>'''
    review_cards = botox_review_cards if key == "botox" else lip_review_cards if key == "lip-filler" else hydro_review_card
    provider_trust = '''<div class="provider-trust"><div class="provider-trust-icon" aria-hidden="true">NP</div><div><strong>Board-certified nurse practitioner-led care</strong><p>All treatments at Evollon are performed by experienced, board-certified nurse practitioners. Your visit begins with a complimentary consultation, medical-history review, and personalized treatment plan.</p></div></div>'''
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f8f2ee">
  <meta name="description" content="Explore {escape(d['name'])} at Evollon Med Spa in Forest Hills, NY and request a personalized consultation.">
{canonical_link}  <title>{escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;1,400;1,700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{asset_prefix}styles.css">
  <script src="{asset_prefix}site.js" defer></script>
  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
  new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  }})(window,document,'script','dataLayer','GTM-W4987RVB');</script>
  <!-- End Google Tag Manager -->
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-18426796196"></script>
  <script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18426796196');
  </script>
  <script>
  gtag('config', 'AW-18426796196/Zl9KCL3qyaIdEKSxytJE', {{'phone_conversion_number': '(347) 740-9508'}});
  </script>
  <!-- Meta Pixel Code -->
  <script>
  !function(f,b,e,v,n,t,s)
  {{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
  if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
  n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];
  s.parentNode.insertBefore(t,s)}}(window,document,'script',
  'https://connect.facebook.net/en_US/fbevents.js');
  fbq('init','1474880180835813');
  fbq('track','PageView');
  </script>
  <noscript><img height="1" width="1" style="display:none" alt=""
  src="https://www.facebook.com/tr?id=1474880180835813&amp;ev=PageView&amp;noscript=1"></noscript>
  <!-- End Meta Pixel Code -->
</head>
<body data-treatment="{escape(key)}">
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-W4987RVB" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->
  <div class="announcement">{escape(announcement)}</div>
  <header class="site-header wrap">
    <div class="wordmark">Evollon Med Spa &amp; Wellness</div>
    <div class="header-address">105-09 Metropolitan Ave, Ste 2, Forest Hills, NY 11375</div>
  </header>
  <main>
    <section class="hero">
      <div class="hero-inner wrap">
        <div class="hero-copy">
          <div class="eyebrow"><span class="line"></span> {escape(d['eyebrow'])}</div>
          <h1>{d['headline']}</h1>
{hero_details}
        </div>
      </div>
    </section>
    <section class="intro-strip"><div class="wrap strip-inner"><span>PERSONALIZED CARE</span><i></i><span>NATURAL LOOKING GOALS</span><i></i><span>FOREST HILLS, NEW YORK</span></div></section>
    <section class="content-section wrap" id="about"><div class="section-heading"><div class="eyebrow">THE EVOLLON APPROACH</div><h2>Beauty that begins <em>with you.</em></h2><p>{escape(d['description'])}</p></div><div class="steps">{benefits}</div></section>
    <section class="consult-section" id="consultation"><div class="wrap consult-grid"><div class="consult-copy"><div class="eyebrow">LET'S TALK</div><h2>Your next step starts <em>here.</em></h2><p>Have a question about {escape(d['name'])}? Share your details and Evollon will be in touch.</p><div class="contact-line"><span aria-hidden="true">⌖</span><div><strong>Visit us in Forest Hills</strong><br>105-09 Metropolitan Ave, Ste 2<br>Forest Hills, NY 11375<br><a href="tel:+13477409508">347-740-9508</a> · <a href="mailto:info@evollon.com">info@evollon.com</a></div></div></div><form class="form-card" id="lead-form" name="{form_name}" method="POST" data-netlify="true" aria-label="Ask about {escape(d['name'])}"><input type="hidden" name="form-name" value="{form_name}"><input type="hidden" name="treatment" value="{escape(d['name'])}"><input type="hidden" name="offer" value="{escape(offer_value)}"><div class="form-title">{escape(form_heading)}<span>Complete the short form and an Evollon team member will contact you within one business day.</span></div><label for="full-name">Full name <span class="required">*</span></label><input id="full-name" name="name" autocomplete="name" required placeholder="Full name">{email_field}<label for="phone">Phone <span class="required">*</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required placeholder="Phone"><label class="consent-option" for="contact-consent"><input id="contact-consent" name="contact-consent" type="checkbox" value="Agreed" required><span>I agree that Evollon may call or text me at the number provided about this request and appointment scheduling. Message and data rates may apply. Reply STOP to opt out. Consent is not a condition of purchase. <span class="required">*</span></span></label><label class="consent-option" for="marketing-consent"><input id="marketing-consent" name="marketing-consent" type="checkbox" value="Agreed"><span>Yes, I would also like to receive occasional promotional texts and emails from Evollon. This is optional, and I can unsubscribe at any time.</span></label><button class="button button-primary submit" type="submit">{escape(submit_text)}</button><p class="form-fine">Evollon uses your information to respond to this request. Read the <a href="https://evollon.com/privacy-policy/" target="_blank" rel="noopener noreferrer">Privacy Policy</a> to learn what is collected, how it is used, who may receive it, and how to contact Evollon about your data.</p><div class="form-result" id="form-result" role="alert" hidden></div></form></div></section>
{treatment_video}
    <section class="trust-section"><div class="wrap trust-wrap"><div class="trust-heading"><div class="eyebrow">THE EVOLLON EXPERIENCE</div><h2>Why Evollon?</h2>{provider_trust}<div class="google-profile"><div class="google-profile-top"><strong>Evollon Medspa &amp; Wellness</strong></div><div><span class="google-g" aria-label="Google">G</span><b>5.0</b> <span class="stars" aria-label="5 out of 5 stars">★★★★★</span> <span>48 Google reviews</span></div><small>Medical spa in New York</small></div></div><div class="review-grid">{review_cards}</div></div></section>
    <section class="evollon-gallery" aria-label="Evollon Med Spa treatment experience"><div class="wrap gallery-wrap"><img src="{asset_prefix}assets/evollon-treatment.webp" alt="Evollon Med Spa provider providing a facial treatment" width="1100" height="629" loading="lazy"><img src="{asset_prefix}assets/evollon-wellness.webp" alt="Evollon Med Spa provider attending to a client in a treatment room" width="1100" height="629" loading="lazy"></div></section>
    <section class="faq-section wrap"><div class="section-heading"><div class="eyebrow">GOOD TO KNOW</div><h2>Questions? <em>Let's talk.</em></h2></div><div class="faq-list">{faqs}</div></section>
    <section class="visit-section"><div class="wrap visit-grid"><div><div class="eyebrow">COME SEE US</div><h2>Close to home. <em>Here for you.</em></h2><p>Evollon Med Spa &amp; Wellness<br>105-09 Metropolitan Ave, Ste 2<br>Forest Hills, NY 11375</p></div><div class="map-frame"><iframe title="Map to Evollon Medspa &amp; Wellness in Forest Hills" src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3024.354883348977!2d-73.84796709999999!3d40.7102035!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x89c2611bed01b693%3A0x5cf9bf13c8db38a0!2sEvollon%20Medspa%20%26%20Wellness!5e0!3m2!1sen!2sca!4v1796400529508!5m2!1sen!2sca" width="600" height="450" style="border:0;" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div></div></section>
{related_section}  </main>
  <footer><div class="wrap footer-inner"><div><span class="wordmark">EVOLLON <small>MED SPA &amp; WELLNESS</small></span><p>105-09 Metropolitan Ave, Ste 2, Forest Hills, NY 11375<br><a href="tel:+13477409508">347-740-9508</a> · <a href="mailto:info@evollon.com">info@evollon.com</a></p></div></div><div class="wrap footer-bottom"><a href="https://evollon.com/privacy-policy/" target="_blank" rel="noopener noreferrer">Privacy Policy</a><br>© Evollon Med Spa &amp; Wellness. Treatment suitability and results vary. Consultation information does not replace medical advice.</div></footer>
  <dialog class="thanks-dialog" id="thanks-dialog" aria-labelledby="thanks-title" aria-describedby="thanks-message"><h2 id="thanks-title">Thanks—your request has been received.</h2><p id="thanks-message">An Evollon team member will call or text you, usually within one business day. For immediate assistance, call <a href="tel:+13477409508">347-740-9508</a>.</p><button class="button button-primary" id="thanks-close" type="button">Close</button></dialog>
  <div class="sticky-cta is-hidden" id="sticky-cta">{sticky_offer}</div>
</body>
</html>'''


for key, offer in OFFERS.items():
    output = ROOT / offer["file"]
    output.parent.mkdir(parents=True, exist_ok=True)
    today = date.today()
    page = render(key, offer)
    page = page.replace(CURRENT_MONTH_END, f'<span data-current-month-end>{monthrange(today.year, today.month)[1]}</span>')
    page = page.replace(CURRENT_MONTH, f'<span data-current-month>{today.strftime("%B")}</span>')
    output.write_text(page, encoding="utf-8")
    print(f"Wrote {offer['file']}")
