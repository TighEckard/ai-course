#!/usr/bin/env python3
"""Writes scam-check, profession, glossary and how-to guides (run 2026-12-30, batch 10) to /guides/<slug>/index.html. Idempotent. Reuses the pillar template."""
import re, json, os, html
e=lambda x:html.escape(x,quote=True)
tpl=open('guides/how-to-write-a-good-prompt/index.html').read()
head=tpl[:tpl.index('<script type="application/ld+json">')]
style=re.search(r'<style>.*?</style></head>',tpl,re.S).group(0)
body_open=tpl[tpl.index('<body>'):tpl.index('<main>')+6]
foot=tpl[tpl.index('</main>'):]
TODAY='2026-12-30'
def cta(slug,h='Try a live class with a real teacher',p='Your first class is free. Small groups of 12 or fewer on Zoom, no experience needed.'):
    return '<div class="cta"><h2>%s</h2><p>%s</p><a class="btn" href="/?src=guide-%s#reserve">Reserve a free seat</a></div>'%(h,p,slug)
def prompt(t): return '<div class="prompt"><small>Copy and paste</small><p>%s</p></div>'%t
def faqhtml(f): return '<h2>Common questions</h2>'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in f)
HOW='''<h2>How Riside classes work</h2>
<p>Riside Academy runs live AI classes for adults on Zoom, taught by Holden Eckard. Groups hold 12 or fewer people so everyone can ask questions. Classes meet Tuesday and Thursday at 7 pm Eastern, with a Saturday 10 am Eastern backup. Your first class is free, then membership is $46 a month and you can cancel any time.</p>'''
G=[]

def mk(slug,title,desc,lede,steps,prompts,tips,faq,related,extra=''):
    body='<h2>Step by step</h2><ol class="steps">'+''.join('<li><b>%s</b> %s</li>'%s for s in steps)+'</ol><h2>Prompts to try</h2>'+''.join(prompt(p) for p in prompts)+'<h2>Tips</h2><ul class="loc">'+''.join('<li>%s</li>'%t for t in tips)+'</ul>'+extra+HOW+cta(slug)+faqhtml(faq)
    G.append(dict(slug=slug,title=title,desc=desc,lede=lede,related=related,faq=faq,body=body))



REPORT='''<h2>Where to report it</h2><ul class="loc"><li><b>United States:</b> report scams to the FTC at reportfraud.ftc.gov, and forward scam texts to 7726 (SPAM). Internet crime can also go to the FBI's IC3 at ic3.gov.</li><li><b>Canada:</b> the Canadian Anti-Fraud Centre takes reports at antifraudcentre.ca or 1-888-495-8501.</li><li><b>United Kingdom:</b> forward scam texts to 7726 and emails to report@phishing.gov.uk. Report fraud to Action Fraud on 0300 123 2040 (in Scotland, tell Police Scotland on 101).</li><li><b>Australia:</b> report at scamwatch.gov.au.</li><li><b>New Zealand:</b> Netsafe helps at netsafe.org.nz or 0508 638 723, and scam texts can be forwarded to 7726.</li></ul><p>If you have already paid, contact your bank or card company first, because speed matters.</p>'''


