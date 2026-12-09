from pathlib import Path
import re, shutil
root=Path(__file__).parent/'senepol-media'
snapshot=root.parent/'before-reference-redesign'
snapshot.mkdir(exist_ok=True)

def section(s,id):
    return re.search(r'<section\b[^>]*\bid="'+id+r'".*?</section>',s,re.S)

faqs=[
 ('What can you help us with?','Google Ads, Meta Ads, WhatsApp campaigns, creative strategy, landing page strategy, conversion tracking and CRM integration. We recommend the combination that fits your business and sales process.'),
 ('Do you work with both travel and real estate businesses?','Yes. Each has a dedicated service and enquiry process. Travel campaigns are planned around destinations and bookings; real estate campaigns are planned around projects, buyer qualification and site visits.'),
 ('Is advertising spend included in the management fee?','No. Advertising spend is paid directly to Meta and Google through your accounts. Management fees and any third-party software costs are separate.'),
 ('Will we keep ownership of our ad accounts?','Yes. Your business retains ownership of its ad accounts and data. We work through the access needed to manage and measure your campaigns.'),
 ('Can you work with our existing campaigns and CRM?','Yes. We begin by reviewing your campaigns, tracking and follow-up process. The scope of CRM integration depends on your system and its available integrations.'),
 ('What happens after we get in touch?','We discuss your destinations or projects, marketing priorities and current enquiries. From there, we agree what needs reviewing and prepare a suitable scope of work.')]
