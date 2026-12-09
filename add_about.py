from pathlib import Path
import re, shutil
root=Path('senepol-media'); home=(root/'index.html').read_text(encoding='utf8'); source=Path(r'C:\Users\DESKTOP\Downloads\about (1).html').read_text(encoding='utf8')
backup=Path('before-about');backup.mkdir(exist_ok=True)
for p in root.glob('*.html'):
 if not (backup/p.name).exists(): shutil.copy2(p,backup/p.name)
shutil.copy2(r'C:\Users\DESKTOP\Downloads\Prasoon.png',root/'assets/prasoon-gautam.png')
shutil.copy2(r'C:\Users\DESKTOP\.codex\generated_images\01a23adc-c567-7cb2-a311-cac6ba89d289\exec-4a7f1f98-56cd-4f6b-8000-1ca5981eba90.png',root/'assets/raj-yadav-portrait.png')
main=re.search(r'<main>(.*?)</main>',source,re.S).group(1)
main=main.replace('Allgoodfox','SENEPOL MEDIA').replace('class="intro"','class="intro hero-layout"')
main=main.replace('Built for businesses<br>that grow through <span class="blue">leads.</span>','Creative thinking.<br>Commercial <span class="blue">focus.</span>')
main=main.replace('We work with service-led and enquiry-driven businesses, connecting creative strategy and performance marketing with the customer journey that follows.','We bring brand storytelling, media production and performance marketing together. One team to shape how your business is seen, and how it grows.')
main=re.sub(r'<div class="portrait">.*?</div>',lambda m:'<div class="portrait"><img src="/assets/'+('prasoon-gautam.png' if 'PG.' in m.group() else 'raj-yadav-portrait.png')+'" alt="'+('Prasoon Gautam' if 'PG.' in m.group() else 'Raj Yadav')+'" loading="lazy"></div>',main,flags=re.S)
main=main.replace('Second team member','Raj Yadav').replace('Role to be confirmed','Brand Strategy &amp; Media Production')
main=main.replace('Profile, professional background and responsibilities will be added once the team member\'s details are available.','With over 20 years of experience in branding and video production, Raj brings a seasoned eye to the way brands look, sound and tell their stories.</p><p>His expertise spans content strategy, visual direction and production: deciding what a brand should say, how the idea should be designed and how it translates to the screen.</p><p>From an early concept to the final creative, he connects the message with the craft, helping businesses build a clear, consistent and memorable presence.')
main=main.replace('With 6+ years of experience in digital and performance marketing,','Working in digital marketing since mid-2020, Prasoon brings 6+ years of experience to performance marketing.').replace('performance marketing. Prasoon focuses','performance marketing. He focuses')
main=main.replace('<strong>~2 years</strong><span>Tour & travel marketing exposure</span>','<strong>20+</strong><span>Years of Raj’s branding &amp; production experience</span>')
main=main.replace('href="index.html#contact"','href="#contact"')
head=home.split('</head>')[0];head=re.sub(r'<title>.*?</title>','<title>About Us — SENEPOL MEDIA</title>',head);head=re.sub(r'<meta name="description"[^>]+>','<meta name="description" content="Meet Prasoon Gautam and Raj Yadav: performance marketing, brand strategy and media production at SENEPOL MEDIA.">',head)
header=re.search(r'<header.*?</header>',home,re.S).group();header=header.replace('href="#approach"','href="/#approach"').replace('href="#work"','href="/#work"')
start=re.search(r'<section[^>]*id="contact"',home).start();tail=home[start:]
page=head+'<link rel="stylesheet" href="/about.css"></head><body class="about-page">'+header+'<main id="home" class="about-content">'+main+'</main>'+tail
(root/'about.html').write_text(page,encoding='utf8')
for p in root.glob('*.html'):
 s=p.read_text(encoding='utf8')
 s=s.replace('<a href="#approach">Our Approach</a>','<a href="/about">About Us</a>',1).replace('<a href="/#approach">Our Approach</a>','<a href="/about" aria-current="page">About Us</a>',1)
 s=s.replace('<a href="mailto:hello@senepolmedia.com">Email Us</a>','<a href="/about">About Us</a><a href="mailto:hello@senepolmedia.com">Email Us</a>')
 p.write_text(s,encoding='utf8')
p=Path('serve.py');s=p.read_text();s=s.replace("aliases={","aliases={'/about.html':'/about','/about/':'/about',").replace("routes={","routes={'/about':'/about.html',");p.write_text(s)
print('About page created and linked across website.')