# ---------- SCAM CHECKS ----------
mk('is-a-timeshare-exit-or-resale-offer-a-scam','Is a Timeshare Exit or Resale Offer a Scam?','How fake timeshare resale and "exit" offers work, why an upfront fee is the warning sign, and safer ways to get out of a timeshare you no longer want.',
 'A caller or letter says a buyer is ready for your timeshare, or that a company can legally cancel your contract, and asks for a fee first. After you pay, the buyer never appears and the company stops answering. People who already feel stuck with a timeshare are targeted again and again.',
 [('Treat an upfront fee as a red flag.','Be wary of anyone who asks for a fee, a "tax" or a "closing cost" before they have sold or cancelled anything.'),('Check who is calling.','Ask for the company name, hang up, and look it up yourself. Do not use the phone number or website they gave you.'),('Start with the resort.','Ask the resort or developer directly what exit or buy-back options exist. Get any answer in writing.'),('Read before you sign.','Never sign or pay on the same call. Take any contract away and read it, or ask someone you trust to read it with you.'),('Never pay by gift card, wire or crypto.','Those methods cannot be reversed, which is why scammers ask for them.'),('Report it.','If you already paid, tell your bank or card company straight away and use the reporting links below.')],
 ['A company called saying they have a buyer for my timeshare if I pay a 1,500 fee first. Explain why this is a warning sign and write a polite way to end the call.','Make a list of questions to ask my timeshare resort about selling back or ending my contract, and what I should ask them to put in writing.','Explain in plain words the difference between a legitimate resale agent and an exit scam, and how I can check a company before paying.'],
 ['Scammers often know your resort and purchase year. That information is easy to buy, so it does not prove the caller is real.','"Act today, the buyer will leave" pressure is part of the script.','A real sale usually does not need you to pay before a buyer exists.','If you feel embarrassed, remember these scammers target thousands of people.'],
 [('Can I ever pay a company to exit a timeshare?','Some legitimate firms exist, but fees and rules vary by place. Check with a consumer agency or a lawyer before paying anyone who contacts you first.'),('Does the scammer know my details?','Often yes, from old sales lists. It does not mean they are connected to your resort.'),('Can I get money back?','Sometimes, if you act quickly. Contact your bank or card company right away.')],
 ['is-a-lottery-or-sweepstakes-win-letter-a-scam','gift-card-and-wire-transfer-scams','how-to-block-spam-calls-and-texts'],REPORT)

mk('is-a-free-trial-offer-that-asks-for-my-card-a-scam','Is a "Free Trial" That Asks for My Card Number a Scam?','How free-trial offers with hidden recurring charges work, how to spot them before you enter a card, and how to stop charges you did not expect.',
 'An ad promises a free sample, a free trial or a trial for just the cost of shipping. You enter a card number and later find monthly charges for products you never ordered. Some are honest subscriptions with tiny print, and some are outright scams. Either way, the fix starts with reading the terms before you pay.',
 [('Read the small print first.','Look for words such as "recurring", "subscription", "after the trial" or "auto-renew" before you enter a card number.'),('Check the company.','Search the company name with the word "reviews" or "complaints". A brand-new shop with a celebrity endorsement is a warning sign.'),('Use a safer payment method.','A card with a low limit, or a virtual card from your bank if offered, limits what a bad merchant can take.'),('Set a reminder.','If you do start a trial, put the end date in your calendar a few days earlier.'),('Cancel in writing.','Cancel by the method the company allows and keep a screenshot or email as proof.'),('Dispute unexpected charges.','Call your card company, explain that you did not agree to recurring charges, and ask about a dispute.')],
 ['Here are the terms of a free trial offer I was shown: [paste text]. Explain in simple words what I would be charged, when and how to cancel.','Write a short, firm message asking a company to cancel my subscription and refund charges I did not expect. Leave placeholders for the order number and dates.','Make a checklist of five things to check before I enter my card number on a website I have not used before.'],
 ['Celebrity endorsements in ads are often fake or made with AI.','"Only a few left" countdown timers are a common pressure tactic.','Review your card statement monthly. Small recurring charges are easy to miss.','Your bank can often block future charges from a merchant if you ask.'],
 [('Is every free trial a scam?','No. Many are honest. The problem is trials that hide the renewal price or make cancelling hard.'),('Should I cancel my card?','If a merchant keeps charging after you cancelled, ask your card company about blocking that merchant or issuing a new number.'),('What if I only paid shipping?','Check the terms. Some shipping-only offers sign you up for a subscription.')],
 ['cancel-a-membership-or-subscription-with-ai','find-and-cancel-forgotten-subscriptions','is-a-lottery-or-sweepstakes-win-letter-a-scam'],REPORT)

