"""Make the site selective: say who we work with and qualify enquiries.

- Contact forms (home, travel, real estate) ask business type / ad budget /
  leads per day / decision-maker. site.js shows a polite "not the right fit yet"
  message for budgets below ₹50,000 or industries we don't serve.
- Travel: built by build_test_travel.py, then qualified here.
- Real estate: simple site-visit calculator + Free Site Visit Check.
- Home: leads with tour & travel; free check replaces the account review.
- About: industries trimmed to travel, real estate and clinics.
- Footer on every page: who we work with.

Reads originals from before-qualified/ (travel from before-purple-cow/), so it is safe to re-run:
  python qualify_site.py
"""
from pathlib import Path
import build_test_travel as travel

ROOT = Path(__file__).parent
SITE = ROOT / 'senepol-media'
BK = ROOT / 'before-qualified'
swap = travel.swap

FOOTER_OLD = '<p>Paid media &amp; media production.</p>'
FOOTER_NEW = FOOTER_OLD + '<p class="footer-fit">We work with tour &amp; travel companies, real estate businesses and clinics.</p>'
FIT_CSS = '<style>.footer-fit{margin-top:6px;font-size:13px;opacity:.75}.focus-tag{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#4338ca;background:#eef1fd;padding:5px 9px;border-radius:3px;margin-bottom:10px}</style>'

FORM_INTRO = '<p class="form-description">A few quick questions help us check we’re the right fit before we talk.</p>'
WA_CONFIRM = '<a id="form-wa" href="https://wa.me/917073059882" target="_blank" rel="noopener">Continue on WhatsApp</a></div>'
UNFIT = ('<div class="form-success form-unfit" id="form-unfit" role="status" aria-live="polite" tabindex="-1">'
         '<strong>Thanks for your interest.</strong><p></p></div>')


def qual_fields(home=False):
    type_field = ''
    no_ads = ''
    if home:
        type_field = ('<div class="field"><label for="biz_type">Business type *</label><select id="biz_type" name="biz_type" required>'
                      '<option value="">Select</option><option>Tour &amp; travel</option><option>Real estate</option>'
                      '<option>Clinic (dental, physiotherapy, hair)</option><option>Media production project</option>'
                      '<option data-unfit="type">Something else</option></select></div>')
        no_ads = '<option>Not running ads (media production only)</option>'
    return (type_field +
            '<div class="form-row"><div class="field"><label for="ad_budget">Monthly ad budget *</label><select id="ad_budget" name="ad_budget" required>'
            '<option value="">Select</option><option data-unfit="budget">Below ₹50,000</option>'
            '<option>₹50,000 – ₹1 lakh</option><option>Above ₹1 lakh</option>' + no_ads + '</select></div>'
            '<div class="field"><label for="leads_day">Leads needed per day</label><select id="leads_day" name="leads_day">'
            '<option value="">Select</option><option>Up to 10</option><option>10 – 30</option><option>More than 30</option>'
            '<option>Not sure yet</option></select></div></div>'
            '<div class="field"><label for="decision">Are you the decision-maker? *</label><select id="decision" name="decision" required>'
            '<option value="">Select</option><option>Yes</option><option>No, but I’ll involve them</option></select></div>')


def qualify_form(html, home=False):
    html = swap(html, '<div class="field"><label for="message">', qual_fields(home) + '<div class="field"><label for="message">')
    html = swap(html, WA_CONFIRM, WA_CONFIRM + UNFIT)
    return html


def common(html):
    html = swap(html, FOOTER_OLD, FOOTER_NEW)
    html = swap(html, '</head>', FIT_CSS + '</head>')
    return html


# ---------------- travel ----------------
def build_travel():
    html = travel.transform((ROOT / 'before-purple-cow' / 'travel.html').read_text(encoding='utf-8'))
    html = swap(html, '<h3 class="form-heading">Plan your next campaign</h3>', '<h3 class="form-heading">Apply for a free enquiry check</h3>' + FORM_INTRO)
    html = qualify_form(html)
    html = swap(html, 'Tell us where you are today and where you want to go. We\'ll review your current destinations, lead channels, and provide clear recommendations.',
                'Tell us about your business and what you sell. Tour &amp; travel is our main focus, and we work best with businesses spending ₹50,000+ a month on ads.')
    return common(html)


