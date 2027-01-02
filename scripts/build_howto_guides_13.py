#!/usr/bin/env python3
"""Writes scam-check, profession, glossary and how-to guides (run 2027-01-02, batch 13) to /guides/<slug>/index.html. Idempotent. Reuses the pillar template."""
import re, json, os, html
e=lambda x:html.escape(x,quote=True)
tpl=open('guides/how-to-write-a-good-prompt/index.html').read()
head=tpl[:tpl.index('<script type="application/ld+json">')]
style=re.search(r'<style>.*?</style></head>',tpl,re.S).group(0)
body_open=tpl[tpl.index('<body>'):tpl.index('<main>')+6]
foot=tpl[tpl.index('</main>'):]
TODAY='2027-01-02'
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



# ---------- BATCH 12 DATA ----------
def m(slug,title,desc,lede,steps,prompts,tips,faq,related,extra=''):
    mk(slug,title,desc,lede,[tuple(s.split('|',1)) for s in steps],prompts,tips,[tuple(f.split('|',1)) for f in faq],related,extra)

# ---------- BATCH 13 DATA ----------
def m(slug,title,desc,lede,steps,prompts,tips,faq,related,extra=''):
    mk(slug,title,desc,lede,[tuple(s.split('|',1)) for s in steps],prompts,tips,[tuple(f.split('|',1)) for f in faq],related,extra)

# ---- SCAM CHECKS ----

m("is-a-text-that-appears-to-come-from-my-own-number-a-scam","Is a Text Message That Appears to Come From My Own Number a Scam?","How scammers fake the sender on a text or call, including your own number, and what to do when it happens.",
 "You get a message that seems to come from your own phone number, often saying your account is unlocked, a bill is paid or there is a gift for you. Scammers can fake the sender shown on a message. Seeing your own number is a sign of a spoofed text, not a glitch you need to fix.",
 ["Do not tap the link.|Links in these messages lead to fake sites that collect passwords.","Do not reply.|Even replying STOP can confirm your number is active.","Delete and report.|Forward the text to 7726 (SPAM) where your carrier supports it, then delete it.","Check your real accounts.|Open your carrier or bank app yourself if you are worried.","Update your phone.|Keep the system and apps up to date for better filtering.","Tell family.|Others may get similar messages."],
 ["I received a text that looks like it came from my own phone number with a link. Explain what it means and what to do.","Write a short message to my family telling them about spoofed texts and not to click links.","Explain how spoofing works in plain words with a simple example."],
 ["Your phone number is not hacked just because of this message.","Carriers offer free spam reporting, so use it.","Turn on filtering for unknown senders in your messaging settings.","Never enter your password after tapping a link in a text."],
 ["Has someone hacked my phone?|Usually not. They faked the sender. Change your passwords if you clicked a link and entered details.","How do I block it?|Block the number, filter unknown senders and report the text.","Can AI read my texts?|Only if you paste one in. Remove private details first."],
 ["how-to-spot-an-ai-scam-text","how-to-block-spam-calls-and-texts","keep-private-information-safe-using-ai"],REPORT)

m("is-a-qr-code-on-a-parking-meter-or-sign-a-scam","Is a QR Code on a Parking Meter or Sign a Scam?","How fake stickers on parking meters, posters and menus send you to payment pages run by scammers, and how to check before you scan.",
 "Scammers stick fake QR codes over real ones on parking meters, charging stations and notices. Scanning sends you to a lookalike payment page that takes your card details. You can stay safe by checking the code and using the official app instead.",
 ["Look at the sticker.|A code stuck on top of the meter or printed on a loose sticker is suspicious.","Check the web address.|After scanning, read the address your phone shows before you tap it.","Use the official app.|Install the parking or utility app from your phone's app store and pay there.","Pay at the machine.|Many meters still take coins or cards.","Never enter more than needed.|A parking page should not ask for your birth date or bank login.","Report the sticker.|Tell the local authority or business about a tampered code."],
 ["Explain how to check whether a QR code on a parking meter is safe before I pay.","Write a short note I can send to my town council about a suspicious QR code sticker.","List steps to stay safe when a QR code asks for my card details."],
 ["A code that covers another code is a red flag.","Your phone camera shows the web address before you open it.","Spelling errors in the address are warning signs.","Bookmark the official payment site for your city."],
 ["What if I already paid?|Call your bank or card provider right away and ask about a chargeback or card replacement.","Are all QR codes unsafe?|No, but check the source and the address each time.","Can AI scan a code for me?|Some phone apps can. Do not upload codes to unknown sites."],
 ["what-is-a-qr-code-in-plain-english","travel-scams-to-avoid","phishing-emails-how-to-spot"],REPORT)