# ---------- HOW TO ----------
mk('plan-a-move-to-a-new-home-with-ai','How to Plan a Move to a New Home with AI','Use AI to build a moving timeline, a change-of-address checklist, a packing plan and questions for movers, so a move feels less overwhelming.',
 'Moving is a long list of small jobs: boxes, forms, utilities, mail and a lot of phone calls. AI is good at turning that pile into a calendar and a checklist. You still choose the movers, sign the contracts and check every date yourself.',
 [('Tell AI the basics.','Say your move date, the size of your home, whether you will hire movers and who is helping. Ask for a timeline that counts back from moving day.'),('Build the address-change list.','Ask for a checklist of who to tell: banks, insurers, doctors, pension or benefits offices, the post office, subscriptions and friends. Add your own.'),('Plan the packing.','Ask for a room-by-room packing plan with a "keep with me" box for medicines, documents and chargers.'),('Prepare to compare movers.','Ask for questions to put to each mover, such as insurance, a written quote, the cancellation policy and how they charge for extra time.'),('Plan moving day.','Ask for an hour-by-hour plan, including parking for the truck and a first-night box.'),('Check everything.','Confirm utility start dates and official forms on the real websites. AI does not know your local rules.')],
 ['I am moving on [date] from a two-bedroom home to a smaller apartment. Make a week-by-week plan starting eight weeks before, in simple language.','Write a checklist of every organisation I should tell about my new address, in the order I should do it. I live in [country].','Give me ten questions to ask three moving companies and a simple table I can fill in to compare their quotes.'],
 ['Get quotes in writing and be careful of any mover who asks for a large cash deposit.','Photograph valuable items before they are packed.','Keep important papers, medicines and keys with you, not on the truck.','Ask a friend to read your plan. A second pair of eyes catches gaps.'],
 [('Can AI choose a mover for me?','No. It can give you questions and a comparison table, but you should check reviews and licences yourself.'),('Is it safe to paste my address?','You do not need to. Use placeholders like [old address] and fill the real details into your own copy.'),('When should I start planning?','As early as you can. Six to eight weeks is comfortable for most moves.')],
 ['vet-a-contractor-before-you-hire','back-up-your-photos-and-files','write-a-letter-to-your-landlord-or-hoa-with-ai'])

mk('respond-to-a-rent-increase-notice-with-ai','How to Respond to a Rent Increase Notice with AI','Use AI to understand a rent increase letter, check what to ask your local tenant office, and write a polite, clear reply or request to negotiate.',
 'A rent increase notice can be stressful, especially on a fixed income. AI can help you read the letter calmly, spot what you need to check, and write a respectful reply. Tenant rules differ a lot between places, so treat AI as a helper for the wording, and check the legal points with a local tenant advice service.',
 [('Read the notice carefully.','Note the new amount, the date it starts, how much notice was given and who sent it.'),('Ask AI to explain it.','Paste the text with your name and address removed and ask for a plain-language summary and a list of dates.'),('Check your local rules.','Ask AI what questions to put to your local tenant advice service or housing office, since limits on increases and notice periods vary.'),('Decide what you want.','You might accept, ask for a smaller increase, or ask for repairs first. Write down your goal.'),('Draft a polite reply.','Ask for a short message with your request and a friendly tone. Keep a copy.'),('Keep records.','Save the notice, your reply and any answers together in one folder.')],
 ['Summarise this rent increase notice in simple words and list the key dates, with names and addresses removed: [paste text].','Write a polite reply to my landlord that asks whether the increase can be smaller, mentions I have been a reliable tenant for [number] years, and asks for a response by [date].','What questions should I ask a local tenant advice service about a rent increase? I live in [city, country].'],
 ['Do not stop paying rent while you sort out a dispute without legal advice.','Free tenant advice services exist in many places. Search for your city plus "tenant advice".','Keep your tone calm. A friendly message is more likely to get a helpful reply.','Never share bank details or your full address with an AI tool.'],
 [('Can AI tell me if the increase is legal?','Not reliably. Rules differ by city and country. Use AI to prepare questions, then check with a tenant advice service.'),('What if I cannot afford the new rent?','Ask about hardship options, local assistance programs and seniors housing support through your local housing office.'),('Should I reply in writing?','Usually yes, by email or letter, so there is a record.')],
 ['write-a-letter-to-your-landlord-or-hoa-with-ai','how-to-use-ai-to-negotiate-a-bill','plan-a-move-to-a-new-home-with-ai'])