# ---------------- real estate ----------------
RE_CALC = r"""
<!-- CALCULATOR: MISSED SITE VISITS -->
<section class="max-w-[1360px] mx-auto px-6 md:px-12 py-20 md:py-28 border-b border-[#E9E9F0]" id="calculator">
<div class="max-w-2xl">
<span class="block text-xs uppercase tracking-[0.16em] font-medium text-[#737373] mb-4">Quick calculator</span>
<h2 class="text-3xl md:text-4xl font-medium tracking-tight text-[#171717]">How many site visits are you missing?</h2>
<p class="text-base md:text-lg text-[#525252] mt-4 leading-relaxed">Enter your monthly numbers to see how many enquiries never turn into a conversation.</p>
</div>
<div class="calc-grid">
<form class="calc-card" onsubmit="return false">
<div class="calc-field"><label for="r-enq">Enquiries per month <output id="r-enq-o"></output></label><input type="range" id="r-enq" min="20" max="2000" step="10" value="200"/></div>
<div class="calc-field"><label for="r-talk">Enquiries your team speaks to <output id="r-talk-o"></output></label><input type="range" id="r-talk" min="10" max="100" step="1" value="50"/></div>
<div class="calc-field"><label for="r-visit">Of those, how many visit the site <output id="r-visit-o"></output></label><input type="range" id="r-visit" min="1" max="60" step="1" value="15"/></div>
</form>
<div aria-live="polite">
<div class="calc-stats">
<div><small>Site visits per month</small><b id="r-visits"></b></div>
<div><small>Enquiries not spoken to</small><b id="r-missed"></b></div>
<div><small>Spoken to</small><b id="r-spoken"></b></div>
</div>
<p class="calc-result">If your team spoke to 10 more out of every 100 enquiries, that's about <b id="r-extra"></b> more site visits a month.</p>
<p class="calc-note">This is a rough estimate based on the numbers you enter.</p>
<a class="calc-btn" href="#site-visit-check" data-cta="calc_to_check">Get a free site visit check</a>
</div>
</div>
</section>
"""

RE_CHECK = r"""
<!-- FREE SITE VISIT CHECK -->
<section class="max-w-[1360px] mx-auto px-6 md:px-12 py-20 md:py-28 border-b border-[#E9E9F0]" id="site-visit-check">
<div class="max-w-2xl">
<span class="block text-xs uppercase tracking-[0.16em] font-medium text-[#737373] mb-4">Free site visit check</span>
<h2 class="text-3xl md:text-4xl font-medium tracking-tight text-[#171717]">We'll enquire about your project like a real buyer.</h2>
<p class="text-base md:text-lg text-[#525252] mt-4 leading-relaxed">Then we tell you how fast your team called, whether they offered a site visit, and what to improve. It's free.</p>
</div>
<div class="check-grid">
<div>
<ol class="check-steps">
<li><span class="num">1</span><div><h3>Tell us which project to check</h3><p>And where you get enquiries: ads, website, WhatsApp or phone.</p></div></li>
<li><span class="num">2</span><div><h3>We enquire as a buyer</h3><p>We ask about the project and try to book a site visit, then note every call and message for 7 days.</p></div></li>
<li><span class="num">3</span><div><h3>You get a short report</h3><p>What went well, what didn't, and what to fix first.</p></div></li>
</ol>
<p class="check-note">Your team won't know it's us, so you see how they normally handle buyers.</p>
<a class="calc-btn" href="#contact" data-cta="check_apply">Apply for a free check</a>
<p class="check-small">For real estate businesses with an ad budget of ₹50,000+ a month.</p>
</div>
<div>
<div class="report">
<small>Sample report</small>
<h3>Enquiry: 2 BHK apartment, budget ₹60–70 lakh</h3>
<ul>
<li><span>First call</span><b class="red">Next day</b></li>
<li><span>Project details</span><b class="amber">Brochure only, no price</b></li>
<li><span>Site visit</span><b class="red">Not offered</b></li>
<li><span>Follow-up</span><b class="red">One call in 7 days</b></li>
</ul>
<p class="report-fix"><b>What to fix first:</b> call within the hour, share the price range, and offer a site visit slot on the first call.</p>
</div>
<p class="report-cap">Example only.</p>
</div>
</div>
</section>
"""

RE_JS = r"""
<script>
(()=>{
const $=id=>document.getElementById(id);
function calc(){
 const enq=+$('r-enq').value,talk=+$('r-talk').value/100,visit=+$('r-visit').value/100;
 $('r-enq-o').textContent=enq.toLocaleString('en-IN');
 $('r-talk-o').textContent=Math.round(talk*100)+'%';
 $('r-visit-o').textContent=Math.round(visit*100)+'%';
 const spoken=enq*talk,visits=spoken*visit,extra=enq*(Math.min(1,talk+.1)-talk)*visit;
 $('r-visits').textContent=Math.round(visits).toLocaleString('en-IN');
 $('r-missed').textContent=Math.round(enq-spoken).toLocaleString('en-IN');
 $('r-spoken').textContent=Math.round(spoken).toLocaleString('en-IN');
 $('r-extra').textContent=extra<10?+extra.toFixed(1):Math.round(extra);
}
['r-enq','r-talk','r-visit'].forEach(id=>$(id).addEventListener('input',calc));calc();
})();
</script>
"""

