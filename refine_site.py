from pathlib import Path
import re
import shutil

root = Path(__file__).parent / 'senepol-media'
backup = root.parent / 'original-before-refinement'
backup.mkdir(exist_ok=True)

def field(id, label, placeholder='', type='text', required=False, autocomplete=None):
    attrs = (' required' if required else '') + (f' autocomplete="{autocomplete}"' if autocomplete else '')
    if type == 'tel': attrs += ' inputmode="tel" maxlength="22"'
    else: attrs += ' maxlength="160"'
    return f'<div class="field"><label for="{id}">{label}{" *" if required else ""}</label><input id="{id}" name="{id}" type="{type}" placeholder="{placeholder}"{attrs}></div>'

def select(id, label, options, required=False):
    return f'<div class="field"><label for="{id}">{label}{" *" if required else ""}</label><select id="{id}" name="{id}" {"required" if required else ""}><option value="">Select an option</option>'+''.join(f'<option>{o}</option>' for o in options)+'</select></div>'

def message(label, placeholder):
    return f'<div class="field"><label for="message">{label} *</label><textarea id="message" name="message" rows="4" maxlength="2500" placeholder="{placeholder}" required></textarea></div>'

for filename in ['index.html', 'travel.html', 'real-estate.html']:
    p = root / filename
    if not (backup / filename).exists(): shutil.copy2(p, backup / filename)
    s = (backup / filename).read_text(encoding='utf8')
    home = filename == 'index.html'
    travel = filename == 'travel.html'
    context = 'travel marketing' if travel else ('real estate marketing' if not home else 'marketing for my business')
    nav_links = '<a href="#approach">Our Approach</a>' + ('<a href="#about">About Us</a>' if home else '<a href="#pricing">Pricing</a><a href="#faq">FAQs</a>')
    nav = f'''<header class="site-header"><div class="nav-shell"><a class="brand" href="index.html" aria-label="SENEPOL MEDIA home">SENEPOL MEDIA</a><nav class="site-nav" id="site-nav" aria-label="Main navigation"><a href="index.html" {'aria-current="page"' if home else ''}>Home</a><details class="service-menu"><summary>Services</summary><div class="service-menu-panel"><a href="travel.html" {'aria-current="page"' if travel else ''}>Tours &amp; Travel</a><a href="real-estate.html" {'aria-current="page"' if not home and not travel else ''}>Real Estate</a></div></details>{nav_links}<a class="nav-cta mobile-nav-contact" href="#contact">Talk to Us</a></nav><a class="nav-cta" href="#contact">Talk to Us</a><button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button></div></header>'''
    s = re.sub(r'<header\b.*?</header>', lambda _: nav, s, flags=re.S)
    s = s.replace('</head>', '<link rel="stylesheet" href="site.css"/></head>')
    s = s.replace('</body>', '<script src="site.js" defer></script></body>')
    if home:
        s = s.replace('<body class="', '<body class="home-page ')
        hero = '''<section class="home-wrap hero-layout home-hero"><div><span class="eyebrow">Travel &amp; real estate marketing</span><h1>More bookings.<br>Better property<br><span>enquiries.</span></h1><p class="home-intro">Paid media for businesses that need more than clicks. We help travel brands and real estate teams reach the right people, follow up faster and see which campaigns bring business.</p><div class="home-actions"><a class="home-button" href="#contact">Let's Talk</a><a class="home-button secondary" href="#services">Find Your Service</a></div><div class="hero-trust"><span><span class="material-symbols-outlined" aria-hidden="true">check_circle</span>Your accounts stay yours</span><span><span class="material-symbols-outlined" aria-hidden="true">check_circle</span>Clear reporting, every month</span></div></div><div class="editorial-aside"><article class="sector-preview"><span class="sector-label">Tours &amp; Travel</span><span class="material-symbols-outlined sector-icon" aria-hidden="true">travel_explore</span><h2>From the first enquiry<br>to the next booking.</h2><a href="travel.html">Travel marketing</a></article><article class="sector-preview property"><span class="sector-label">Real Estate</span><span class="material-symbols-outlined sector-icon" aria-hidden="true">apartment</span><h2>Put your project in front<br>of the right buyers.</h2><a href="real-estate.html">Real estate marketing</a></article></div></section>'''
        s = re.sub(r'<section class="home-wrap hero-layout home-hero">.*?</section>', lambda _: hero, s, count=1, flags=re.S)
        replacements = {
          'Different industries.<br>A dedicated approach to each.':'Choose the expertise<br>your business needs.',
          'Everything between<br>an ad and an outcome.':'The work behind<br>better enquiries.',
          'A connected journey.<br>From first click to final decision.':'A clear plan.<br>From day one.',
          'Understand your business':'First, we listen',
          'Launch with intent':'Build the campaign',
          'Connect marketing &amp; sales':'Make follow-up easier',
          'Measure &amp; improve':'Review what works',
          'Better feedback. Better decisions. Your sales team\'s insights help shape the next campaign.':'We review lead quality with your team, so the next decision is based on what happens after the enquiry.',
          'Specialist thinking.<br>Connected execution.':'A small focus.<br>A closer understanding.',
          "Let's talk about your next stage of growth.":"Tell us what you're working on.",
          "Tell us about your travel or real estate business. We'll review your ads, lead flow and growth goals, and help you plan the next step.":"A new destination, a project launch or campaigns that need a fresh look. Tell us a little about your business and what you need help with.",
          'Reach people actively searching for their next trip, property or investment opportunity.':'Reach people searching for a holiday, a property or a location you serve.',
          'Start with your destinations or projects, audience, sales process and existing campaigns.':'We learn about your destinations or projects, your customers and how your team handles enquiries.',
          'Build relevant campaigns, messaging and enquiry journeys across Meta, Google and WhatsApp.':'We plan the offer, write the ads and set up the right route for people to get in touch.',
          'Route enquiries into your CRM and record qualification, follow-ups, bookings and site visits.':'New enquiries reach the right person, with the details your team needs to start a useful conversation.',
          'Use lead quality and recorded sales outcomes to refine campaigns and guide the next investment.':'We look at qualified enquiries, bookings and site visits with your team, then adjust the campaign.'
        }
        for a,b in replacements.items(): s = s.replace(a,b)

    common = '<div class="form-row">' + field('name','Name','Your name',required=True,autocomplete='name') + field('phone','Mobile number','Your mobile number','tel',True,'tel') + '</div>'
    if home:
        fields = common + field('company','Company name','Your company',autocomplete='organization') + message('How can we help?', 'Tell us what you would like to discuss.')
        heading, description = 'Start a conversation', 'A few details are all we need to get started.'
    elif travel:
        fields = common + '<div class="form-row">' + field('company','Travel company','Company name',required=True,autocomplete='organization') + field('email','Work email (optional)','you@company.com','email',autocomplete='email') + '</div>'
        fields += '<div class="form-row">' + select('business_type','Your business',['Tour operator','Travel agency','Destination management company','Other'],True) + field('destinations','Destinations you sell','e.g. Kashmir, Bali, Europe',required=True) + '</div>'
        fields += select('goal','What would you like to improve?',['More holiday enquiries','Better enquiry quality','More confirmed bookings','Launch a new destination','Tracking and follow-up'],True)
        fields += message('Tell us about your plans', 'Your main packages, the season you are planning for, or what is not working today.')
        heading, description = 'Tell us about your travel business', 'Help us understand what you sell and where you want more bookings.'
    else:
        fields = common + '<div class="form-row">' + field('company','Company name','Developer or agency name',required=True,autocomplete='organization') + field('email','Work email (optional)','you@company.com','email',autocomplete='email') + '</div>'
        fields += '<div class="form-row">' + select('project_type','Property type',['Residential apartments','Residential plots','Commercial property','Commercial land','Industrial land or park','Farmhouses or second homes','Multiple property types'],True) + field('location','Project location','City or area',required=True) + '</div>'
        fields += select('goal','What do you need help with?',['Launch a new project','Generate qualified buyer enquiries','Increase attended site visits','Improve existing campaigns','Set up tracking and CRM'],True)
        fields += message('Tell us about the project', 'Project name, available inventory, launch timeline and your current marketing challenge.')
        heading, description = 'Let’s discuss your project', 'Tell us what you are selling, where it is and what you want to achieve.'
    hidden = ''.join(f'<input id="{key}" name="{key}" type="hidden">' for key in ['utm_source','utm_medium','utm_campaign','utm_content','gclid','fbclid'])
    form = f'''<form id="contact-form" class="enquiry-form {'home-form' if home else 'service-form'}" data-context="{context}"><div><h3 class="form-heading">{heading}</h3><p class="form-description">{description}</p></div>{fields}{hidden}<button class="form-submit" type="submit">Submit</button><p class="form-notice">Continue on WhatsApp to send your enquiry. Your details are used to respond to your request.</p><div class="form-success" id="form-confirm" role="status" aria-live="polite" tabindex="-1"><strong>Your enquiry is ready.</strong><p>Send it on WhatsApp to start the conversation with our team.</p><a id="form-wa" href="https://wa.me/917073059882" target="_blank" rel="noopener">Continue on WhatsApp</a></div></form>'''
    s = re.sub(r'<form\b.*?</form>',lambda _:form,s,flags=re.S)
    s = re.sub(r'// Form\s*.*?// Sticky CTAs', '// Sticky CTAs', s, flags=re.S)
    # Replace the placeholder footer and give privacy information a real destination.
    footer = '''<footer class="site-footer"><div><a class="footer-brand" href="index.html">SENEPOL MEDIA</a><p>Travel &amp; real estate marketing.</p></div><div class="footer-links"><a href="index.html">Home</a><a href="travel.html">Tours &amp; Travel</a><a href="real-estate.html">Real Estate</a><a href="mailto:hello@senepolmedia.com">Email Us</a></div><details class="privacy-note"><summary>About your enquiry details</summary><p>This form prepares a WhatsApp message. Details are sent to SENEPOL MEDIA when you send the message in WhatsApp. We use the information to respond to your enquiry.</p></details></footer>'''
    s = re.sub(r'<footer\b.*?</footer>',lambda _:footer,s,flags=re.S)
    s = s.replace('WhatsApp Dispatch','WhatsApp').replace('WHATSAPP DISPATCH','WHATSAPP')
    s = s.replace('Direct Inquiries','Email us').replace('Direct inquiries','Email us')
    s = s.replace('cookie-cutter templates','a standard campaign template')
    s = s.replace('Clean keyword architectures that eliminate wasted spend on irrelevancies.','Focused keyword groups help keep spend on relevant searches.')
    s = s.replace('More leads won’t fix a leaking funnel.','Getting enquiries is only the start.')
    # Keep arrows only when they explain a process, not as decoration on controls.
    s = re.sub(r'(<(?:a|button)\b[^>]*>)(.*?)(</(?:a|button)>)',lambda m:m[1]+m[2].replace(' →','').replace(' ↓','')+m[3],s,flags=re.S)
    editorial = {
      'One industry.<br/>Our entire focus.':'Travel marketing.<br/>Built around your business.',
      'SENEPOL MEDIA is an independent performance marketing agency working exclusively with tour operators and travel companies.':'SENEPOL MEDIA is an independent performance marketing agency with dedicated services for travel and real estate. Our travel service supports tour operators and travel companies.',
      'By declining clients from e-commerce, consumer tech, or healthcare, we dedicate our team entirely to the commercial realities of travel: departure calendars, seasonal window shifts, family and honeymoon psychological drivers, and high-ticket customer conversion funnels.':'We plan around your departure calendar, seasonal demand and the packages you want to sell. Campaign messaging and follow-up are adapted for families, couples and groups, with bookings as the measure that matters.',
      '1. Do you work exclusively with travel companies?':'1. What kinds of travel businesses do you work with?',
      'Yes. We do not accept clients outside the travel, hospitality and tourism verticals. Every framework, creative template, and tracking architecture we deploy is engineered around holiday packaging and itinerary sales.':'Our travel service is designed for tour operators, travel agencies and destination management companies. Campaigns are planned around your destinations, itineraries and booking process. We also offer a separate real estate marketing service.',
      'Static advertisements, video concepts, scripts and campaign messaging. Clean editorial layouts and cinematic motion cuts built exclusively for wanderlust response.':'Destination ads, video concepts, scripts and campaign messaging that explain your packages clearly and give travellers a reason to enquire.',
      'Sub-second webhook routing ensuring your destination reps connect while traveller interest is live.':'Route new enquiries to the right destination specialist so your team can follow up promptly.',
      'We hold our agency accountable to actual booked packages, not inflated volumes of uncontactable tyre-kickers who never pick up the telephone.':'We review contactable enquiries, quote requests and confirmed bookings with your team to understand which campaigns deserve more investment.',
      'Structured stepped billing designed to keep upfront commitments aligned with discovery and campaign maturation.':'The monthly fee increases as we move from initial setup and testing to ongoing optimization and expansion.',
      'Creative iterations, lowering CPQE, landing page improvements and remarketing audience capture.':'Refine creatives, improve cost per qualified enquiry, update landing pages and reach people who have already shown interest.',
      'Routed to the right sales rep instantly':'Routed to the right sales representative',
      'We fix the full path — ad → enquiry → CRM → booking — not just the ads.':'We connect your ads, enquiries and follow-up so you can see what leads to a booking.',
      'We fix the full path — ad → enquiry → CRM → sale — not just the ads.':'We connect your ads, enquiries and follow-up so you can see what leads to a sale.'
    }
    for a,b in editorial.items(): s=s.replace(a,b)
    for old,new in [('index.html','/'),('travel.html','/travel'),('real-estate.html','/real-estate')]:
        s=s.replace(f'href="{old}"',f'href="{new}"')
    s=s.replace('href="site.css"','href="/site.css"').replace('src="site.js"','src="/site.js"')
    p.write_text(s,encoding='utf8')
    print('Refined',filename)