m("is-a-charity-call-after-a-disaster-a-scam","Is a Charity Call or Message After a Disaster a Scam?","How fake charities appear after storms, fires and floods, and how to check a charity before you give.",
 "After a major storm, fire or flood, fake fundraisers and phone calls appear within hours. They use real news and real emotion to take donations. You can still give generously while checking who receives your money.",
 ["Do not give by phone or text under pressure.|Real charities understand if you want time.","Find the charity yourself.|Use its real website, not a link in a message.","Check its registration.|Look it up on your national charity register or a charity rating site.","Avoid gift cards and cash apps.|These are hard to trace and rarely used by real charities.","Be careful with crowdfunding.|Look for verified organizers and real updates.","Keep a record.|Save your receipt for tax purposes."],
 ["Someone phoned asking for a donation for storm victims. Write questions I can ask to check if the charity is real.","Help me make a short list of trusted ways to donate after a disaster in my country: [country].","Explain how to check a charity's registration in plain words."],
 ["Names that copy well-known charities are common.","Say no thanks to any caller who becomes pushy.","Giving to local organizations you already know is often safest.","Ask how much of each donation goes to the cause."],
 ["What if I gave to a fake charity?|Contact your bank or card provider and report it with the links below.","Can I donate through social media?|Only when the page links back to a verified charity.","Can AI find charities?|It can suggest how to check them. Verify on official registers."],
 ["protect-your-business-from-ai-scams","write-a-thank-you-note-with-ai","what-to-do-if-you-fall-for-a-scam"],REPORT)

m("is-a-call-saying-my-power-will-be-cut-off-a-scam","Is a Call or Text Saying My Power or Gas Will Be Cut Off a Scam?","How fake utility disconnection threats work, and how to check your real account without paying a scammer.",
 "A caller or text says your electricity, gas or water will be shut off in an hour unless you pay by gift card, cash app or prepaid card. Real utilities send notices by mail first and do not demand instant payment in unusual ways.",
 ["Stay calm.|The threat of an immediate shutoff is the pressure tactic.","Hang up.|Do not call back a number from the message.","Check your bill.|Use the phone number or app on a recent statement.","Never pay by gift card.|No real utility asks for this.","Ask about your account.|The real company can confirm any balance.","Report the attempt.|Let your utility know scammers are using its name."],
 ["I got a call that my power will be shut off in an hour unless I pay now. Explain how to confirm my real account status.","Write a short script to say to a caller pushing for immediate payment.","List warning signs that a utility call is not genuine."],
 ["Real utilities mail notices and allow time to resolve bills.","Caller ID can be faked.","Small businesses get these calls too, often at busy times.","Set up account alerts in your utility's official app."],
 ["What if I already paid?|Call your bank or the payment service at once and report it with the links below.","Could my bill actually be overdue?|Check the statement or log in to the real site.","Can AI help?|It can help with a script and a checklist but cannot confirm your account."],
 ["use-ai-to-lower-your-monthly-bills","tech-support-pop-up-scams","phishing-emails-how-to-spot"],REPORT)

m("is-a-subscription-renewal-invoice-email-a-scam","Is a Subscription Renewal or Invoice Email I Did Not Expect a Scam?","How fake renewal and invoice emails pretend to be from well-known brands and push you to call a number or click a link.",
 "An email says your antivirus, cloud storage or streaming service has renewed for a large amount and gives a number to call for a refund. Calling puts you in touch with scammers who ask for remote access or card details. The charge usually does not exist.",
 ["Do not call the number.|Fake invoices want you to phone and panic.","Check your bank.|See whether a real charge appears on your account.","Log in the normal way.|Go to the company's official site or app yourself.","Look at the email address.|Mismatched or free addresses are warning signs.","Do not open attachments.|Fake invoices often hide harmful files.","Delete and report.|Use the report phishing option in your email."],
 ["I received an email saying I was charged for a subscription I do not have and to call a number. Explain how to check safely.","Write a checklist to review my real subscriptions and charges.","Explain why invoice scams ask you to call instead of click."],
 ["Look for mistakes in spelling and branding.","Real receipts do not ask for remote access.","Check your real accounts at least once a month.","Keep your email filters on."],
 ["What if I called the number?|Hang up, do not allow remote access and check your bank. Contact your bank if you shared card details.","How do I find real subscriptions?|Check your bank statements and app store subscription lists.","Will AI see my email?|Only if you paste it. Remove private details first."],
 ["phishing-emails-how-to-spot","is-a-customer-service-number-from-a-search-result-a-scam","use-ai-to-lower-your-monthly-bills"],REPORT)

m("is-a-puppy-or-pet-for-sale-online-a-scam","Is a Puppy or Pet for Sale Online a Scam?","How fake pet sellers use cute photos and deposits to cheat buyers, and how to check a breeder or shelter safely.",
 "A website or social media ad offers a puppy or kitten at a low price and asks for a deposit, shipping fee or insurance payment. The animal does not exist, and new fees keep appearing. Careful checks protect your money and help you find a real, healthy pet.",
 ["Ask to meet.|Insist on seeing the animal in person or on a live video call.","Reverse search the photos.|Scammers reuse the same pictures.","Check the seller.|Look for real reviews, a phone number and a physical address.","Avoid deposits by gift card or transfer.|Use a method with buyer protection where possible.","Visit a shelter.|Local rescues are trustworthy and often cheaper.","Talk to a vet.|Ask about local breeders they recommend."],
 ["I found a puppy for sale online. Write questions to ask the seller and warning signs to watch for.","Make a checklist for choosing a responsible breeder or local rescue.","Explain how to do a reverse image search on my phone."],
 ["Unusually low prices are a warning sign.","Sellers who refuse video calls are suspicious.","Shipping animals by courier for a fee is a common trick.","Rescues and shelters will let you visit."],
 ["What if I already paid a deposit?|Contact your bank or payment app and report the scam with the links below.","Is it safe to buy a pet online?|It can be if you see the animal and the seller is verified.","Can AI judge a seller?|It can help write questions. It cannot verify the animal exists."],
 ["romance-and-friendship-scams-online","is-a-too-cheap-apartment-rental-listing-a-scam","ask-ai-about-a-photo"],REPORT)