RE_FAQ = '''<details class="group py-6 cursor-pointer">
<summary class="flex items-center justify-between font-medium text-lg text-[#171717]">
<span>Is the site visit check really free?</span>
<span class="text-xl text-[#737373] group-open:rotate-45 transition-transform duration-200">+</span>
</summary>
<p class="text-sm md:text-base text-[#525252] mt-4 leading-relaxed pr-8">
            Yes, for real estate businesses with an ad budget of ₹50,000 or more a month. We enquire about your project like a normal buyer, track the calls and messages for 7 days, and share a short report with you. There's no obligation.
          </p>
</details>
'''


def build_real_estate():
    html = (BK / 'real-estate.html').read_text(encoding='utf-8')
    html = swap(html, '</head>', travel.CSS + '</head>')
    html = swap(html, '''data-cta="hero_book_call" href="#contact">
            Book a Free Strategy Call''', '''data-cta="hero_check" href="#site-visit-check">
            Get a Free Site Visit Check''')
    html = swap(html, '<a data-cta="problem_see_how" href="#approach">See how it works</a>',
                '<a data-cta="problem_to_calc" href="#calculator">Check your numbers</a>')
    html = swap(html, '<!-- SECTION 04: SERVICES -->', RE_CALC + RE_CHECK + '<!-- SECTION 04: SERVICES -->')
    html = swap(html, '<p>Book a free strategy call. We’ll review your ads, tracking and lead follow-up, and tell you exactly what we’d fix first — no obligation.</p>',
                '<p>Start with a free site visit check. We enquire like a real buyer and show you what to fix first. No obligation.</p>')
    html = swap(html, '<a class="btn-light" data-cta="band_book_call" href="#contact">Book a Free Strategy Call</a>',
                '<a class="btn-light" data-cta="band_check" href="#site-visit-check">Get a Free Site Visit Check</a>')
    html = swap(html, '<a class="m-primary" data-cta="mobile_book_call" href="#contact">Book Free Call</a>',
                '<a class="m-primary" data-cta="mobile_check" href="#site-visit-check">Free Site Visit Check</a>')
    anchor = '<details class="group py-6 cursor-pointer">\n<summary class="flex items-center justify-between font-medium text-lg text-[#171717]">\n<span>Who owns the ad accounts and data?</span>'
    html = swap(html, anchor, RE_FAQ + anchor)
    html = swap(html, '<h3 class="form-heading">Tell us about your project</h3>', '<h3 class="form-heading">Apply for a free site visit check</h3>' + FORM_INTRO)
    html = qualify_form(html)
    html = swap(html, '</body>', RE_JS + '</body>')
    return common(html)