mk('replace-a-lost-passport-or-birth-certificate-with-ai-help','How to Replace a Lost Passport or Birth Certificate with AI Help','Use AI to build a checklist and draft your questions when you need to replace a lost passport, birth certificate or other key document, then confirm every step on the official website.',
 'Losing an important document is worrying, but replacing it is usually a set of simple steps. AI can organise those steps and help you gather what you need. Fees, forms and rules change, so always confirm them on the official government website for your country or state, and never pay a third-party site that charges extra for forms you can get free.',
 [('Find the official office.','Search for the name of the document plus your country or state and look for an official government address. Be careful: many look-alike sites add fees.'),('Ask AI to make a checklist.','Tell AI which document you lost and where you live. Ask what usually is required so you can check it against the official page.'),('Gather your proof.','Typical items include photo ID, proof of address and passport photos. The official page lists exactly what is accepted.'),('Report if needed.','A lost or stolen passport usually should be reported to the issuing office, and a police report may help in some cases.'),('Fill in forms yourself.','Use AI to explain a form line by line, but type your real details only into the official form.'),('Keep copies.','Store scans of your important documents safely, in a place only you control.')],
 ['I lost my passport and I live in [country]. Make a checklist of questions to answer and documents to gather, and tell me what to verify on the official government website.','Explain this section of a passport or birth certificate application in plain words, with no personal details: [paste the question text].','Write a short list of ways to spot a fake website that charges extra to apply for official documents.'],
 ['Official government sites usually end in a government domain for your country. Check the address carefully.','Never send scans of your documents to someone who contacts you out of the blue offering to speed things up.','Allow plenty of time. Some replacements take weeks.','If you are travelling and lose a passport, contact your country\'s embassy or consulate.'],
 [('Can AI fill in the form for me?','It can explain questions, but enter your real details yourself on the official form.'),('Should I use a service that promises fast results?','Be careful. Many charge much more than the government fee. Start with the official website.'),('How do I avoid losing documents again?','Keep originals in one safe place and store digital copies securely.')],
 ['recover-from-identity-theft-checklist','back-up-your-photos-and-files','how-to-use-a-password-manager'])

mk('plan-pet-vet-costs-and-pet-insurance-with-ai','How to Plan Pet Vet Costs and Pet Insurance with AI','Use AI to compare pet insurance policies, understand terms such as deductible and exclusions, and plan a monthly budget for your pet\'s care.',
 'A vet bill can arrive without warning. AI can help you read the confusing language in a pet insurance policy and build a simple budget for routine care and emergencies. It cannot pick the best policy for you or replace your vet\'s advice, so treat its answers as a starting point for your own checking.',
 [('List what your pet needs.','Write down your pet\'s age, breed, known health issues and usual yearly costs, such as food, check-ups and vaccines.'),('Ask AI to explain the terms.','Paste a policy section and ask for plain-language meanings of deductible, excess, co-pay, exclusion and waiting period.'),('Compare in a table.','Ask AI to put two or three policies side by side with cost, limits, exclusions, waiting periods and how claims are paid.'),('Check the exclusions.','Ask what is not covered, especially existing conditions and age limits, then confirm with the insurer in writing.'),('Build a savings option.','Ask for a simple monthly plan if you would rather save a small amount each month instead of insuring.'),('Talk to your vet.','Ask your vet about typical costs for your pet\'s breed and age.')],
 ['Explain these pet insurance terms in simple words with one example each: deductible, annual limit, waiting period, pre-existing condition, reimbursement rate.','I will paste two pet insurance policies. Compare them in a table and list the exclusions I should ask each company about: [paste text].','Help me build a monthly pet care budget for a 7-year-old dog that includes routine care and a small emergency fund.'],
 ['Insurance usually does not cover conditions your pet already has when you buy.','Premiums often rise as pets get older.','Ask whether you pay the vet first and claim back, or whether the vet bills the insurer.','Read reviews about how claims are handled, not only the price.'],
 [('Is pet insurance worth it?','It depends on your pet, your savings and the policy. AI can help you compare, but the decision is yours.'),('Can AI tell me what is wrong with my pet?','No. For health concerns, contact a vet.'),('Can I use AI to read a vet quote?','Yes. Paste the line items without personal details and ask for a plain explanation, then ask your vet about anything unclear.')],
 ['use-ai-for-pet-care-questions','how-to-use-ai-to-understand-a-utility-or-insurance-bill','ai-for-pet-groomers-and-dog-walkers'])