# ---- PROFESSIONS ----
m("ai-for-dog-walkers-and-pet-sitters","AI for Dog Walkers and Pet Sitters","Practical ways pet care workers can use free AI for booking messages, care notes, prices and marketing.",
 "Dog walkers and pet sitters handle many clients, keys, routines and messages. Free AI tools can draft friendly replies, organize care notes and write ads. You still decide prices and safety rules and keep animals first.",
 ["List your services.|Write what you offer, your area and your hours.","Draft a booking message.|Ask AI for a polite reply that covers price, dates and a meet-and-greet.","Create a care sheet.|Make a one-page form for feeding, medicine, vet and emergency contacts.","Write a cancellation policy.|Keep it short and clear.","Make a weekly schedule.|Ask AI to arrange walks by area to save time.","Write a simple ad.|Produce text for a local group or flyer."],
 ["Write a friendly reply to a new client asking about dog walking for a 10-year-old terrier, including price $[amount] and a meet-and-greet.","Create a one-page pet care form with fields for feeding, medicine, vet and emergency contacts.","Write a short flyer for my pet sitting service in [neighborhood]."],
 ["Check local rules for pet businesses and insurance.","Never rely on AI for medical advice about an animal.","Keep client details private and do not paste keys or alarm codes.","Read every message before sending."],
 ["Can AI set my prices?|It can suggest factors. Check local rates yourself.","Should I give AI client names?|Use first names only, and no addresses or codes.","Is this only for professionals?|No, friends and family who pet sit can use it too."],
 ["ai-for-small-business-getting-started","make-a-simple-business-plan-with-ai","ai-for-trades-and-home-service-businesses"])


m("ai-for-bookkeepers-and-small-accountants","AI for Bookkeepers and Small Accountants","Ways bookkeepers can use free AI for client emails, checklists, explanations and training notes without sharing private financial data.",
 "Bookkeepers and small accounting practices repeat the same explanations and reminders every month. Free AI can draft client messages, build checklists and explain terms in plain words. Private figures and identity numbers should never be pasted in.",
 ["List repeat tasks.|Write down monthly reminders and requests.","Draft client emails.|Ask for a polite reminder about missing receipts.","Make a checklist.|Create a year-end document list.","Explain terms.|Ask AI to explain accruals or depreciation in simple words.","Prepare meeting notes.|Summarize key questions without client numbers.","Review your wording.|Check that letters are clear and kind."],
 ["Write a polite monthly email asking a client to send missing receipts by the 10th.","Create a year-end document checklist for a small sole trader.","Explain depreciation in plain words for a client who owns a food truck."],
 ["Never paste tax IDs, account numbers or full statements.","Check all tax rules with official sources.","Keep your professional judgment in charge.","Follow your local regulator's rules on confidentiality."],
 ["Can AI do my clients' bookkeeping?|It can help with writing and planning, but you must check numbers yourself.","Is it safe to use client data?|Use made-up examples and remove names.","Will AI know local tax law?|Not reliably, so verify with official sources."],
 ["ai-for-insurance-agents-and-brokers","organize-receipts-and-records-for-tax-time","ai-for-small-business-getting-started"])

m("ai-for-florists-and-garden-centers","AI for Florists and Garden Centers","How florists and garden shops can use free AI for seasonal plans, care cards, event quotes and social posts.",
 "Florists and garden centers work with seasons, holidays and busy weeks. Free AI can help plan stock, write care cards and draft event quotes. Local knowledge of your plants and customers stays yours.",
 ["Plan the season.|Ask for a calendar of holidays and what sells.","Write care cards.|Create short instructions for common plants and bouquets.","Draft event quotes.|Outline a wedding or funeral arrangement quote with clear terms.","Write social posts.|Ask for three short posts each week.","Answer common questions.|Prepare replies about delivery and timing.","Train staff.|Make a one-page handling guide."],
 ["Write a plain care card for a gift bouquet of tulips and roses, in five short lines.","Draft a quote email for a wedding with 8 table arrangements and a bridal bouquet.","Write three short social posts for a garden center opening its spring stock."],
 ["Check plant safety for pets before advising customers.","Confirm local climate details yourself.","Do not share customer details with AI tools.","Review every message before it goes out."],
 ["Can AI identify plants?|Some photo tools can, but verify before advising customers.","Can it set prices?|It can suggest structure. You know your costs.","Is this useful for a hobby grower?|Yes, for care notes and garden planning."],
 ["ai-for-small-business-getting-started","ai-for-etsy-sellers-and-craft-makers","garden-planning-with-ai"])