# ---------------- home ----------------
def build_home():
    html = (BK / 'index.html').read_text(encoding='utf-8')
    tick = '<span class="material-symbols-outlined" aria-hidden="true">check_circle</span>'
    html = swap(html,
        '<span class="eyebrow hero-pill">Paid media &amp; media production</span><h1>Turn the right attention<br> into <span>your next customer.</span></h1>',
        '<span class="eyebrow hero-pill">Paid media for tour &amp; travel</span><h1>More bookings for<br> <span>tour &amp; travel companies.</span></h1>')
    html = swap(html,
        '<p class="home-intro">Google Ads, Meta Ads, media production and a better journey from enquiry to sale. We help travel brands and real estate businesses connect campaigns, tracking and follow-up to what matters: bookings, site visits and sales.</p>',
        '<p class="home-intro">Meta Ads, Google Ads, tracking and follow-up that turn enquiries into confirmed trips. We also work with real estate businesses and clinics (dental, physiotherapy, hair), and make films and content through our production team.</p>')
    html = swap(html,
        '<a class="home-button" href="#contact">Book a Free Strategy Call</a><a class="home-button secondary" href="#services">Explore Our Services</a>',
        '<a class="home-button" href="#review">Get a Free Enquiry Check</a><a class="home-button secondary" href="/travel">Explore Travel Marketing</a>')
    html = swap(html,
        f'<div class="hero-trust"><span>{tick}Your ad accounts. Your data.</span><span>{tick}Industry-specific campaigns</span></div>',
        f'<div class="hero-trust"><span>{tick}Only travel, real estate &amp; clinics</span><span>{tick}For ad budgets of ₹50,000+ a month</span><span>{tick}Your ad accounts. Your data.</span></div>')
    html = swap(html,
        '<p>Specialist paid media for travel and real estate, with a dedicated production service for films, campaigns and content.</p>',
        '<p>Paid media for tour &amp; travel (our main focus), real estate and clinics, with a dedicated production service for films, campaigns and content.</p>')
    html = swap(html, '<div class="industry-body"><h3>Tours &amp; Travel</h3>',
                '<div class="industry-body"><span class="focus-tag">Our main focus</span><h3>Tours &amp; Travel</h3>')
    # Review panel becomes the free enquiry check
    html = swap(html,
        '<span class="eyebrow">A useful first conversation</span><h2>Know what to improve<br>before you spend more.</h2><p>Bring your current campaigns, a project launch or a destination you want to promote. We’ll help you identify the next practical step.</p><a class="home-button" href="#contact">Request a Free Account Review</a><span class="review-note">No obligation. A conversation about your business.</span>',
        '<span class="eyebrow">Free enquiry check</span><h2>We’ll enquire with you<br>like a real customer.</h2><p>Then we tell you how quickly your team replied, how clear your quote or details were, and what to fix first. Free for tour &amp; travel, real estate and clinic businesses with an ad budget of ₹50,000+ a month.</p><a class="home-button" href="#contact">Apply for a Free Check</a><span class="review-note">No obligation. Your team won’t know it’s us.</span>')
    html = swap(html,
        '<article><span class="material-symbols-outlined" aria-hidden="true">ads_click</span><div><h3>Campaign relevance</h3><p>Are your ads reaching people who are looking for what you sell?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">touch_app</span><div><h3>The enquiry experience</h3><p>Is the offer clear, and is it easy for the right people to get in touch?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">query_stats</span><div><h3>Tracking &amp; follow-up</h3><p>Can you follow an enquiry through to a booking, site visit or sale?</p></div></article>',
        '<article><span class="material-symbols-outlined" aria-hidden="true">schedule</span><div><h3>Reply time</h3><p>How long did your team take to reply?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">description</span><div><h3>Quote or details</h3><p>Was the price, itinerary, project or treatment explained clearly?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">replay</span><div><h3>Follow-up</h3><p>Did anyone follow up after the first reply?</p></div></article>')
    html = swap(html,
        '<p>We are an independent agency with dedicated travel marketing, real estate marketing and media production services.',
        '<p>We are an independent agency working with tour &amp; travel companies, real estate businesses and clinics, with a dedicated media production service.')
    html = swap(html,
        '<details><summary><span>Do you work with both travel and real estate businesses?</span><span aria-hidden="true">+</span></summary><p>Yes. Each has a dedicated service and enquiry process. Travel campaigns are planned around destinations and bookings; real estate campaigns are planned around projects, buyer qualification and site visits.</p></details>',
        '<details><summary><span>Which businesses do you work with?</span><span aria-hidden="true">+</span></summary><p>Tour &amp; travel companies (our main focus), real estate businesses, and clinics: dental, physiotherapy and hair. For ad campaigns, we work with businesses that can spend at least ₹50,000 a month on ads. We also take on media production projects.</p></details>')
    html = swap(html,
        'A new destination, a project launch, a film brief or campaigns that need a fresh look. Tell us a little about your business and what you need help with.',
        'A new destination, a project launch or a film brief. Answer a few quick questions so we can check we’re the right fit before we talk.')
    html = swap(html, '<p class="form-description">A few details are all we need to get started.</p>', FORM_INTRO)
    html = qualify_form(html, home=True)
    return common(html)


# ---------------- about ----------------
def build_about():
    html = (BK / 'about.html').read_text(encoding='utf-8')
    html = swap(html,
        '<h2>Different industries.<br>One focus: lead generation.</h2><p class="lead">Built for businesses where the customer journey starts with an enquiry, not an online checkout.</p>',
        '<h2>Three industries.<br>One focus: lead generation.</h2><p class="lead">We only work with businesses where the customer journey starts with an enquiry. Tour &amp; travel is our main focus.</p>')
    start = html.index('<article class="industry"><span class="num">03</span>')
    end_marker = '<span class="sub">Sales enquiries · product demos</span></article>'
    end = html.index(end_marker) + len(end_marker)
    clinics = ('<article class="industry"><span class="num">03</span><h3>Clinics</h3>'
               '<p>Dental clinics, physiotherapy centres and hair clinics.</p>'
               '<span class="sub">Patient enquiries · appointments</span></article>')
    html = html[:start] + clinics + html[end:]
    html = swap(html, '<h3>Tour &amp; Travel</h3><p>Tour operators',
                '<h3>Tour &amp; Travel</h3><span class="focus-tag">Our main focus</span><p>Tour operators')
    return common(html)


