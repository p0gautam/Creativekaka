"""Travel page additions: a simple bookings calculator and a free enquiry check.

Adds to the travel page:
  - hero button and trust line for the free enquiry check
  - a simple "missed bookings" calculator (after the problem section)
  - a "free enquiry check" section with a sample report
  - an FAQ about the free enquiry check

Usage:
  python build_test_travel.py   rebuild senepol-media/travel.html from before-purple-cow/travel.html
It always starts from the backup, so it can be re-run safely.
"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / 'senepol-media'
BACKUP = ROOT / 'before-purple-cow' / 'travel.html'


def swap(html, old, new, count=1):
    assert html.count(old) == count, f'expected {count}x: {old[:70]!r} (found {html.count(old)})'
    return html.replace(old, new)


CSS = r"""
<style>
/* Travel page: missed bookings calculator + free enquiry check */
.calc-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;margin-top:40px;align-items:start}
.calc-card{background:#fff;border:1px solid #e9e9f0;border-radius:6px;padding:26px}
.calc-field+.calc-field{margin-top:20px}
.calc-field label{display:flex;justify-content:space-between;gap:12px;font-size:14px;font-weight:500;color:#171717}
.calc-field output{font-weight:600;color:#4338ca;white-space:nowrap}
.calc-field input{width:100%;margin-top:10px;accent-color:#4338ca;cursor:pointer}
.calc-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.calc-stats div{border:1px solid #e9e9f0;border-radius:6px;padding:16px;background:#fff}
.calc-stats small{display:block;font-size:12px;color:#737373;line-height:1.4}
.calc-stats b{display:block;font-size:24px;font-weight:600;letter-spacing:-.03em;color:#171717;margin-top:6px}
.calc-result{margin-top:12px;padding:20px 22px;border-left:3px solid #4338ca;background:#eef1fd;border-radius:0 6px 6px 0;font-size:16px;line-height:1.6;color:#171717}
.calc-result b{color:#4338ca}
.calc-note{font-size:12px;color:#737373;margin-top:12px}
.calc-btn{display:inline-block;margin-top:18px;background:#4338ca;color:#fff;padding:13px 22px;font-size:14px;font-weight:500;border-radius:2px;transition:background .2s}
.calc-btn:hover{background:#171717}

.check-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;margin-top:40px;align-items:start}
.check-steps{list-style:none;margin:0;padding:0;display:grid;gap:22px}
.check-steps li{display:grid;grid-template-columns:36px 1fr;gap:14px}
.check-steps .num{width:36px;height:36px;border-radius:50%;background:#eef1fd;color:#4338ca;display:grid;place-items:center;font-weight:600;font-size:14px}
.check-steps h3{font-size:17px;font-weight:600;color:#171717}
.check-steps p{font-size:14px;line-height:1.6;color:#525252;margin-top:3px}
.check-note{margin-top:24px;font-size:14px;color:#525252}
.check-expect{margin-top:20px;padding:16px 18px;border-left:3px solid #4338ca;background:#eef1fd;border-radius:0 6px 6px 0;font-size:14px;line-height:1.6;color:#171717}
.check-small{font-size:12px;color:#737373;margin-top:10px}
.report{background:#fff;border:1px solid #e9e9f0;border-radius:6px;padding:24px}
.report small{font-size:12px;color:#737373;text-transform:uppercase;letter-spacing:.12em}
.report h3{font-size:18px;font-weight:600;color:#171717;margin-top:6px}
.report ul{list-style:none;margin:16px 0 0;padding:0}
.report li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-top:1px solid #e9e9f0;font-size:14px}
.report li span{color:#525252}
.report li b{font-weight:600;text-align:right}
.report .red{color:#dc2626}.report .amber{color:#b45309}
.report-fix{margin-top:8px;padding:14px 16px;background:#f4f4ef;border-radius:4px;font-size:14px;line-height:1.6;color:#171717}
.report-cap{font-size:12px;color:#737373;margin-top:10px}

@media(max-width:900px){.calc-grid,.check-grid{grid-template-columns:1fr;gap:28px}}
@media(max-width:560px){.calc-card,.report{padding:20px}.calc-stats{grid-template-columns:1fr 1fr}.calc-stats div:last-child{grid-column:1/-1}}
</style>
"""

CALC = r"""
<!-- CALCULATOR: MISSED BOOKINGS -->
<section class="max-w-[1360px] mx-auto px-6 md:px-12 py-20 md:py-28 border-b border-[#E9E9F0]" id="calculator">
<div class="max-w-2xl">
<span class="block text-xs uppercase tracking-[0.16em] font-medium text-[#737373] mb-4">Quick calculator</span>
<h2 class="text-3xl md:text-4xl font-medium tracking-tight text-[#171717]">How many bookings are you missing?</h2>
<p class="text-base md:text-lg text-[#525252] mt-4 leading-relaxed">Enter your monthly numbers to see how many enquiries never turn into a conversation.</p>
</div>
<div class="calc-grid">
<form class="calc-card" onsubmit="return false">
<div class="calc-field"><label for="c-enq">Enquiries per month <output id="c-enq-o"></output></label><input type="range" id="c-enq" min="20" max="2000" step="10" value="300"/></div>
<div class="calc-field"><label for="c-talk">Enquiries your team speaks to <output id="c-talk-o"></output></label><input type="range" id="c-talk" min="10" max="100" step="1" value="55"/></div>
<div class="calc-field"><label for="c-book">Of those, how many book <output id="c-book-o"></output></label><input type="range" id="c-book" min="1" max="50" step="1" value="7"/></div>
<div class="calc-field"><label for="c-val">Average booking value <output id="c-val-o"></output></label><input type="range" id="c-val" min="10000" max="500000" step="5000" value="85000"/></div>
</form>
<div aria-live="polite">
<div class="calc-stats">
<div><small>Bookings per month</small><b id="c-bookings"></b></div>
<div><small>Enquiries not spoken to</small><b id="c-missed"></b></div>
<div><small>Revenue per month</small><b id="c-rev"></b></div>
</div>
<p class="calc-result">If your team spoke to 10 more out of every 100 enquiries, that's about <b id="c-extra-bk"></b> more bookings, or <b id="c-extra-rev"></b> more a month.</p>
<p class="calc-note">This is a rough estimate based on the numbers you enter.</p>
<a class="calc-btn" href="#enquiry-check" data-cta="calc_to_check">Get a free enquiry check</a>
</div>
</div>
</section>
"""

CHECK = r"""
<!-- FREE ENQUIRY CHECK -->
<section class="max-w-[1360px] mx-auto px-6 md:px-12 py-20 md:py-28 border-b border-[#E9E9F0]" id="enquiry-check">
<div class="max-w-2xl">
<span class="block text-xs uppercase tracking-[0.16em] font-medium text-[#737373] mb-4">Free enquiry check</span>
<h2 class="text-3xl md:text-4xl font-medium tracking-tight text-[#171717]">We'll enquire with you like a real customer.</h2>
<p class="text-base md:text-lg text-[#525252] mt-4 leading-relaxed">Then we tell you how quickly your team replied, how good the quote was, and what to improve. It's free.</p>
</div>
<div class="check-grid">
<div>
<ol class="check-steps">
<li><span class="num">1</span><div><h3>Tell us where you get enquiries</h3><p>Website, WhatsApp, Instagram or phone.</p></div></li>
<li><span class="num">2</span><div><h3>We send an enquiry</h3><p>We ask about one of your trips, just like a customer would, and note every reply for 7 days.</p></div></li>
<li><span class="num">3</span><div><h3>You get a short report</h3><p>What went well, what didn't, and what to fix first.</p></div></li>
</ol>
<p class="check-note">Your team won't know it's us, so you see how they normally reply.</p>
<div class="check-expect"><b>What to expect.</b> Most travel campaigns need ₹50,000–60,000 a month across Meta and Google. Cost per lead is usually ₹50–120, depending on the destination and package.</div>
<a class="calc-btn" href="#contact" data-cta="check_apply">Apply for a free check</a>
<p class="check-small">For travel businesses with an ad budget of ₹50,000+ a month.</p>
</div>
<div>
<div class="report">
<small>Sample report</small>
<h3>Enquiry: Kashmir trip, 4 adults, March</h3>
<ul>
<li><span>First reply</span><b class="red">3 hours later</b></li>
<li><span>Missed call</span><b class="red">No message after</b></li>
<li><span>Quote</span><b class="amber">Sent, but not personalised</b></li>
<li><span>Follow-up</span><b class="red">None in 7 days</b></li>
</ul>
<p class="report-fix"><b>What to fix first:</b> reply within 15 minutes on WhatsApp, and follow up at least twice after sending a quote.</p>
</div>
<p class="report-cap">Example only.</p>
</div>
</div>
</section>
"""

JS = r"""
<script>
/* Missed bookings calculator + free enquiry check form */
(()=>{
const $=id=>document.getElementById(id);
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
const short=n=>n>=1e7?'₹'+(n/1e7).toFixed(2)+' Cr':n>=1e5?'₹'+(n/1e5).toFixed(1)+' L':inr(n);
function calc(){
 const enq=+$('c-enq').value,talk=+$('c-talk').value/100,book=+$('c-book').value/100,val=+$('c-val').value;
 $('c-enq-o').textContent=enq.toLocaleString('en-IN');
 $('c-talk-o').textContent=Math.round(talk*100)+'%';
 $('c-book-o').textContent=Math.round(book*100)+'%';
 $('c-val-o').textContent=inr(val);
 const bookings=enq*talk*book;
 const extra=enq*(Math.min(1,talk+.1)-talk)*book;
 $('c-bookings').textContent=Math.round(bookings).toLocaleString('en-IN');
 $('c-missed').textContent=Math.round(enq*(1-talk)).toLocaleString('en-IN');
 $('c-rev').textContent=short(bookings*val);
 $('c-extra-bk').textContent=extra<10?+extra.toFixed(1):Math.round(extra);
 $('c-extra-rev').textContent=short(extra*val);
}
['c-enq','c-talk','c-book','c-val'].forEach(id=>$(id).addEventListener('input',calc));calc();
})();
</script>
"""

FAQ = '''<details class="group py-6 cursor-pointer">
<summary class="flex items-center justify-between font-medium text-lg text-[#171717]">
<span>Is the enquiry check really free?</span>
<span class="text-xl text-[#737373] group-open:rotate-45 transition-transform duration-200">+</span>
</summary>
<p class="text-sm md:text-base text-[#525252] mt-4 leading-relaxed pr-8">
            Yes, for travel businesses with an ad budget of ₹50,000 or more a month. We send your business an enquiry like a normal customer, track the replies for 7 days, and share a short report with you. There's no obligation.
          </p>
</details>
'''


def transform(src):
    html = swap(src, '<meta property="og:description" content="We connect your ads, enquiries and CRM so you know which campaigns create real bookings."/>',
                '<meta property="og:description" content="We contact your business like a real customer, show you where bookings are lost, then fix it with ads, tracking and follow-up."/>')
    html = swap(html, '</head>', CSS + '</head>')

    # Hero
    html = swap(html, 'We do paid media.<br/>Only for travel brands.',
                'We’ll enquire as your next traveller.<br/>Then fix what we find.')
    html = swap(html, 'Meta Ads, Google Ads, creative strategy and conversion tracking for travel companies looking to generate better enquiries and more bookings.',
                'We start by sending your team an enquiry, like a real customer, to see how they reply. Then we run Meta Ads, Google Ads, tracking and follow-up to get you more bookings.')
    html = swap(html, '''data-cta="hero_book_call" href="#contact">
            Book a Free Strategy Call''', '''data-cta="hero_check" href="#enquiry-check">
            Get a Free Enquiry Check''')
    html = swap(html, '<span><span aria-hidden="true" class="material-symbols-outlined">check_circle</span>Travel brands only</span>',
                '<span><span aria-hidden="true" class="material-symbols-outlined">check_circle</span>Travel brands only</span>\n<span><span aria-hidden="true" class="material-symbols-outlined">check_circle</span>We check your follow-up, not just your ads</span>')

    # Problem section now points at the calculator
    html = swap(html, '<a data-cta="problem_see_how" href="#approach">See how it works</a>',
                '<a data-cta="problem_to_calc" href="#calculator">Check your numbers</a>')

    # New sections after the problem section
    html = swap(html, '<!-- SECTION 04: SERVICES -->', CALC + CHECK + '<!-- SECTION 04: SERVICES -->')

    # Mid-page band and sticky mobile button
    html = swap(html, '<p>Book a free strategy call. We’ll review your ads, tracking and lead follow-up, and tell you exactly what we’d fix first — no obligation.</p>',
                '<p>Start with a free enquiry check. We contact you like a real customer and show you what to fix first. No obligation.</p>')
    html = swap(html, '<a class="btn-light" data-cta="band_book_call" href="#contact">Book a Free Strategy Call</a>',
                '<a class="btn-light" data-cta="band_check" href="#enquiry-check">Get a Free Enquiry Check</a>')
    html = swap(html, '<a class="m-primary" data-cta="mobile_book_call" href="#contact">Book Free Call</a>',
                '<a class="m-primary" data-cta="mobile_check" href="#enquiry-check">Free Enquiry Check</a>')

    # FAQ, right before "Who owns the ad accounts"
    anchor = '<details class="group py-6 cursor-pointer">\n<summary class="flex items-center justify-between font-medium text-lg text-[#171717]">\n<span>Who owns the ad accounts and data?</span>'
    html = swap(html, anchor, FAQ + anchor)

    html = swap(html, '</body>', JS + '</body>')
    return html


if __name__ == '__main__':
    # travel.html is now built by qualify_site.py (it adds the qualification form on top of this).
    import runpy
    runpy.run_path(str(ROOT / 'qualify_site.py'), run_name='__main__')