faq='<section class="home-wrap home-section" id="faq"><div class="section-title"><span class="eyebrow">Before we get started</span><h2>Frequently asked questions.</h2></div><div class="faq-list">'+''.join(f'<details><summary><span>{q}</span><span aria-hidden="true">+</span></summary><p>{a}</p></details>' for q,a in faqs)+'</div></section>'
review='''<section class="home-wrap home-section" id="review"><div class="review-panel"><div><span class="eyebrow">A useful first conversation</span><h2>Know what to improve<br>before you spend more.</h2><p>Bring your current campaigns, a project launch or a destination you want to promote. We’ll help you identify the next practical step.</p><a class="home-button" href="#contact">Request a Free Account Review</a><span class="review-note">No obligation. A conversation about your business.</span></div><div class="review-list"><article><span class="material-symbols-outlined" aria-hidden="true">ads_click</span><div><h3>Campaign relevance</h3><p>Are your ads reaching people who are looking for what you sell?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">touch_app</span><div><h3>The enquiry experience</h3><p>Is the offer clear, and is it easy for the right people to get in touch?</p></div></article><article><span class="material-symbols-outlined" aria-hidden="true">query_stats</span><div><h3>Tracking &amp; follow-up</h3><p>Can you follow an enquiry through to a booking, site visit or sale?</p></div></article></div></div></section>'''
for name in ['index.html','travel.html','real-estate.html']:
 p=root/name
 if not (snapshot/name).exists():shutil.copy2(p,snapshot/name)
 s=(snapshot/name).read_text(encoding='utf8')
 home=name=='index.html'; travel=name=='travel.html'
 for a,b in [('#F7F7F2','#FFFFFF'),('#f7f7f2','#ffffff'),('#2548E8','#4338CA'),('#2548e8','#4338ca'),('#E5E5DE','#E9E9F0'),('#e5e5de','#e9e9f0')]:s=s.replace(a,b)
 s=s.replace('</head>','<link rel="stylesheet" href="/royal.css"/></head>')
 if home:
  hero='''<section class="home-wrap hero-layout home-hero royal-home-hero"><div class="hero-main"><span class="eyebrow hero-pill">Performance marketing for travel &amp; real estate</span><h1>Turn the right attention<br> into <span>your next customer.</span></h1><p class="home-intro">Google Ads, Meta Ads and a better journey from enquiry to sale. We help travel brands and real estate businesses connect campaigns, tracking and follow-up to what matters: bookings, site visits and sales.</p><div class="home-actions"><a class="home-button" href="#contact">Book a Free Strategy Call</a><a class="home-button secondary" href="#services">Explore Our Services</a></div><div class="hero-trust"><span><span class="material-symbols-outlined" aria-hidden="true">check_circle</span>Your ad accounts. Your data.</span><span><span class="material-symbols-outlined" aria-hidden="true">check_circle</span>Industry-specific campaigns</span></div><div class="channel-pills" aria-label="Our core services"><span>Google Ads</span><span>Meta Ads</span><span>WhatsApp Ads</span><span>Tracking &amp; CRM</span></div></div></section>'''
  s=re.sub(r'<section class="home-wrap hero-layout home-hero">.*?</section>',lambda _:hero,s,count=1,flags=re.S)
  s=s.replace('<article class="industry-card"><span class="material-symbols-outlined" aria-hidden="true">travel_explore</span>','<article class="industry-card"><div class="industry-photo"><img src="/assets/travel-editorial.jpg" alt="Tropical coastline with palms and blue water" width="1536" height="1024" loading="lazy"><span>Tours &amp; Travel</span></div><div class="industry-body">')
  s=s.replace('<article class="industry-card"><span class="material-symbols-outlined" aria-hidden="true">apartment</span>','<article class="industry-card"><div class="industry-photo"><img src="/assets/estate-editorial.jpg" alt="Illustrative contemporary residential development with landscaped gardens" width="1536" height="1024" loading="lazy"><span>Real Estate</span></div><div class="industry-body">')
  s=s.replace('Explore Travel Marketing</a></article>','Explore Travel Marketing</a></div></article>').replace('Explore Real Estate Marketing</a></article>','Explore Real Estate Marketing</a></div></article>')
  s=s.replace('<section id="about"',review+'<section id="about"')
  s=s.replace('<section class="w-full bg-[#121214]',faq+'<section class="w-full bg-[#121214]')
  s=s.replace('A small focus.<br>A closer understanding.','Two industries.<br>Specialist attention to both.')
  s=s.replace('Your accounts stay yours','Your ad accounts stay yours')
 else:
  s=s.replace('<body class="','<body class="service-page '+('travel-page ' if travel else 'estate-page '))
  hero=re.search(r'<section\b[^>]*hero-layout[^>]*>.*?</section>',s,re.S)
  if hero:
   inner=hero.group()
   # The original SVG hero art is replaced with a generated editorial image.
   inner=re.sub(r'<div\b[^>]*class="[^"]*hero-art[^"]*"[^>]*>.*?</div>', '',inner,flags=re.S)
   asset='travel' if travel else 'estate'
   title='Destinations worth enquiring about.' if travel else 'Projects worth a closer look.'
   detail='Creative. Campaigns. Confirmed bookings.' if travel else 'Campaigns. Qualified buyers. Site visits.'
   art=f'<figure class="service-visual"><img src="/assets/{asset}-editorial.jpg" alt="'+('Illustrative tropical holiday destination' if travel else 'Illustrative modern residential development')+f'" width="1536" height="1024" fetchpriority="high"><figcaption><span class="visual-kicker">'+('Travel marketing' if travel else 'Real estate marketing')+f'</span><strong>{title}</strong><small>{detail}</small></figcaption></figure>'
   inner=inner.replace('</section>',art+'</section>')
   s=s[:hero.start()]+inner+s[hero.end():]
  services=section(s,'services')
  if services:
   block=services.group()
   title=re.search(r'<h2[^>]*>(.*?)</h2>',block,re.S).group(1)
   entries=re.findall(r'<span[^>]*class="[^"]*service-mark[^"]*"[^>]*>(.*?)</span>\s*<h3[^>]*>(.*?)</h3>.*?<p[^>]*>(.*?)</p>',block,re.S)
   cards=''.join(f'<article><span class="material-symbols-outlined" aria-hidden="true">{icon}</span><h3>{h}</h3><p>{body.strip()}</p></article>' for icon,h,body in entries)
   new=f'<section class="home-wrap home-section" id="services"><div class="section-title"><span class="eyebrow">Our capabilities</span><h2>{title}</h2></div><div class="service-grid">{cards}</div><div class="service-next"><p>Not sure where to begin? Let’s review your current setup.</p><a class="home-button secondary" href="#contact">Get a Free Account Review</a></div></section>'
   s=s[:services.start()]+new+s[services.end():]
  f=section(s,'faq')
  if f:
   block=f.group().replace('max-w-3xl','w-full').replace('max-w-2xl','w-full')
   block=re.sub(r'(<summary[^>]*>\s*<span>)\d+\.\s*',r'\1',block)
   s=s[:f.start()]+block+s[f.end():]
 # Change only presentation; preserve forms, prices and WhatsApp visibility logic.
 s=s.replace('class="home-button" href="#contact">Let\'s Talk','class="home-button" href="#contact">Book a Free Strategy Call')
 p.write_text(s,encoding='utf8')
 print(name,'updated')