# ---------------- media production ----------------
MP_CSS = r"""<style>
.production-content .mp-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:36px}
.production-content .mp-card{border:1px solid #e9e6f3;border-radius:16px;padding:24px}
.production-content .mp-card h3{font-size:21px;margin-bottom:10px}
.production-content .mp-card p{color:#626272;line-height:1.75;font-size:14px}
.production-content .mp-card small{display:block;margin-top:14px;font-size:12px;color:#4338ca;font-weight:600}
.production-content .step small{display:block;margin-top:14px;font-size:12px;color:#4338ca;font-weight:600}
.production-content .process.five{grid-template-columns:repeat(5,1fr)}
.production-content .mp-note{margin-top:22px;font-size:14px;color:#626272}
.production-content .mp-cols{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:36px}
.production-content .mp-box{border:1px solid #e9e6f3;border-radius:16px;padding:28px}
.production-content .mp-box h3{font-size:23px;margin-bottom:16px}
.production-content .mp-box ul{list-style:none;margin:0;padding:0}
.production-content .mp-box li{padding:11px 0;border-top:1px solid #f0eef6;color:#3f3f4c;font-size:15px;line-height:1.6;display:flex;gap:10px}
.production-content .mp-box li:before{content:'';flex:0 0 7px;height:7px;border-radius:50%;background:#4338ca;margin-top:9px}
.production-content .mp-box li b{font-weight:600;color:#171724}
.production-content .mp-box p{font-size:13px;color:#737080;margin-top:14px}
.production-content .mp-faq{margin-top:28px;border-top:1px solid #e9e6f3}
.production-content .mp-faq details{border-bottom:1px solid #e9e6f3}
.production-content .mp-faq summary{padding:22px 0;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;font-size:18px;font-weight:500;color:#171724}
.production-content .mp-faq summary::-webkit-details-marker{display:none}
.production-content .mp-faq summary::after{content:'+';color:#4338ca;font-size:22px}
.production-content .mp-faq details[open] summary::after{content:'−'}
.production-content .mp-faq p{padding:0 0 22px;color:#626272;line-height:1.8;max-width:760px}
.production-content .mp-group{margin-top:40px}
.production-content .mp-group-head{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;padding-bottom:16px;border-bottom:1px solid #e9e6f3}
.production-content .mp-group-head h3{font-size:26px}
.production-content .mp-group .mp-cards{margin-top:20px}
.production-content .mp-chips{display:flex;flex-wrap:wrap;gap:8px}
.production-content .mp-chips span,.production-content .mp-trio span{font-size:12px;font-weight:600;color:#4338ca;background:#eef1fd;padding:6px 11px;border-radius:50px}
.production-content .mp-trio{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.production-content .mp-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.production-content .mp-stats div{border:1px solid #e9e6f3;border-radius:14px;padding:18px}
.production-content .mp-stats b{display:block;font-size:24px;font-weight:500;letter-spacing:-.03em;color:#171724}
.production-content .mp-stats small{display:block;margin-top:6px;font-size:12px;line-height:1.5;color:#737080}
.production-content .mp-quote-wrap{padding-top:20px;padding-bottom:20px}
.production-content .mp-quote{margin:0;padding:48px 40px;border-radius:18px;background:#f5f4f9;font-size:clamp(28px,3.4vw,44px);font-weight:500;letter-spacing:-.04em;line-height:1.2;color:#171724}
.production-content .mp-quote span{display:block;margin-top:12px;font-size:clamp(17px,1.6vw,21px);letter-spacing:-.01em;font-weight:400;color:#626272}
.production-content .mp-list{border-top:1px solid #e9e6f3}
.production-content .mp-list div{display:grid;grid-template-columns:220px 1fr auto;gap:24px;align-items:baseline;padding:20px 0;border-bottom:1px solid #e9e6f3}
.production-content .mp-list b{font-size:17px;font-weight:600;color:#171724}
.production-content .mp-list span{color:#4a4a58;line-height:1.7}
.production-content .mp-list small{font-size:12px;color:#4338ca;font-weight:600;white-space:nowrap}
@media(max-width:1000px){.production-content .process.five{grid-template-columns:1fr 1fr}.production-content .mp-cards{grid-template-columns:1fr 1fr}}
@media(max-width:640px){.production-content .process.five,.production-content .mp-cards,.production-content .mp-cols,.production-content .mp-stats{grid-template-columns:1fr}.production-content .mp-list div{grid-template-columns:1fr;gap:6px}.production-content .mp-quote{padding:30px 22px}.production-content .mp-box{padding:22px}.production-content .mp-faq summary{font-size:16px}}
</style>"""

