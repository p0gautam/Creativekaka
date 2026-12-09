from pathlib import Path
import re,base64,shutil
root=Path(__file__).parent/'senepol-media'
backup=root.parent/'before-media-production'
backup.mkdir(exist_ok=True)
for n in ['index.html','travel.html','real-estate.html']:
 if not (backup/n).exists():shutil.copy2(root/n,backup/n)
source=Path(r'C:\Users\DESKTOP\Downloads\Allgoodfox.html').read_text(encoding='utf8')
count=0
def asset(m):
 global count
 count+=1
 name=f'production-{count}.jpg'
 (root/'assets'/name).write_bytes(base64.b64decode(m[1]))
 return 'src="/assets/'+name+'"'
source=re.sub(r'src="data:image/jpeg;base64,([^"]+)"',asset,source)
main=re.search(r'<main\b.*?</main>',source,re.S).group()
main=main.replace('<main id="home">','<main id="home" class="production-content">')
main=re.sub('allgoodfox','SENEPOL MEDIA',main,flags=re.I)
main=main.replace('Independent creative & film studio','SENEPOL MEDIA / Media Production')
main=main.replace('SENEPOL MEDIA is a creative studio built around storytelling.','The media production service at SENEPOL MEDIA is built around storytelling.')
main=main.replace('Explore our world ↓','Explore Our Work').replace('01 — 04','Films · Content · Post-production')
main=main.replace('style="background:#eaeae3"','')
main=main.replace('<section class="wrap reveal">','<section class="wrap reveal" id="approach">')
main=re.sub(r'<i class="dot"></i>\s*\d+ /\s*','',main)
main=main.replace('<i class="dot"></i>','')
main=main.replace('<span>↗</span>','')
main=re.sub(r'<section id="contact".*?</section>','',main,flags=re.S)
base=(backup/'index.html').read_text(encoding='utf8')
head=base[:base.index('<body')]
head=re.sub(r'<title>.*?</title>','<title>Media Production — SENEPOL MEDIA</title>',head)
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Brand films, video production, animation, social content and post-production by SENEPOL MEDIA. From the first idea to the final frame.">',head)
head=head.replace('</head>','<link rel="stylesheet" href="/production.css"></head>')
header=re.search(r'<header\b.*?</header>',base,re.S).group()
header=header.replace('href="/" aria-current="page"','href="/"').replace('<a href="#about">About Us</a>','<a href="#work">Our Work</a>')
tail=base[base.index('<section class="w-full bg-[#121214]'):]
tail=tail.replace('Tell us what you\'re working on.','Let’s make something worth watching.')
tail=tail.replace('A new destination, a project launch or campaigns that need a fresh look. Tell us a little about your business and what you need help with.','Have a brief, a half-formed idea or a story that needs telling? Tell us what you have in mind, where it will be seen and when you need it.')
tail=tail.replace('home-form','service-form').replace('data-context="marketing for my business"','data-context="media production"')
tail=tail.replace('Start a conversation</h3>','Tell us about your production</h3>').replace('A few details are all we need to get started.','Share the format, timing and idea. We’ll discuss the right production approach.')
tail=tail.replace('<div class="field"><label for="message">How can we help? *</label>', '''<div class="form-row"><div class="field"><label for="production_type">What do you need? *</label><select id="production_type" name="production_type" required><option value="">Select a format</option><option>Brand film / TVC</option><option>Creative strategy &amp; scripting</option><option>Animation &amp; motion graphics</option><option>Social &amp; digital content</option><option>Post-production</option><option>Photography</option><option>Other / Not sure yet</option></select></div><div class="field"><label for="timeline">Ideal delivery date (optional)</label><input id="timeline" name="timeline" type="text" maxlength="120" placeholder="e.g. Next month"></div></div><div class="field"><label for="message">Tell us about your project *</label>''')
tail=tail.replace('Tell us what you would like to discuss.','Your idea, audience, intended platforms and any production requirements.')
tail=tail.replace('my%20business','a%20media%20production%20project')
# Shared sticky CTA behavior expects the hero marker.
main=main.replace('class="hero"','class="hero production-hero hero-layout"')
page=head+'<body class="production-page">'+header+main.replace('</main>','')+tail
(root/'media-production.html').write_text(page,encoding='utf8')

for name in ['index.html','travel.html','real-estate.html','media-production.html']:
 p=root/name
 s=p.read_text(encoding='utf8') if name=='media-production.html' else (backup/name).read_text(encoding='utf8')
 s=s.replace('</div></details>','<a href="/media-production"'+(' aria-current="page"' if name=='media-production.html' else '')+'>Media Production</a></div></details>',1)
 s=s.replace('<a href="#approach">Our Approach</a>','<a href="/media-production"'+(' aria-current="page"' if name=='media-production.html' else '')+'>Media Production</a><a href="#approach">Our Approach</a>',1)
 s=s.replace('<a href="mailto:hello@senepolmedia.com">Email Us</a>','<a href="/media-production">Media Production</a><a href="mailto:hello@senepolmedia.com">Email Us</a>')
 s=s.replace('Travel &amp; real estate marketing.</p>','Paid media &amp; media production.</p>')
 if name=='index.html':
  s=s.replace('Performance marketing for travel &amp; real estate','Paid media &amp; media production')
  s=s.replace('Google Ads, Meta Ads and a better journey from enquiry to sale.','Google Ads, Meta Ads, media production and a better journey from enquiry to sale.')
  s=s.replace('Choose the expertise<br>your business needs.','The right expertise.<br>From first frame to final sale.')
  s=s.replace('A traveller planning a holiday and a buyer choosing a property need different journeys. Your marketing should reflect that.','Specialist paid media for travel and real estate, with a dedicated production service for films, campaigns and content.')
  card='''<article class="industry-card"><div class="industry-photo"><img src="/assets/production-5.jpg" alt="Illustrative film crew working with a cinema camera" width="836" height="470" loading="lazy"><span>Media Production</span></div><div class="industry-body"><h3>Media Production</h3><p>Bring your story to the screen. Creative strategy, brand films, animation, social content and post-production, from the first idea to the final frame.</p><div class="industry-tags"><span>Brand films</span><span>Digital content</span><span>Post-production</span></div><a class="home-button" href="/media-production">Explore Media Production</a></div></article>'''
  match=re.search(r'<section id="services".*?</section>',s,re.S)
  block=match.group();block=block.replace('</div></section>',card+'</div></section>')
  s=s[:match.start()]+block+s[match.end():]
  s=s.replace('Two industries.<br>Specialist attention to both.','Specialist marketing.<br>Thoughtful production.')
  s=s.replace('We are an independent performance marketing agency with dedicated travel and real estate services.','We are an independent agency with dedicated travel marketing, real estate marketing and media production services.')
  s=s.replace('A new destination, a project launch or campaigns that need a fresh look.','A new destination, a project launch, a film brief or campaigns that need a fresh look.')
  s=s.replace('What can you help us with?</span>','What can you help us with?</span>')
  s=s.replace('We recommend the combination that fits your business and sales process.','Our media production service also covers brand films, animation, digital content and post-production. We recommend the combination that fits your business.')
  s=s.replace('<span>Tracking &amp; CRM</span></div></div></section>','<span>Tracking &amp; CRM</span><a href="/media-production">Media Production</a></div></div></section>')
 p.write_text(s,encoding='utf8')
print('Created Media Production page, extracted',count,'images and linked all four pages.')
