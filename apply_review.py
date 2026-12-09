from pathlib import Path
import re,shutil
root=Path('senepol-media');backup=Path('before-review-refinements');backup.mkdir(exist_ok=True)
for n in ['travel.html','real-estate.html','about.html','site.js','about.css','royal.css']:
 if not (backup/n).exists():shutil.copy2(root/n,backup/n)
for name in ['travel','real-estate']:
 p=root/(name+'.html');s=p.read_text(encoding='utf8');form=re.search(r'<form.*?</form>',s,re.S).group()
 firstrow=re.search(r'<div class="form-row">.*?</div></div>',form,re.S).group()
 tail=form[form.find('<input id="utm_source"'):]
 travel=name=='travel';title='Plan your next campaign' if travel else 'Tell us about your project'
 company='Travel company' if travel else 'Company name'
 label='What would you like to promote?' if travel else 'What are you looking to sell?'
 placeholder='Your destinations, packages and what you need help with.' if travel else 'Project location, property type and what you need help with.'
 simple=f'<form id="contact-form" class="enquiry-form service-form simple-service-form" data-context="{name} marketing"><h3 class="form-heading">{title}</h3>{firstrow}<div class="field"><label for="company">{company}</label><input id="company" name="company" type="text" placeholder="Company name" autocomplete="organization" maxlength="160"></div><div class="field"><label for="message">{label} *</label><textarea id="message" name="message" rows="3" maxlength="2500" placeholder="{placeholder}" required></textarea></div>{tail}'
 s=s.replace(form,simple);p.write_text(s,encoding='utf8')
p=root/'about.html';s=p.read_text(encoding='utf8')
people=re.search(r'<div class="people">(.*?)</div></div></section>',s,re.S)
articles=re.findall(r'<article class="person">.*?</article>',people.group(1),re.S)
assert len(articles)==2
s=s[:people.start(1)]+articles[1]+articles[0]+s[people.end(1):]
s=s.replace('01 / Our people','Our leadership').replace('Meet the people behind the work.','Experience that shapes the work.')
s=s.replace('<article class="person"><div class="portrait"><img src="/assets/raj','<article class="person raj-profile"><div class="portrait"><img src="/assets/raj')
s=s.replace('<article class="person"><div class="portrait"><img src="/assets/prasoon','<article class="person prasoon-profile"><div class="portrait"><img src="/assets/prasoon')
contact=re.search(r'<section[^>]*id="contact".*?</section>',s,re.S);footer=re.search(r'<footer.*?</footer>',contact.group(),re.S).group()
footer=re.sub(r'<details class="privacy-note">.*?</details>','',footer,flags=re.S)
s=s[:contact.start()]+footer+s[contact.end():]
s=s.replace('<div class="wrap end">','<div class="wrap end" id="contact">').replace('href="#contact">Get in touch','href="mailto:hello@senepolmedia.com">Email our team')
s=s.replace('Email our team ↗</a>','Email our team</a><a class="about-contact-secondary" href="https://wa.me/917073059882" target="_blank" rel="noopener">Talk on WhatsApp</a>')
s=s.replace('</main>\n\n<a aria-label','\n\n<a aria-label')
p.write_text(s,encoding='utf8')
p=root/'site.js';s=p.read_text(encoding='utf8');s=s.replace("const confirmation = document.querySelector('#form-confirm');","if (!form) return;\n  const confirmation = document.querySelector('#form-confirm');");p.write_text(s,encoding='utf8')
p=root/'royal.css';p.write_text(p.read_text(encoding='utf8')+'\n/* Shared service section alignment and shorter enquiry forms. */\n#services.home-wrap{width:100%;margin-inline:auto;box-sizing:border-box}.simple-service-form{box-shadow:none!important;gap:20px}.simple-service-form .form-heading{font-size:24px}.simple-service-form textarea{min-height:112px}.simple-service-form .form-row{grid-template-columns:repeat(2,minmax(0,1fr))}.simple-service-form .form-notice{font-size:11px;line-height:1.6}\n',encoding='utf8')
p=root/'about.css';p.write_text(p.read_text(encoding='utf8')+'''\n/* Editorial leadership profiles. */
.about-content .people{grid-template-columns:1fr;gap:36px}.about-content .person{display:grid;grid-template-columns:360px 1fr;gap:52px;align-items:center;padding:32px;border:1px solid #e9e8f0;border-radius:20px;background:#fff}.about-content .portrait{height:400px;margin:0;border-radius:12px}.about-content .bio{padding:12px 20px 12px 0}.about-content .bio h3{font-size:36px;margin-bottom:12px}.about-content .bio p{font-size:15px;line-height:1.85}.about-content .bio .role{font-size:12px;font-weight:700;letter-spacing:.04em;margin-bottom:24px}.about-content .prasoon-profile img{object-position:center 22%;transform:scale(1.1)}.about-content .raj-profile img{object-position:center 20%}.about-content #people>.wrap>.eyebrow,.about-content #people>.wrap>h2{text-align:center}.about-content #people>.wrap>h2{margin-bottom:40px}.about-page>.site-footer{max-width:1176px;margin:20px auto 0;padding:36px 24px}.about-contact-secondary{display:inline-flex;margin-left:20px;color:#4338ca;font-size:14px;font-weight:600}@media(max-width:900px){.about-content .person{grid-template-columns:260px 1fr;gap:28px;padding:24px}.about-content .portrait{height:350px}.about-content .bio{padding:0}.about-content .bio h3{font-size:30px}}@media(max-width:640px){.about-content .person{grid-template-columns:1fr;padding:18px;gap:26px}.about-content .portrait{height:370px}.about-content .bio{padding:0 4px}.about-content .bio p{font-size:14px}.about-contact-secondary{margin:18px 0 0;display:flex}.about-content #people>.wrap>h2{font-size:32px}}
''',encoding='utf8')
print('Applied all six requested refinements.')