MP_SERVICES = """<section id="services" class="wrap"><div class="sectiontop"><div><div class="eyebrow">What we make</div><h2>Videos and photos<br>for real business use.</h2></div><p class="copy">Each piece is planned for where it will be seen: an ad, a reel, your website or a sales meeting.</p></div>
<div class="mp-group"><div class="mp-group-head"><h3>Live action</h3><div class="mp-chips"><span>Ad films</span><span>Brand films</span><span>Reels</span><span>Walkthroughs</span><span>Testimonials</span><span>Photography</span></div></div><div class="mp-cards">
<article class="mp-card"><h3>Ad films</h3><p>15–60 second videos made for Meta and YouTube ads, with a strong opening, a clear message and a call to action.</p><small>Delivered in 9:16, 1:1 and 16:9</small></article>
<article class="mp-card"><h3>Brand &amp; company films</h3><p>1–3 minute films about your business, your team and what you do. For your website, YouTube and presentations.</p><small>Good for: trust and first impressions</small></article>
<article class="mp-card"><h3>Reels &amp; social content</h3><p>Short videos for Instagram and YouTube Shorts, shot in one go so you have content for several weeks.</p><small>Good for: a steady social presence</small></article>
<article class="mp-card"><h3>Real estate videos</h3><p>Project walkthroughs, sample flat tours, location and connectivity videos, and drone shots where permitted.</p><small>Good for: ads and site visit follow-up</small></article>
<article class="mp-card"><h3>Travel &amp; destination videos</h3><p>Package promos, destination films and traveller-style videos. Shot on location or edited from your footage and licensed stock.</p><small>Good for: travel ads and reels</small></article>
<article class="mp-card"><h3>Clinic videos</h3><p>Doctor introductions, treatment explainers and clinic tours. Patient stories are filmed only with written consent.</p><small>Good for: building patient trust</small></article>
<article class="mp-card"><h3>Photography</h3><p>Product, property, team and clinic photos for your website, ads and social pages.</p><small>Edited and ready to use</small></article>
</div></div>
<div class="mp-group"><div class="mp-group-head"><h3>Animation &amp; post-production</h3><div class="mp-chips"><span>2D animation</span><span>Motion graphics</span><span>Explainers</span><span>Logo animation</span><span>Editing</span><span>Subtitles</span><span>Colour</span></div></div><div class="mp-cards">
<article class="mp-card"><h3>Animation &amp; motion graphics</h3><p>Explainer videos, logo animations, text-based ads and titles when filming isn't practical.</p><small>No shoot needed</small></article>
<article class="mp-card"><h3>Editing only</h3><p>Already have footage? We edit it, add music, subtitles, voice-over and colour correction.</p><small>Good for: phone or old footage</small></article>
<article class="mp-card"><h3>Ad versions &amp; resizes</h3><p>One video turned into short cut-downs, different sizes and language subtitles, so you can test more ads.</p><small>Good for: ad testing</small></article>
</div></div></section>
<section class="wrap mp-quote-wrap"><blockquote class="mp-quote">Every business has a story.<br><span>We help you tell it clearly, in the few seconds people give you.</span></blockquote></section>"""

MP_INTRO = """<div class="eyebrow">Who we are</div><div><p class="lead">Hi. We’re a small production team that likes simple, honest work.</p><p class="copy">Our work is led by Raj Yadav, who has spent over 20 years in branding and video production. Around him is a trusted group of writers, directors, camera operators, editors, motion designers and voice-over artists. We bring in the right people for each project and budget. Because we also run ad campaigns, every video is planned for where it will be shown: Instagram, YouTube, Meta ads or your website.</p><div class="mp-trio"><span>Plain talk</span><span>Good craft</span><span>On time</span></div><div class="mp-stats"><div><b>20+</b><small>Years of Raj’s branding &amp; production experience</small></div><div><b>Script to screen</b><small>Writing, shoot, edit and delivery in one place</small></div><div><b>3</b><small>Industries we know well: travel, real estate, clinics</small></div></div></div>"""

MP_BRIEFS = """<section class="wrap" id="briefs"><div class="sectiontop"><div><div class="eyebrow">Example briefs</div><h2>What a project<br>can look like.</h2></div><p class="copy">Typical requests from the businesses we work with. These are examples to help you plan, not client work.</p></div><div class="mp-list">
<div><b>Travel company</b><span>Kashmir package launch: 1 ad film (30 sec) + 6 reels, shot over 2 days on location.</span><small>Live action</small></div>
<div><b>Tour operator</b><span>Destination reels from your own trip footage, edited with music, text and subtitles.</span><small>Editing</small></div>
<div><b>Real estate developer</b><span>Sample flat walkthrough, location and connectivity film, and drone shots of the site.</span><small>Live action</small></div>
<div><b>Real estate project</b><span>Animated floor plan and amenities explainer for ads and the sales office screen.</span><small>Animation</small></div>
<div><b>Dental clinic</b><span>Doctor introduction (60 sec), 3 treatment explainers and a clinic tour.</span><small>Live action</small></div>
<div><b>Hair clinic</b><span>Before-and-after style reels and patient stories, filmed with written consent.</span><small>Live action</small></div>
<div><b>Any business</b><span>One brand film cut into 15 sec, 30 sec and 60 sec ad versions in three sizes.</span><small>Ad versions</small></div>
</div></section>"""