m("ai-for-tutors-and-music-teachers","AI for Tutors and Private Music Teachers","How private tutors and music teachers can use free AI for lesson plans, practice charts, parent messages and scheduling.",
 "Tutors and music teachers plan lessons for many ages and levels. Free AI can suggest lesson outlines, practice charts and friendly notes to parents. You know each student, so you adapt every plan.",
 ["Describe the student.|Give age, level and goals without names.","Ask for a lesson outline.|Request a 30-minute plan with a warm-up and review.","Make a practice chart.|Create a weekly table students can tick off.","Draft parent notes.|Write progress updates that are kind and specific.","Plan a recital or test day.|Ask for a checklist and timeline.","Create quizzes.|Generate short questions, then check answers yourself."],
 ["Write a 30-minute lesson plan for a 10-year-old beginner piano student learning C major.","Create a weekly practice chart for a teenager preparing for a math test.","Draft a short, warm progress note to a parent about a student improving steadily."],
 ["Check facts and answer keys yourself.","Do not share student names or school records.","Adjust plans to each learner.","Keep parents informed about how you use tools."],
 ["Can AI replace my teaching?|No. It saves time on drafts so you can focus on students.","Is it accurate with maths?|It can make errors, so check every answer.","Can students use it?|Only in ways you agree and supervise."],
 ["ai-for-teachers-getting-started","learn-guitar-or-piano-with-ai-help","ai-for-small-business-getting-started"])

m("ai-for-farmers-market-and-food-truck-vendors","AI for Farmers Market and Food Truck Vendors","How market stall holders and food truck owners can use free AI for menus, signs, pricing notes and event applications.",
 "Market vendors and food truck owners juggle menus, permits, prep lists and event sign-ups. Free AI can draft signs, prep checklists and applications. Food safety rules and real costs still need your check.",
 ["List your items.|Write what you sell and the costs of each.","Draft a menu.|Ask for clear names and short descriptions.","Make a prep list.|Create a checklist by day and event size.","Write sign text.|Ask for short, friendly signs and allergen notes.","Fill in applications.|Draft answers for event organizers.","Plan a slow day.|Ask for ideas to use unsold stock safely."],
 ["Write a short menu with five items for a taco food truck, each with a one-line description.","Create a prep checklist for a Saturday farmers market with a 2-person stall.","Draft a short application to a local festival for a coffee stand."],
 ["Check local food safety and permit rules.","Label allergens carefully and check them yourself.","Do not rely on AI for costs. Use your real receipts.","Keep customer data private."],
 ["Can AI price my items?|It can outline the method. Use your real ingredient costs.","Is this useful for a bake sale?|Yes, for signs and checklists.","Can AI check food safety?|Not reliably. Use official local guidance."],
 ["ai-for-small-business-getting-started","ai-for-restaurants-cafes-and-food-businesses","make-a-simple-business-plan-with-ai"])

# ---- HOW-TOS ----
m("build-a-post-holiday-budget-reset-with-ai","Build a Post-Holiday Budget Reset With AI","A simple way to review holiday spending, list bills and set a realistic monthly budget using free AI and no private account numbers.",
 "January is a good time to see where the holidays left your budget. Free AI can help you sort spending into groups and draft a simple monthly plan. Use rounded numbers and never paste account details.",
 ["Gather rough numbers.|Write your income and main bills in a list.","Group spending.|Use groups like housing, food, travel, gifts and fun.","Ask AI to build a table.|Paste only rounded totals and ask for a simple monthly plan.","Find one or two savings.|Ask for ideas that fit your life.","Plan for next December.|Set a small monthly amount for gifts.","Review monthly.|Keep it on a calendar reminder."],
 ["Here are my rounded monthly numbers: income $[x], rent $[x], food $[x], bills $[x], holiday debt $[x]. Build a simple budget table.","Suggest five low-effort ways to cut spending without feeling deprived.","Help me plan a small monthly gift fund for next December."],
 ["Use round numbers, not exact account details.","Write goals in plain language.","Include small treats so the budget lasts.","Review with a trusted family member if you share finances."],
 ["Is AI a financial adviser?|No. It helps you organize. For big decisions speak to a qualified adviser.","What if I am in debt?|Free debt advice services exist in most countries, so ask your bank or a non-profit.","Should I paste my bank statement?|No. Use rounded totals only."],
 ["use-ai-to-lower-your-monthly-bills","organize-receipts-and-records-for-tax-time","use-ai-to-set-new-year-goals-that-you-will-keep"])

m("plan-a-winter-staycation-with-ai","Plan a Winter Staycation With AI","How to build a relaxing, low-cost few days at home or nearby with a day-by-day plan from free AI.",
 "A staycation means taking time off and enjoying your own area. Free AI can suggest local activities, simple menus and a relaxed schedule. It is a good way to rest after a busy season without travel costs.",
 ["Choose your dates.|Pick two to four days.","Describe your area.|Give your town and what you enjoy.","Ask for a plan.|Request a relaxed day-by-day list with indoor and outdoor options.","Check hours.|Confirm opening times on official sites.","Plan meals.|Ask for simple recipes and one special meal.","Set boundaries.|Decide what chores wait until after."],
 ["Plan a 3-day winter staycation in [town] for two adults who like museums, soup and short walks. Include free options.","Suggest a cozy menu for three days with easy recipes.","Write a checklist for making my home relaxing for a staycation."],
 ["Check weather and opening hours before heading out.","Ask AI for alternatives if plans fall through.","Mix one active and one restful item each day.","Tell a neighbor or friend your plans."],
 ["Does AI know what is open near me?|Not reliably, so confirm on official sites.","Can I do this on a budget?|Yes. Ask for free and low-cost ideas.","Is it good for families?|Yes. Mention ages and interests."],
 ["plan-a-trip-itinerary-with-ai","weekly-meal-plan-with-ai","organize-your-day-with-ai"])