# ---------- GLOSSARY ----------
mk('what-is-bluetooth-in-plain-english','What Is Bluetooth? A Plain-English Explanation','What Bluetooth is, how phones connect to headphones and cars with it, and how to keep it safe and simple.',
 'Bluetooth is a way for two nearby devices to talk to each other without a cable. It is how your phone plays music through a speaker, connects to a hearing aid or links to your car for hands-free calls. It works over short distances, usually within a few metres.',
 [('Turn it on.','Open the settings on your phone or tablet and switch Bluetooth on. A small icon usually appears at the top of the screen.'),('Put the other device in pairing mode.','Headphones and speakers usually have a button to hold until a light blinks. The manual shows how.'),('Choose it on your phone.','Pick the device name from the list of available devices. Confirm any code shown on both screens.'),('Test it.','Play a sound or make a call to check the connection works.'),('Turn it off when not needed.','This saves battery and means nothing can try to connect to your phone by accident.')],
 ['Explain Bluetooth to me like I am new to phones. Then give me a step-by-step list to connect wireless headphones to my [phone model].','My Bluetooth speaker will not connect to my phone. Ask me questions one at a time to find the problem.','What is the difference between Bluetooth and Wi-Fi, in two short paragraphs?'],
 ['Only accept pairing requests you started yourself.','Remove old devices from your list if you no longer use them.','Keep your phone updated, since updates fix security problems.','Bluetooth is not the internet. It only connects nearby devices.'],
 [('Does Bluetooth use my data plan?','No. It connects devices directly. An app playing music over Bluetooth may still use data if it streams.'),('Why does my Bluetooth keep disconnecting?','Distance, low battery and other devices nearby can all interfere. Restarting both devices often helps.'),('Is Bluetooth safe?','It is generally safe when you keep devices updated and only pair with things you recognise.')],
 ['what-is-a-vpn-in-plain-english','keep-your-phone-and-computer-updated-safely','smart-home-basics-for-beginners'])

urls=[]
for g in G:
    url='https://riside.com/guides/%s/'%g['slug']; urls.append((g,url))
    h=head
    h=re.sub(r'<title>.*?</title>','<title>%s | Riside Academy</title>'%e(g['title']),h)
    for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*']:
        h=re.sub(pat,'\\g<1>'+e(g['desc']),h)
    h=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+e(g['title'])+' | Riside Academy',h)
    h=re.sub(r'(rel="canonical" href=")[^"]*','\\g<1>'+url,h)
    h=re.sub(r'(<meta property="og:url" content=")[^"]*','\\g<1>'+url,h)
    ld=[{"@context":"https://schema.org","@type":"Article","headline":g['title'],"description":g['desc'],"mainEntityOfPage":url,"inLanguage":"en","datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":"Riside Academy"},"publisher":{"@id":"https://riside.com/#org"},"image":"https://riside.com/images/og-image.jpg?v=2"},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g['faq']]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://riside.com/"},{"@type":"ListItem","position":2,"name":"Guides","item":"https://riside.com/guides/"},{"@type":"ListItem","position":3,"name":g['title'],"item":url}]}]
    # related: other class-finder pages plus given ones
    rl=list(g['related'])+[x['slug'] for x in G if x['slug']!=g['slug']][:3]
    rel=''
    for r in rl:
        t=re.search(r'<h1>(.*?)</h1>',open('guides/%s/index.html'%r).read()).group(1) if os.path.exists('guides/%s/index.html'%r) else next(x['title'] for x in G if x['slug']==r)
        rel+='<li><a href="/guides/%s/">%s</a></li>'%(r,t)
    page=(h+'<script type="application/ld+json">'+json.dumps(ld)+'</script>\n'+style+body_open+
     '<p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / %s</p>\n<article><h1>%s</h1><p class="lede">%s</p>'%(e(g['title']),e(g['title']),g['lede'])+
     g['body']+'<h2>More guides</h2><ul class="related">%s<li><a href="/ai-classes/">Live AI classes by city</a></li></ul></article>'%rel+foot)
    os.makedirs('guides/'+g['slug'],exist_ok=True)
    open('guides/%s/index.html'%g['slug'],'w').write(page)
gi=open('guides/index.html').read()
add=''.join('<li><a href="/guides/%s/">%s<span>%s</span></a></li>'%(g['slug'],e(g['title']),e(g['desc'])) for g,_ in urls if '/guides/%s/'%g['slug'] not in gi)
if add:
    gi=gi.replace('<h2>Getting started</h2><ul class="grid">','<h2>Getting started</h2><ul class="grid">'+add,1); open('guides/index.html','w').write(gi)
sm=open('sitemap.xml').read()
for g,u in urls:
    if u not in sm:
        sm=sm.replace('</urlset>','  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>'%(u,TODAY))
open('sitemap.xml','w').write(sm)
print('done',len(urls))