MP_PROCESS = """<section class="wrap" id="approach"><div class="eyebrow">How a project runs</div><h2 style="margin-top:24px">From brief<br>to final files.</h2><div class="process five">
<div class="step"><b>01 /</b><h3>Brief</h3><p>A call to understand what the video is for, where it will run, your timeline and budget.</p><small>Day 1</small></div>
<div class="step"><b>02 /</b><h3>Quote &amp; script</h3><p>You get an itemised quote. Once approved, we write the script or storyboard and plan the shoot.</p><small>Usually 3–5 days</small></div>
<div class="step"><b>03 /</b><h3>Shoot</h3><p>Most ad films and reels need one shoot day. Bigger films may need more days or locations.</p><small>Usually 1–2 days</small></div>
<div class="step"><b>04 /</b><h3>Edit &amp; changes</h3><p>We share a first cut, then make your changes. The number of revision rounds is written in the quote.</p><small>Usually 5–10 days</small></div>
<div class="step"><b>05 /</b><h3>Delivery</h3><p>Final files in every size you need, ready to upload or use in ads.</p><small>Ready to post</small></div>
</div><p class="mp-note">Most projects take 2–4 weeks from brief to delivery. Urgent work is possible depending on the schedule.</p></section>
<section class="wrap" id="costs"><div class="eyebrow">Good to know</div><h2 style="margin-top:24px">What affects the cost,<br>and what you get.</h2><div class="mp-cols">
<div class="mp-box"><h3>What affects the cost</h3><ul>
<li><span><b>Length and number of videos.</b> One 30-second ad costs less than a set of ten reels.</span></li>
<li><span><b>Shoot days and locations.</b> Travel and stay outside the city are added to the quote.</span></li>
<li><span><b>People on screen.</b> Models, actors and voice-over artists.</span></li>
<li><span><b>Equipment.</b> Drone, studio, lighting or special camera hire.</span></li>
<li><span><b>Animation and graphics.</b> More detail takes more time.</span></li>
<li><span><b>Music.</b> Licensed tracks for ads and commercial use.</span></li>
</ul><p>You get an itemised quote before any work starts.</p></div>
<div class="mp-box"><h3>What you get</h3><ul>
<li><span><b>Vertical 9:16</b> for Reels, Shorts and Stories.</span></li>
<li><span><b>Square 1:1 and 4:5</b> for Instagram and Facebook feeds.</span></li>
<li><span><b>Wide 16:9</b> for YouTube, your website and presentations.</span></li>
<li><span><b>Subtitles</b> burned in or as a separate file.</span></li>
<li><span><b>Short cut-downs</b> of longer films for ads, if included in the quote.</span></li>
<li><span><b>Usage rights</b> for the final videos, agreed in the quote. Raw footage on request.</span></li>
</ul></div>
</div></section>
<section class="wrap" id="prepare"><div class="eyebrow">Before the shoot</div><h2 style="margin-top:24px">What we need<br>from you.</h2><div class="mp-cards">
<article class="mp-card"><h3>Your brand basics</h3><p>Logo, brand colours and fonts, and any videos or ads you liked or disliked.</p></article>
<article class="mp-card"><h3>The key message</h3><p>Your offer, price or package, and the one thing viewers should remember.</p></article>
<article class="mp-card"><h3>Location and people</h3><p>Access to the site, office or clinic, and the people who will appear on camera.</p></article>
</div></section>"""

MP_FAQ = """<section class="wrap" id="faq"><div class="eyebrow">Questions</div><h2 style="margin-top:24px">Frequently asked<br>questions.</h2><div class="mp-faq">
<details><summary>Can we hire you only for video, without ads?</summary><p>Yes. Media production is a separate service. If you also run ads with us, we plan the videos around your campaigns.</p></details>
<details><summary>Can you edit footage we already have?</summary><p>Yes. Send us your clips, including phone footage, and we will edit, add music, subtitles and colour correction.</p></details>
<details><summary>How many changes can we ask for?</summary><p>The number of revision rounds is written in the quote before we start, so there are no surprises later.</p></details>
<details><summary>Who owns the final video?</summary><p>Usage rights for the final videos are agreed in the quote. Raw footage can be shared on request.</p></details>
<details><summary>Do you travel for shoots?</summary><p>Yes. Travel and stay costs are added to the quote, so you see them before you approve.</p></details>
<details><summary>How much does a video cost?</summary><p>It depends on length, shoot days, locations, people on screen and equipment. Tell us what you need and your budget, and we will suggest what is possible within it.</p></details>
</div></section>"""