m("write-thank-you-notes-after-the-holidays-with-ai","Write Thank-You Notes After the Holidays With AI","A quick method for writing warm, personal thank-you notes for gifts and hosting using free AI as a drafting helper.",
 "Thank-you notes matter, but writing a dozen of them can feel like a chore. Free AI can give you a warm draft that you personalize. A few real details from you make each note sincere.",
 ["List your gifts and givers.|Note who sent what and one detail about them.","Choose a tone.|Warm, short and simple works best.","Ask AI for a draft.|Give the gift and one personal detail.","Add your own line.|Mention a memory or how you will use it.","Read aloud.|Change anything that does not sound like you.","Send.|Write it by hand or send a kind email."],
 ["Write a three-sentence thank-you note to my aunt for a hand-knit scarf. Mention I wore it on a walk today.","Write a short thank-you email to a neighbor who hosted a holiday dinner.","Give me five opening lines for thank-you notes that are warm but not over the top."],
 ["Keep each note to three or four sentences.","Mention the gift and how you will use it.","Avoid copying the same draft for everyone.","Send within a few weeks, but late is better than never."],
 ["Is a typed note okay?|Yes, a sincere note in any form is welcome.","Will AI sound fake?|It can, so add real details.","What if I did not like the gift?|Thank them for the thought and avoid claims you do not mean."],
 ["write-a-thank-you-note-with-ai","write-a-letter-to-a-grandchild-with-ai","organize-your-day-with-ai"])

m("return-or-exchange-a-gift-with-ai-help","Return or Exchange a Gift With AI Help","How to check return rules, draft a polite request and keep your records when a gift does not fit or work.",
 "Gifts sometimes arrive in the wrong size or as a duplicate. Free AI can help you understand a return policy and write a polite message. Keep the receipt or gift receipt and act before the return window closes.",
 ["Find the policy.|Look on the store's official site or receipt.","Gather proof.|Locate the gift receipt, order number and packaging.","Paste the policy text.|Ask AI to summarize what is allowed and the deadline.","Write a request.|Ask for a draft email or script for the counter.","Track the return.|Note the date and reference number.","Check your refund.|Look for the credit within the time promised."],
 ["Here is a store's return policy text: [paste]. Summarize what I need, the deadline and any fees.","Write a polite email asking to exchange a sweater for a different size, order number [number].","Write a short script for asking at the service desk for store credit."],
 ["Keep original packaging until you are sure.","Do not share card numbers with AI.","A calm, polite tone usually gets better results.","Check if sales items are excluded."],
 ["What if the store refuses?|Ask about store credit or contact the manufacturer. Your local consumer agency can advise.","Can AI read the policy?|Yes if you paste the text, but check the official wording.","Can I return a gift without a receipt?|Sometimes, at the store's discretion."],
 ["write-a-complaint-letter-with-ai","use-ai-to-lower-your-monthly-bills","organize-receipts-and-records-for-tax-time"])

m("check-your-credit-report-for-mistakes-with-ai","Check Your Credit Report for Mistakes With AI","A plain-English way to read a credit report, spot errors and write a dispute letter using free AI without sharing your full numbers.",
 "A credit report lists accounts and payment history. Mistakes can cost you money on loans and insurance, so checking once a year is wise. Free AI can explain terms and help you write a dispute letter, but never paste your full personal numbers.",
 ["Get your report.|Use your country's official free report service.","Go through it slowly.|Check names, addresses, accounts and balances.","Mark anything unfamiliar.|Note accounts you do not recognize.","Ask AI to explain terms.|Paste short phrases without account numbers.","Draft a dispute.|Ask AI for a letter and fill in details yourself.","Follow up.|Keep copies and dates of everything."],
 ["Explain the terms 'delinquent', 'inquiry' and 'utilization' on a credit report in simple words.","Write a dispute letter template for an account on my credit report that is not mine, leaving placeholders for my details.","Make a checklist for reviewing my credit report once a year."],
 ["Use only official report sources, not ads or lookalike sites.","Unfamiliar accounts can mean identity theft.","Consider a fraud alert or freeze if needed.","Never paste your social security or national ID number."],
 ["Is this free?|Many countries offer free reports. Check the official agency site.","Will AI fix my score?|No. It helps you read and write letters.","What if it is identity theft?|Follow the recovery steps in the related guide and report it."],
 ["recover-from-identity-theft-checklist","keep-private-information-safe-using-ai","use-ai-to-lower-your-monthly-bills"])