def cut_section(html, start_marker, new):
    start = html.index(start_marker)
    end = html.index('</section>', start) + len('</section>')
    return html[:start] + new + html[end:]


def build_media():
    html = (BK / 'media-production.html').read_text(encoding='utf-8')
    html = swap(html, '</head>', MP_CSS + '</head>')
    html = swap(html,
        '<p>We turn ideas into films, images and experiences that make people stop, feel and remember.</p><a class="pill" href="#work">Explore Our Work</a>',
        '<p>Ad films, brand films, property walkthroughs, reels and photography for businesses. Led by Raj Yadav, with over 20 years in branding and video production.</p><a class="pill" href="#services">See what we make</a>')
    html = swap(html,
        '<div class="eyebrow">Who we are</div><div><p class="lead">Curious minds. Thoughtful craft. A different way of seeing the world.</p><p class="copy">The media production service at Creative Kaka is built around storytelling. We bring strategy, writing, direction, design and production together to make work that has something to say. From the first conversation to the final frame, the idea comes first.</p></div>',
        MP_INTRO)
    html = swap(html,
        '<div class="eyebrow">Visual explorations</div><h2>Made to<br>be felt.</h2></div><p class="copy">A look at the worlds we can create, from human stories to striking product imagery.</p>',
        '<div class="eyebrow">Concept work</div><h2>The look<br>we aim for.</h2></div><p class="copy">Sample frames that show the style and quality we work towards.</p>')
    # Old process section -> what we make; old services accordion -> process, costs, preparation
    html = cut_section(html, '<section class="wrap reveal" id="approach">', MP_SERVICES + MP_BRIEFS)
    html = cut_section(html, '<section id="services" class="wrap" >', MP_PROCESS)
    html = swap(html,
        '<p class="copy">Writers, directors, cinematographers, designers, editors and curious creative minds. Different perspectives, one shared love of the craft.</p>',
        '<p class="copy">Big crews aren’t always better. We put together the right people for each project and budget, so you pay for what the video needs.</p>'
        '<div class="mp-chips" style="margin-top:20px"><span>Director</span><span>Scriptwriter</span><span>Camera operator</span><span>Drone pilot</span><span>Editor</span><span>Colourist</span><span>Motion designer</span><span>Sound &amp; music</span><span>Voice-over artist</span><span>Models &amp; actors</span></div>')
    html = swap(html, '<section class="w-full bg-[#121214] text-white py-24 md:py-32" id="contact">',
                MP_FAQ + '<section class="w-full bg-[#121214] text-white py-24 md:py-32" id="contact">')
    # Form: clearer formats and an optional budget question
    html = swap(html,
        '<option value="">Select a format</option><option>Brand film / TVC</option><option>Creative strategy &amp; scripting</option><option>Animation &amp; motion graphics</option><option>Social &amp; digital content</option><option>Post-production</option><option>Photography</option><option>Other / Not sure yet</option>',
        '<option value="">Select a format</option><option>Ad film for Meta / YouTube</option><option>Brand or company film</option><option>Reels &amp; social content</option><option>Real estate walkthrough</option><option>Travel / destination video</option><option>Clinic video</option><option>Photography</option><option>Animation &amp; motion graphics</option><option>Editing only</option><option>Other / Not sure yet</option>')
    html = swap(html, '<div class="field"><label for="message">Tell us about your project *</label>',
        '<div class="field"><label for="prod_budget">Approximate budget</label><select id="prod_budget" name="prod_budget"><option value="">Select</option><option>Under ₹25,000</option><option>₹25,000 – ₹1 lakh</option><option>₹1 lakh – ₹3 lakh</option><option>Above ₹3 lakh</option><option>Not sure yet</option></select></div>'
        '<div class="field"><label for="message">Tell us about your project *</label>')
    return common(html)


def build_footer_only(name):
    return common((BK / name).read_text(encoding='utf-8'))


if __name__ == '__main__':
    out = {
        'travel.html': build_travel(),
        'real-estate.html': build_real_estate(),
        'index.html': build_home(),
        'about.html': build_about(),
        'media-production.html': build_media(),
    }
    for name in ['contact.html', 'privacy-policy.html', 'cookie-policy.html',
                 'terms-of-use.html', 'disclaimer.html', 'cancellation-refund-policy.html']:
        out[name] = build_footer_only(name)
    for name, html in out.items():
        (SITE / name).write_text(html, encoding='utf-8')
        print('wrote', name)