m("prepare-for-a-winter-storm-or-power-cut-with-ai","Prepare for a Winter Storm or Power Cut With AI","Build a household checklist, contact list and simple plan for snow, ice or a power outage using free AI.",
 "Winter storms can cut power and block roads. A short plan made in advance reduces stress. Free AI can draft a checklist that fits your home and household, and you can print it or keep it in your phone.",
 ["Describe your home.|Include heating type, pets, medicines and who lives there.","Ask for a checklist.|Request items for food, water, light and warmth.","Check your supplies.|Tick off what you have and buy what is missing.","List contacts.|Write down neighbors, family, utility and local emergency numbers.","Plan for medicines.|Ask your pharmacist about keeping supplies.","Keep the plan handy.|Print it and store a copy in your phone."],
 ["Make a winter storm checklist for a two-person home with a gas stove and electric heat, including medicines and a pet.","Write a one-page contact list template for a power outage.","Explain how to stay warm safely without a furnace and what to avoid."],
 ["Never run generators or grills indoors.","Check on older neighbors if it is safe.","Charge phones before a storm.","Use official weather and utility sources for updates."],
 ["Can AI give weather warnings?|No. Use your official weather service.","Is this medical advice?|No. Ask your doctor or pharmacist about medicine storage.","How much water should I store?|Check guidance from your local emergency agency."],
 ["winterize-your-home-checklist","winter-driving-and-emergency-car-kit-checklist-with-ai","make-a-medication-list-with-ai"])

m("cancel-unused-subscriptions-with-ai-help","Cancel Unused Subscriptions With AI Help","Find forgotten subscriptions, check what you really use and write a cancellation message with free AI.",
 "Streaming, apps, magazines and trial offers can quietly add up. An annual review helps you keep what you enjoy and stop paying for the rest. Free AI can help you make a list and write cancellation requests.",
 ["Check bank and card statements.|Look back three months for repeat charges.","Make a list.|Write each service, price and how often it bills.","Mark keep, cancel or think.|Ask AI to help you weigh value.","Find how to cancel.|Use the company's official site or app.","Write a request.|Ask AI for a short cancellation email if needed.","Save confirmation.|Keep a screenshot or email."],
 ["Here is my list of subscriptions with prices: [list]. Help me decide which to keep, cancel or review.","Write a short email asking to cancel my subscription and confirm that no further charges will be taken.","Make a yearly calendar reminder plan for checking subscriptions."],
 ["Look at free trials that converted to paid.","Cancel before a renewal date.","Do not use a number from a search ad to cancel.","Your app store lists subscriptions in settings."],
 ["Is it safe to paste my subscriptions?|Yes if you leave out account numbers.","What if the company makes it hard?|Ask your card provider about stopping future charges.","Will AI cancel for me?|No, you still do it yourself."],
 ["use-ai-to-lower-your-monthly-bills","is-a-subscription-renewal-invoice-email-a-scam","write-a-complaint-letter-with-ai"])

m("start-seeds-indoors-with-ai-help","Start Seeds Indoors With AI Help","A simple seed-starting calendar and supply list for late winter using free AI, tuned to your local last frost date.",
 "Starting seeds indoors in late winter saves money and lets you grow varieties you cannot always buy as plants. Free AI can build a calendar from your local last frost date and list what you need. Check local garden advice for exact timing.",
 ["Find your last frost date.|Use a local extension service or weather source.","List what you want to grow.|Pick a few easy plants first.","Ask AI for a calendar.|Give it the frost date and the seed packets.","Gather supplies.|Trays, soil mix, light, labels.","Check seedlings daily.|Look for moisture, light and growth.","Harden off.|Move plants outdoors gradually before planting."],
 ["My last frost date is [date]. Make a seed-starting calendar for tomatoes, peppers and basil.","List supplies for starting seeds on a sunny windowsill.","Explain in simple words how to harden off seedlings."],
 ["Read the seed packet for depth and timing.","Too little light makes tall weak seedlings.","Start small so you can manage them.","Label every tray."],
 ["Will AI know my climate?|Only from what you tell it, so give your region and check local sources.","Do I need grow lights?|A very sunny window may do, but lights help.","What if seedlings fail?|Try again. It is normal to learn as you go."],
 ["garden-planning-with-ai","winterize-your-home-checklist","learn-something-new-with-ai"])

m("learn-a-language-with-ai-in-15-minutes-a-day","Learn a Language With AI in 15 Minutes a Day","A gentle routine for using free AI to practice vocabulary, conversation and listening for a new year language goal.",
 "Many people pick a language as a new goal. Free AI can act like a patient practice partner. Fifteen minutes a day of speaking and listening beats an occasional long session.",
 ["Pick one language.|Decide your reason, such as travel or family.","Set a tiny daily time.|Choose 15 minutes at the same time each day.","Ask for a first lesson.|Request greetings and ten useful words.","Practice conversation.|Ask AI to role-play simple situations like a cafe.","Ask for corrections.|Have it explain mistakes kindly.","Review weekly.|Ask for a short quiz on what you learned."],
 ["I am a beginner in [language]. Teach me ten useful travel phrases with pronunciation in English letters.","Pretend you are a cafe waiter in [language]. Speak slowly and correct my mistakes.","Make a 7-day plan of 15 minutes a day for learning basics of [language]."],
 ["AI can make mistakes in less common languages, so double-check with a reliable source.","Listening to native speakers helps a lot.","Short and regular beats long and rare.","Celebrate small wins."],
 ["Can AI replace a class?|It is a helpful partner, but a teacher or group adds feedback.","Is pronunciation reliable?|Not always, so listen to native audio too.","How long until I can talk?|It varies. Regular practice matters most."],
 ["learn-something-new-with-ai","use-ai-to-set-new-year-goals-that-you-will-keep","build-a-morning-routine-with-ai"])

m("update-your-resume-for-the-new-year-with-ai","Update Your Resume for the New Year With AI","A step-by-step way to refresh your resume, add recent achievements and tailor it to a job using free AI.",
 "A new year is a good time to refresh your resume, even if you are not looking for work. Free AI can turn your notes into clear bullet points and tailor wording for a job. You check every fact so it stays true.",
 ["List recent wins.|Write what you did, for whom and what changed.","Paste your current resume.|Remove your address and phone first.","Ask for clearer bullets.|Request action verbs and numbers where true.","Tailor it.|Paste a job ad and ask which skills to highlight.","Check facts.|Make sure every claim is accurate.","Save versions.|Keep one master and a copy for each application."],
 ["Here are notes about my last job: [notes]. Turn them into four resume bullets that start with action verbs.","Here is a job ad: [paste]. Which of my skills should I highlight, and what is missing?","Write a two-line summary for my resume if I am returning to work after a break."],
 ["Never invent achievements.","Keep it to one or two pages.","Remove private details before pasting.","Ask a friend to proofread."],
 ["Will employers know I used AI?|Focus on honest, clear content in your own voice.","Should I include old jobs?|Usually the last 10 to 15 years, but use judgment.","Can AI write a cover letter?|Yes, as a draft for you to personalize."],
 ["job-search-after-50-with-ai","write-a-cover-letter-with-ai","prepare-for-a-job-interview-with-ai"])

m("track-a-new-fitness-habit-with-ai","Track a New Fitness Habit With AI","Build a gentle weekly movement plan and simple tracker with free AI, with safety notes for beginners.",
 "New year fitness goals work best when they are small and realistic. Free AI can suggest a gentle weekly plan and a one-page tracker. Talk to your doctor before starting if you have health concerns.",
 ["Choose a goal.|For example walking three days a week.","Share your limits.|Mention any pain, injuries or equipment, without medical records.","Ask for a four-week plan.|Request easy steps that build slowly.","Make a tracker.|Create a simple table to tick off days.","Reward progress.|Pick a non-food reward for each week.","Adjust.|Ask AI to make it easier or harder."],
 ["Make a four-week beginner walking plan for someone who has not exercised in a year, starting at 10 minutes.","Create a simple weekly tracker table I can print.","Suggest five gentle stretches for after a walk."],
 ["Stop if something hurts and speak to a professional.","AI is not a doctor.","Short consistent sessions are enough.","Invite a friend to join you."],
 ["Is AI advice medical?|No. Check with your doctor first.","What if I miss a week?|Restart at a comfortable level without guilt.","Does it need equipment?|Walking needs only shoes."],
 ["plan-gentle-exercise-and-walking-routines-with-ai","start-a-walking-group-with-ai-help","use-ai-to-set-new-year-goals-that-you-will-keep"])

m("sort-and-name-your-holiday-photos-with-ai-help","Sort and Name Your Holiday Photos With AI Help","A simple routine for sorting holiday photos into albums, naming them clearly and making a shareable set.",
 "After the holidays, phones are full of photos and videos. A short routine keeps the best memories easy to find. Free AI can suggest folder names and captions, while you pick favorites.",
 ["Pick a day.|Set aside 30 minutes.","Delete blurry shots.|Remove duplicates and near copies.","Create an album.|Name it with the year and event.","Choose favorites.|Mark your best ten to twenty.","Ask AI for captions.|Describe the photo and ask for short captions.","Share and back up.|Send favorites to family and keep a backup copy."],
 ["Suggest a simple album naming system for family photos by year and event.","Write a short caption for a photo of the whole family around the dinner table.","Make a checklist for backing up my photos safely."],
 ["Ask before sharing photos of other people.","Back up to two places.","Small albums are more likely to be enjoyed.","Write names and dates on old prints too."],
 ["Will AI sort my photos?|Some phone tools can group them, but you still choose favorites.","Should I upload photos to AI?|Only if you are comfortable with the tool's privacy policy.","How do I back up?|Use a cloud service or an external drive."],
 ["back-up-your-photos-and-files","ask-ai-about-a-photo","scrapbook-captions-with-ai"])

m("write-a-complaint-about-a-late-or-damaged-delivery-with-ai","Write a Complaint About a Late or Damaged Delivery With AI","How to write a calm, clear complaint about a late, missing or damaged parcel and get a fair response.",
 "Holiday deliveries often arrive late or damaged. A clear, polite complaint with the right details gets better results than an angry message. Free AI can help you draft one in minutes.",
 ["Collect details.|Order number, dates, tracking and photos of damage.","Decide what you want.|Refund, replacement or investigation.","Ask AI for a draft.|Include facts and your goal.","Send through the official channel.|Use the seller's contact page or app.","Set a deadline.|Ask for a reply within a reasonable number of days.","Escalate if needed.|Contact your card provider or consumer agency."],
 ["Write a polite complaint email about a parcel marked delivered on [date] that I never received. Order number [number]. I want a refund or replacement.","Write a short message asking a carrier to investigate a damaged box.","Make a checklist of proof to keep for a delivery complaint."],
 ["Take photos as soon as you open a damaged parcel.","Stay calm and factual.","Keep copies of all messages.","Check if your card offers purchase protection."],
 ["Who is responsible, the seller or the carrier?|Usually the seller, but it varies. Ask the seller first.","How long should I wait?|Check the seller's policy and local consumer rules.","Can AI send the message?|No, you send it yourself."],
 ["write-a-complaint-letter-with-ai","return-or-exchange-a-gift-with-ai-help","use-ai-to-lower-your-monthly-bills"])

# ---- GLOSSARY ----
m("what-is-a-qr-code-in-plain-english","What Is a QR Code? Plain English","A simple explanation of QR codes, how to scan them with a phone camera and how to stay safe.",
 "A QR code is a square pattern of black and white dots that holds a web address or other information. Your phone camera can read it. It saves typing, but scanning safely matters.",
 ["Open your camera.|Use the normal camera app.","Point at the code.|Hold steady for a second.","Read the preview.|A link appears on screen.","Check the address.|Make sure it looks right before tapping.","Tap to open.|Only if it looks safe.","Close if unsure.|Go to the official site yourself."],
 ["Explain what a QR code is in plain words and how to scan one on my [phone model].","List the warning signs that a QR code may be unsafe.","Explain how restaurants use QR codes for menus."],
 ["Do not scan codes from unknown emails.","Stickers over other codes are suspicious.","Be careful entering passwords after scanning.","Use official apps for payments."],
 ["Can a QR code hack my phone?|The code itself cannot, but the link it opens might be unsafe.","Do I need an app?|Most phones scan with the camera.","Why are QR codes everywhere?|They are quick and cheap to print."],
 ["is-a-qr-code-on-a-parking-meter-or-sign-a-scam","what-is-a-web-browser-in-plain-english","phishing-emails-how-to-spot"])


m("what-is-wi-fi-versus-mobile-data-in-plain-english","Wi-Fi Versus Mobile Data in Plain English","How Wi-Fi and mobile data differ, when each is used and how to avoid surprise charges.",
 "Wi-Fi uses a router in your home or a public hotspot. Mobile data uses your phone plan. Knowing the difference helps you avoid bills and slow speeds.",
 ["Check the top of your screen.|The Wi-Fi symbol means you are on Wi-Fi.","Open settings.|Find Wi-Fi and Mobile Data.","Join your home Wi-Fi.|Choose your network and enter the password.","Watch your data plan.|See how much data you have each month.","Use Wi-Fi for big downloads.|Updates and videos use a lot of data.","Turn off mobile data if needed.|Useful when abroad."],
 ["Explain Wi-Fi and mobile data in plain words and how to check which I am using on my [phone model].","How can I reduce the amount of mobile data I use?","What should I check before using public Wi-Fi?"],
 ["Use caution with public Wi-Fi for banking.","Streaming video uses a lot of data.","Set a data warning in your phone settings.","Ask your carrier about data roaming abroad."],
 ["Why is my internet slow?|Try restarting your router or moving closer to it.","Is public Wi-Fi safe?|Avoid sensitive activity or use your mobile data.","Can AI read my settings?|No. Describe what you see."],
 ["what-is-a-vpn-in-plain-english","what-is-a-web-browser-in-plain-english","use-ai-to-explain-error-messages"])

m("what-is-a-hashtag-in-plain-english","What Is a Hashtag? Plain English","A simple explanation of hashtags, how they work on social media and how to use them well.",
 "A hashtag is a word or phrase after a # sign that groups posts on one topic. Tapping it shows other posts using the same tag. It helps people find your posts.",
 ["Look for the # sign.|It appears before a word with no spaces.","Tap a hashtag.|See posts using the same tag.","Write your own.|Add a few relevant hashtags to a post.","Keep them short.|Use CamelCase like #GardenTips to help readability.","Avoid overuse.|Three to five is plenty.","Check meaning.|Make sure a tag is not used for something unwelcome."],
 ["Explain hashtags in plain words and suggest five for a post about a community garden.","Write a short post about my book club with three suitable hashtags.","How do I check if a hashtag has an unwanted meaning?"],
 ["No spaces or punctuation inside a hashtag.","Public posts with hashtags can be seen by anyone.","Use local tags for local groups.","Do not follow suspicious trending tags."],
 ["Do I need hashtags?|No, but they can help people find posts.","Can hashtags be private?|No. Anyone can see public posts.","Is it the same on every app?|Mostly yes, but each app has its own tips."],
 ["facebook-privacy-settings-for-beginners","what-is-a-web-browser-in-plain-english","what-is-a-screenshot-in-plain-english"])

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
