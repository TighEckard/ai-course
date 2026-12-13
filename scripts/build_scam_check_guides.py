#!/usr/bin/env python3
"""'Is this a scam?' guides for specific scams -> /guides/<slug>/index.html. Idempotent, additive (new slugs only), adds to guides/index.html (Scam safety) and sitemap.xml."""
import re, json, os, html, sys
e=lambda x:html.escape(x,quote=True)
tpl=open('guides/how-to-write-a-good-prompt/index.html').read()
head=tpl[:tpl.index('<script type="application/ld+json">')]
style=re.search(r'<style>.*?</style></head>',tpl,re.S).group(0)
body_open=tpl[tpl.index('<body>'):tpl.index('<main>')+6]
foot=tpl[tpl.index('</main>'):]
TODAY='2026-12-13'
REPORT='''<h2>Where to report it</h2><ul class="loc">
<li><b>United States.</b> Report at <a href="https://reportfraud.ftc.gov/" rel="noopener">ReportFraud.ftc.gov</a>. If you lost money online, also file at the FBI's <a href="https://www.ic3.gov/" rel="noopener">ic3.gov</a>.</li>
<li><b>Canada.</b> Call the Canadian Anti-Fraud Centre on 1-888-495-8501 or report at antifraudcentre-centreantifraude.ca, and tell your local police.</li>
<li><b>United Kingdom.</b> Forward scam texts to 7726 and scam emails to report@phishing.gov.uk. Report fraud to Action Fraud on 0300 123 2040 (England, Wales and Northern Ireland) or to Police Scotland on 101. If you paid, ring your bank at once, and 159 connects you to many UK banks.</li>
<li><b>Ireland.</b> Contact your bank straight away, then report it to your local Garda station.</li>
<li><b>Australia.</b> Report at <a href="https://www.scamwatch.gov.au/" rel="noopener">scamwatch.gov.au</a> and contact your bank at once if you paid.</li>
<li><b>New Zealand.</b> Contact Netsafe at netsafe.org.nz and your bank at once if you paid.</li></ul>'''
def cta(slug): return '<div class="cta"><h2>Learn to spot scams with a real teacher</h2><p>Our free first class covers scam checks. Small groups of 12 or fewer on Zoom, no experience needed.</p><a class="btn" href="/?src=guide-%s#reserve">Reserve a free seat</a></div>'%slug
def prompt(t): return '<div class="prompt"><small>Copy and paste</small><p>%s</p></div>'%t
G=[]
def mk(slug,title,desc,verdict,story,flags,do,already,prompts,faq,related):
    body=('<div class="tip"><b>Short answer.</b> %s</div><h2>How this scam works</h2>%s<h2>Red flags</h2><ul class="loc">%s</ul><h2>What to do right now</h2><ol class="steps">%s</ol><h2>If you already clicked, paid or shared details</h2><ul class="loc">%s</ul><h2>Ask AI to double-check a message</h2><p>Paste the message into ChatGPT, Claude or Gemini with personal details removed. AI is a good second opinion, but it cannot see who really sent it, so always confirm through an official site or phone number you look up yourself.</p>%s'%(
      verdict,''.join('<p>%s</p>'%p for p in story),''.join('<li>%s</li>'%f for f in flags),''.join('<li><b>%s</b> %s</li>'%s for s in do),''.join('<li>%s</li>'%a for a in already),''.join(prompt(p) for p in prompts))
      +REPORT+cta(slug)+'<h2>Common questions</h2>'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in faq))
    G.append(dict(slug=slug,title=title,desc=desc,lede=verdict,related=related,faq=faq,body=body))

mk('is-a-usps-text-message-a-scam','Is a USPS Text Message a Scam? How to Tell in 30 Seconds',
 'Got a text saying a USPS package is on hold? Learn the red flags, what to do if you tapped the link, and where to report it.',
 'If a text says your USPS package is held, undeliverable or needs a small fee, and it came out of nowhere with a link, it is almost certainly a scam.',
 ['The message arrives from an unknown number or an email address, claims a package could not be delivered because of an incomplete address, and asks you to tap a link to "reschedule" or pay a small redelivery fee. The link goes to a copy of the Postal Service website that collects your name, address and card number.','The trick works because so many people really are expecting a parcel. Scammers send the same text to millions of numbers and only need a few to be waiting for something.','The Postal Service says it does not send unsolicited texts or emails with links asking for personal information or payment. Texts you did ask for, such as tracking updates you signed up for, come from a short code tied to a tracking number you entered yourself.'],
 ['The text came from a normal-looking mobile number or an email address, not a tracking update you requested.','It creates urgency: the parcel will be returned in 24 hours.','It asks for a small fee, often a dollar or two, to make the card theft feel harmless.','The link is not usps.com. It may look close, with extra words or an unusual ending.','There is no tracking number, or a tracking number you do not recognize.'],
 [('Do not tap the link.','Not even to look. Some fake pages try to install software.'),('Check the real status.','Type usps.com into your browser yourself and use Tracking if you have a tracking number. If you are not expecting anything, you can stop there.'),('Report the text.','Forward it to 7726 (SPAM) so your carrier can block it, and email a screenshot to spam@uspis.gov, the Postal Inspection Service.'),('Delete it and block the number.','Then move on.')],
 ['If you entered a card number, call the bank number on the back of your card, say the card was exposed, and ask for a replacement. Do this first.','If you gave a password, change it on the real site and anywhere you reuse it.','Watch your statements for small unfamiliar charges for several weeks. Scammers often test with a small charge before a big one.','If you gave your Social Security number or date of birth, consider a free credit freeze with the three credit bureaus.'],
 ['Here is a text I received: [paste, with my name and address removed]. List the signs it might be a scam and tell me how to check the real status of a package.','Explain in plain words why a legitimate delivery service would not ask for a fee by text, and how to track a parcel safely.'],
 [('Does USPS ever text me?','Yes, but only if you signed up for tracking or Informed Delivery or you entered your number with a tracking request. Those texts do not ask for payment.'),('The text had my correct name. Is it still fake?','Yes. Scammers buy lists of names and numbers from data breaches, so a correct name proves nothing.'),('What if the link opened and I did nothing else?','Close the page and do not enter anything. Running a security scan on your phone is a sensible extra step but usually nothing more is needed.')],
 ['fake-package-delivery-text-scam','how-to-spot-an-ai-scam-text','what-to-do-if-you-fall-for-a-scam'])

mk('is-an-e-zpass-or-toll-road-text-a-scam','Is an E-ZPass or Toll Road Text a Scam? What to Check',
 'A text says you owe unpaid tolls? Learn how the toll text scam works, how to check your real account, and where to report it.',
 'If a text says you owe unpaid tolls and gives a link to pay, treat it as a scam unless you can confirm the debt by typing your toll agency address yourself.',
 ['The message says you have an outstanding toll balance and that you must pay within a day or two to avoid a late fee or a bigger penalty. The link opens a page that looks like a toll agency and asks for your card details.','The FBI has warned about waves of these texts that pretend to be toll services across many US states. The senders use the same message for everyone, so it often arrives from people who do not even own a car or have never driven on that road.','Real toll agencies send bills by mail or email to the address on your account, and you can always look up your balance on their official site.'],
 ['It names a toll agency in a state you may never have driven in.','It demands payment within hours or days under threat of a large fine.','The link is a shortened or odd web address and not the agency site you know.','It came as a text from an unknown number, not from the account you set up.','It asks for full card details but gives no invoice number you can verify.'],
 [('Do not tap the link.','Leave the page alone.'),('Check your own account.','Type your toll agency address into the browser or open its official app, and sign in. If you have an E-ZPass or similar tag, use the website printed on your account paperwork.'),('Report it.','File at ic3.gov and forward the text to 7726.'),('Delete the message.','Block the number.')],
 ['If you paid, call your card issuer using the number on the card and dispute the charge.','Ask for a new card number if you typed the full number.','Change the password on any toll account if you typed a password.','Keep a screenshot of the text and the fake page for your report.'],
 ['I got this text about unpaid tolls: [paste]. Tell me what to check and how to find out safely whether I owe anything.','Write me a short checklist for verifying a bill from any government agency before I pay it.'],
 [('How do I know if I really owe a toll?','Sign in to your account on the official site, which you type yourself. Real unpaid tolls show up there with trip dates and locations.'),('Why does it name my state?','Scammers rotate through states, so a match can be coincidence, or they may have guessed from your area code.'),('Is it safe to reply STOP?','Do not reply at all. A reply confirms your number is active. Block and report instead.')],
 ['how-to-spot-an-ai-scam-text','fake-package-delivery-text-scam','online-shopping-scams'])

mk('is-a-call-about-an-amazon-refund-a-scam','Is a Call About an Amazon Refund or Charge a Scam?',
 'A caller says Amazon charged you or owes you a refund? See how the Amazon refund scam works and what to do instead.',
 'A phone call or text claiming a suspicious Amazon charge or an overpaid refund is a scam, especially if it asks you to install software or buy gift cards.',
 ['It starts with a call or recorded message that says someone ordered an expensive item on your account, or that you are owed a refund. You are told to press 1 or call a number to cancel it. The "agent" then asks you to install a remote access app so they can "help", and may show you a fake screen that seems to show a huge refund sent by mistake. You are told to send money back, usually in gift cards, cash or a bank transfer.','Remote access lets them see your bank balance and move money between your own accounts, which makes the story look real. In reality you lost money from your own pocket.','Amazon says it will never ask you to pay by gift card, to share a verification code, or to give someone control of your device.'],
 ['An unexpected call about an order you did not place.','You are told not to hang up, or to keep the call secret from your bank.','A request to install a remote tool such as AnyDesk or TeamViewer.','The "refund" arrives, then you are told too much was sent and must be returned.','Payment by gift card, cash or crypto.'],
 [('Hang up.','Do not press any numbers.'),('Check your account yourself.','Open the Amazon app or type amazon.com yourself and look at Your Orders and the message center.'),('Report it.','Amazon has a page to report suspicious messages at amazon.com/reportascam.'),('Tell a family member.','Say what happened. Scammers rely on shame.')],
 ['If you installed remote software, uninstall it, turn off the device and restart. Change passwords from a different device.','Call your bank immediately and say you were a victim of a remote access scam. They can freeze accounts and try to stop transfers.','Report the loss at ReportFraud.ftc.gov or your local equivalent below.','Expect follow-up calls offering to "recover" your money for a fee. That is another scam.'],
 ['A caller told me Amazon charged me $899 and that I must install a program to cancel. Explain what is really going on and give me five steps to stay safe.','Write a script I can read out to hang up politely on a scam caller.'],
 [('Can Amazon really call me?','They may contact you about a real order or account problem, but they will not ask for payment by gift card or for remote access.'),('How did they know I use Amazon?','Almost everybody does. The call is placed to millions of numbers.'),('Can my bank get the money back?','Sometimes, if you tell them quickly. Call right away.')],
 ['tech-support-pop-up-scams','gift-card-and-wire-transfer-scams','what-to-do-if-you-fall-for-a-scam'])

mk('is-a-geek-squad-invoice-email-a-scam','Is a Geek Squad Invoice or Renewal Email a Scam?',
 'An email says your Geek Squad subscription renewed for hundreds of dollars? Learn why it is a scam and what to do.',
 'An unexpected invoice for a Geek Squad, Norton or other tech subscription that tells you to call a number to cancel is a scam.',
 ['The email or PDF looks like a receipt: a large amount, a fake order number and a phone number to call if you did not authorize it. Nothing was charged. The goal is to get you to call.','When you ring, the "agent" says the money was taken from your account and asks you to log in to your bank so they can "reverse" it. They then use remote access or tricks to show a fake refund, and ask you to repay a supposed mistake.','The attachment itself can be harmless on its face, because the danger is the phone number, not a virus. Many of these messages come from real email accounts that have been taken over.'],
 ['A large charge for something you never bought.','A phone number to call, not a link to your own account.','Generic greeting, odd spelling or a mismatch between the sender name and the email address.','Pressure to act within hours.','A request for remote access to your computer.'],
 [('Do not call the number.','Not even to cancel.'),('Check your statement.','Open your own bank or card app. If there is no charge, nothing was taken.'),('Report and delete.','Mark it as phishing in your email app and delete it.'),('Contact the real company.','If you have a genuine subscription, use the phone number on the company website you type yourself.')],
 ['If you called and gave access to your computer, turn it off, call your bank, and ask for an expert to scan it.','If you shared card numbers, ask for a new card.','If you logged in to your bank while someone watched, change your online banking password and review recent transfers.','Report to the FTC or your country agency below.'],
 ['I got an email saying my Geek Squad subscription renewed for $349 and I should call to cancel. Is this likely a scam? What should I look for?','Show me how to check whether a charge is on my bank statement without clicking anything in the email.'],
 [('What if I do have Geek Squad?','Open your account on the official site you type yourself. Genuine renewals appear there.'),('Can opening the email hurt me?','Usually not by itself. The risk is clicking links, opening attachments or calling the number.'),('Why do they use big brands?','Because people recognize them and may really own the service.')],
 ['is-this-email-a-scam-ask-ai','tech-support-pop-up-scams','how-to-spot-an-ai-scam-text'])

mk('is-a-call-about-a-new-medicare-card-a-scam','Is a Call About a New Medicare Card a Scam?',
 'A caller says you must replace your Medicare card or confirm your number? See why it is a scam and how to check your coverage safely.',
 'Calls offering a new or plastic Medicare card, or asking you to confirm your Medicare number, are scams. Medicare cards are free and you do not need to pay to replace one.',
 ['The caller says your card is expiring, that a new plastic card is ready, or that you qualify for a free back brace or genetic test. They ask to confirm your Medicare number, your Social Security number or your bank details so the card can be "sent".','Your Medicare number is used to bill the program. With it, a thief can bill Medicare for services you never received, which can later cause problems with your records.','Medicare does not call to sell you things or ask for your number unless you called first or asked them to call.'],
 ['An unexpected call, text or door visit about your Medicare card.','A promise of free gifts, testing or equipment.','A request for your Medicare number, Social Security number or bank details.','Pressure to act now or lose coverage.','A fee for a replacement card.'],
 [('Hang up.','You owe nothing and are not at risk of losing coverage for a missed call.'),('Call Medicare yourself.','Use 1-800-MEDICARE (1-800-633-4227) or sign in at medicare.gov to check your card and claims.'),('Review statements.','Read your Medicare Summary Notice for services you did not receive.'),('Report it.','Call 1-800-MEDICARE or report at ReportFraud.ftc.gov.')],
 ['If you gave your Medicare number, call 1-800-MEDICARE to report it and ask about replacing your number if you are at risk.','If you gave bank details, tell your bank immediately.','Keep a log of dates and callers.','If you gave your Social Security number, consider a credit freeze.'],
 ['Explain in plain words what a Medicare Summary Notice is and how to check it for charges I did not make.','A caller asked me to confirm my Medicare number for a new card. Write a short note I can keep by the phone explaining why I should hang up.'],
 [('Are there new Medicare cards?','Medicare mailed new cards without Social Security numbers a few years ago, free of charge. You do not need to do anything to get one.'),('Can they cancel my coverage if I do not answer?','No. Coverage does not depend on a phone call.'),('Who can help me check?','Your State Health Insurance Assistance Program offers free counselling on Medicare. Search for SHIP in your state.')],
 ['medicare-scams-and-fraud','social-security-scam-calls','set-up-scam-protection-for-an-aging-parent'])

mk('is-a-crypto-atm-payment-request-a-scam','Is a Request to Pay at a Bitcoin or Crypto ATM a Scam?',
 'Anyone telling you to deposit cash into a Bitcoin ATM is a scammer. Learn why, how it works and what to do if you did it.',
 'Yes. No real business, government agency or bank will ever tell you to deposit cash into a Bitcoin or crypto ATM. Anyone who does is a scammer.',
 ['A caller or message says your account is hacked, you owe taxes, a loved one is in trouble or an investment needs a deposit. They tell you to withdraw cash and feed it into a crypto ATM at a gas station or shop, then scan a QR code or type a long address they give you.','The coins go straight to the scammer\'s wallet. Unlike a card payment, crypto transfers are practically impossible to reverse. Scammers often stay on the phone with you, coaching every step and telling you what to say if a clerk asks questions.','The ATM may look like a trustworthy machine but it is only a way to send money. Some operators have limits and warning screens, but the pressure on the phone can make people click past them.'],
 ['Instructions to take cash out of the bank and deposit it elsewhere.','A request to keep the transaction secret or to lie to bank staff.','A QR code or wallet address supplied by the caller.','Impersonation of police, the IRS, a bank, a utility or a relative.','Urgency and fear.'],
 [('Stop.','Do not withdraw cash. Hang up.'),('Talk to someone you trust.','A short call with a family member or friend breaks the spell.'),('Call your bank.','Tell them someone is pressuring you to move money. They hear this every day.'),('Report it.','Report to the FTC and the ATM operator listed on the machine.')],
 ['If you already deposited, call the ATM operator immediately using the number on the machine and ask for a freeze. It sometimes works within minutes.','Report to the police, your local fraud agency and ic3.gov. Keep the receipt.','Do not pay anyone who offers to "recover" the crypto for a fee.','Be gentle with yourself. These scammers are professionals.'],
 ['A stranger told me to deposit cash at a Bitcoin ATM to fix a problem with my bank account. Explain why this cannot be real and what I should do.','Give me five phrases I can say to end a scam call quickly.'],
 [('Are crypto ATMs legal?','In many places yes, but they are heavily used in scams. Some places limit or ban them.'),('Why would a scammer want crypto?','It is fast and hard to trace or reverse.'),('Can I get it back?','Rarely, but report quickly. Speed gives the best chance.')],
 ['crypto-and-investment-scams','gift-card-and-wire-transfer-scams','what-to-do-if-you-fall-for-a-scam'])

mk('is-a-wrong-number-text-a-scam','Is a "Wrong Number" Text a Scam? What to Do When a Stranger Says Hi',
 'A friendly stranger texts the wrong number and keeps chatting? Learn how the wrong-number text scam leads to romance and crypto fraud.',
 'A text from an unknown person saying "Hi, is this Linda?" is often the first step of a long scam. Do not reply. Block and delete.',
 ['It begins with something small: an apology, a lunch invite, a photo. If you answer kindly, the sender is friendly and wants to keep talking. Weeks later they mention a profitable investment, usually in crypto, and offer to show you how.','These slow-burn scams are sometimes called pig butchering. The relationship is the bait. A fake app shows your "profits" rising, you add more, and then you cannot withdraw.','Many people running the scheme are themselves victims of trafficking who are forced to work in scam compounds, which is part of why it is run at industrial scale.'],
 ['An unknown number sends a message meant for someone else.','The person is unusually warm and sends attractive photos.','They shift to WhatsApp, Telegram or another app.','They mention their wealth or an investment tip.','They never agree to a video call.'],
 [('Do not reply.','Even "wrong number" confirms your number works.'),('Block and report as junk.','Use your messaging app to report the number.'),('Stay calm if someone seems nice.','Friendly strangers can be real, but money requests from someone you have not met are not.'),('Talk to a friend.','A second view helps.')],
 ['If you sent money, stop immediately and do not send more to "unlock" it.','Take screenshots of the chat and the app, and gather transaction receipts.','Report to the FTC, IC3 or your local agency below, and to your bank.','Beware of recovery scammers who contact you afterwards.'],
 ['A stranger texted me by mistake and wants to keep chatting. List the warning signs of a wrong-number scam and how to respond.','Explain what an investment scam app looks like and how to check whether a trading platform is real.'],
 [('Could it truly be a wrong number?','Yes. If so, you can ignore it. A real person will not mind.'),('What if I already chatted for weeks?','Stop sending money and report it. It is not your fault.'),('Is it safe to video call them?','A video call is a good test, but scammers can use fakes. Never send money regardless.')],
 ['romance-and-friendship-scams-online','crypto-and-investment-scams','how-to-spot-an-ai-scam-text'])

mk('is-a-jury-duty-phone-call-a-scam','Is a Jury Duty or Missed Court Call a Scam?',
 'A caller says you missed jury duty and face arrest unless you pay? Learn why that is a scam and how to verify with the court.',
 'Real courts do not phone you to demand money. A call saying you missed jury duty and must pay a fine by gift card, wire or app is a scam.',
 ['A caller claims to be a court officer, deputy or marshal. They say you skipped jury duty and a warrant is out for you. To avoid arrest you must pay a fine right now, or give personal details to "verify" your case. They may even know your name and the name of a real local court.','Courts handle jury summons and missed-service issues by mail. If you truly missed a date, the court will normally send written notice and a chance to explain, and no real court takes payment over the phone by gift card or crypto.','Scammers use fear and the shame of being "in trouble" to rush you.'],
 ['A threat of arrest.','Payment by gift card, cash app, wire or crypto.','Instruction not to tell anyone.','A call-back number that is not on the court\'s own website.','Caller ID that looks like a real court. It can be faked.'],
 [('Hang up.','Do not argue.'),('Check with the court.','Look up your county court\'s official website yourself and use the number listed there to ask about any jury notices.'),('Do not pay.','Not a penny.'),('Report it.','Tell the court and the FTC.')],
 ['If you paid by gift card, call the issuer immediately and report.','If you paid by bank transfer or app, call your bank at once.','If you shared your Social Security number, consider a credit freeze.','Tell a family member so they can watch for follow-up calls.'],
 ['Explain how a real jury summons works in my area and how I can verify one without calling a number from a call.','A caller said I missed jury duty and need to pay $500 now. Write me a short script to end the call.'],
 [('What if I really got a summons?','It will arrive by mail with a way to respond on the court website. Use the website you look up yourself.'),('Can a court arrest me for missing jury duty?','Courts can follow up on missed service, but through formal written steps, never by phone demands for money.'),('Is the same scam used in other countries?','Yes, in forms such as fake police or tax office calls. The pattern is always threat, urgency and unusual payment.')],
 ['irs-and-tax-scam-calls','gift-card-and-wire-transfer-scams','what-to-do-if-you-fall-for-a-scam'])

mk('is-a-paypal-or-venmo-overpayment-request-a-scam','Is an "I Sent You Too Much Money" Request on PayPal, Venmo or Zelle a Scam?',
 'A buyer overpaid and asks you to send the difference back? Learn the overpayment scam, why it costs you money and what to do.',
 'Yes, in most cases. If a stranger "accidentally" pays you too much and asks for money back, the original payment is usually fake, stolen or reversible.',
 ['A buyer pays more than your asking price for an item, or someone sends you money "by mistake" and asks you to return it. You see a payment notice and feel safe sending some back. Days later the first payment is cancelled because it came from a stolen card or hacked account, or the notice itself was fake.','You have now sent real money out and lost the money you thought you received. If you also shipped goods, you lose those too.','Instant payment apps make this worse because sending is quick and often hard to reverse.'],
 ['A buyer pays above the asking price and asks for a refund of the difference.','A payment notice by email or text that was not shown in the app.','Urgency, such as needing the item or refund today.','A buyer who wants you to use a different payment method or to ship to a third party.','A "mistaken" payment from a stranger.'],
 [('Check the app, not the email.','Open the payment app yourself and look for money that has actually cleared.'),('Do not send money back.','Ask the payer to use the app\'s own cancel or return feature.'),('Wait.','Hold the goods until funds are fully available in your bank.'),('Report suspicious accounts.','Use the app\'s report tool.')],
 ['If you sent money, contact the app and your bank at once and ask to dispute or recall it.','Do not ship goods until payment is final.','Change your password if you clicked a link.','Report it to the platform where you listed the item and to your fraud agency below.'],
 ['Someone says they sent me too much money for an item I am selling. Explain how to confirm the payment is real and how to respond safely.','Write a polite message telling a buyer I only accept payment through the app and will not send refunds outside it.'],
 [('Is every accidental payment a scam?','No, real mistakes happen. If a stranger sent money by error, ask them to cancel it in the app, or contact the payment company rather than sending it yourself.'),('How do I accept payments safely?','Use cash in person, or confirm funds are cleared in your account before handing over goods.'),('Are Zelle payments reversible?','Usually not. Treat them like cash and only pay people you know.')],
 ['online-shopping-scams','gift-card-and-wire-transfer-scams','what-to-do-if-you-fall-for-a-scam'])

mk('is-a-utility-shutoff-call-a-scam','Is a Call Saying Your Power Will Be Shut Off a Scam?',
 'A caller says your electric or gas will be cut off in an hour unless you pay now? Learn the utility shutoff scam and how to check your account.',
 'A call that threatens to cut your power within hours unless you pay by gift card, prepaid card, crypto or a payment app is a scam.',
 ['The caller says they are from your electric, gas or water company, that your payment is overdue, and that service will be cut in 30 minutes. They offer a single way to pay: a prepaid card, a gift card or a cash app. Some even spoof the real company\'s phone number.','Real utilities send notices in writing, give you days or weeks, and offer payment plans. They do not accept payment by gift card, and they do not send a technician to demand cash.','The scam hits small businesses hard too, such as restaurants and shops that cannot afford downtime.'],
 ['A threat of immediate shut-off.','An odd payment method.','A caller who will not let you hang up and call back.','A caller ID that matches the utility. It can be faked.','No account details beyond your name and address.'],
 [('Hang up.','Do not follow instructions.'),('Call the utility yourself.','Use the number on your bill or the company website you type yourself.'),('Check your account.','See whether you owe anything.'),('Report it.','Tell your utility and your fraud agency below.')],
 ['If you paid by gift card or prepaid card, call the issuer at once.','If you paid by bank transfer or app, call your bank immediately.','Tell your utility so it can warn other customers.','Keep the number and time of the call.'],
 ['A caller said my electric company will cut my power in an hour unless I pay with a gift card. Explain why this is a scam and how to check my account.','Write a checklist for what a real utility will and will not do when a bill is overdue.'],
 [('Can they really shut off power quickly?','Not without written notice and time to pay in most places. Rules vary, so check your bill and local regulator.'),('What if I am behind on my bill?','Call the utility yourself. Many offer payment plans or assistance programs.'),('Will it happen again?','Possibly. Add your utility\'s real number to your contacts so you can recognize it.')],
 ['gift-card-and-wire-transfer-scams','protect-your-business-from-ai-scams','how-to-spot-an-ai-scam-text'])

mk('is-a-qr-code-on-a-parking-meter-a-scam','Is a QR Code Sticker on a Parking Meter or Sign a Scam?',
 'A QR code on a parking meter asks you to pay? Learn how fake QR sticker scams work and how to pay for parking safely.',
 'It can be. Scammers stick fake QR codes over real ones on parking meters, signs and menus so that you land on a payment page they control.',
 ['You park, see a sticker with a QR code, scan it and arrive at a page that looks like the parking payment site. You enter your card details and a plate number. The scammer has your card and you may still get a parking ticket for non-payment.','The trick is called quishing, short for QR phishing. It also appears on restaurant tables, electric vehicle chargers, posters and unexpected letters.','A QR code is only a link you cannot read. Treat it like a link in a text message.'],
 ['A sticker that sits on top of the printed sign, or looks loose.','A web address that does not match the city or parking company.','A page asking for more details than normal.','A request to download an unknown app.','A QR code in an unexpected letter or text.'],
 [('Look at the meter.','Check whether the sticker covers another code.'),('Use the official app.','Download the parking app your city recommends from the official app store, or pay at the meter with coins or card.'),('Read the address.','After scanning, check the web address before entering anything.'),('Report it.','Tell the city parking office or the company on the sign.')],
 ['If you entered card details, call your card issuer and request a new card.','Dispute any charge you do not recognize.','Contact the parking authority so your ticket can be sorted out.','Remove the sticker if you can do so safely and report it.'],
 ['I scanned a QR code on a parking meter and now I am worried. Explain what could have happened and what steps to take.','Explain how to check where a QR code leads before I open it on my phone.'],
 [('Are all QR codes dangerous?','No. Most are fine, but check the destination before entering payment details.'),('Can my phone camera show the address?','Yes. Many phones show the web address before you open it. Read it carefully.'),('What is the safest way to pay for parking?','The official app you installed yourself, or the meter itself.')],
 ['how-to-spot-an-ai-scam-text','online-shopping-scams','what-to-do-if-you-fall-for-a-scam'])

mk('is-a-lottery-or-sweepstakes-win-letter-a-scam','Is a Lottery or Sweepstakes Win Letter, Call or Email a Scam?',
 'Told you won a lottery you never entered? Learn why requests for fees or personal details mean it is a scam, and how to check.',
 'If you are told you won a prize in a lottery or sweepstakes you never entered, and you must pay a fee or give bank details to collect, it is a scam.',
 ['A letter, email, call or social media message says you have won a large sum, a car or a holiday. To claim it you must pay taxes, handling fees or "insurance", often by gift card or wire transfer. Sometimes a cheque arrives first for you to deposit and send back a portion.','The cheque later bounces, and you are responsible to your bank for the money you sent. Some messages come from a friend\'s hacked social media account, which makes them seem real.','Legitimate sweepstakes never require you to pay to win. Lotteries do not notify winners of games they did not play.'],
 ['You never bought a ticket or entered.','You must pay a fee first.','A cheque arrives and you are asked to send money back.','You are told to keep it secret.','The message comes from a free email address or an overseas number.'],
 [('Stop responding.','Do not call back or reply.'),('Do not deposit or send anything.','A cheque that "clears" can still bounce days later.'),('Search the name.','Look up the lottery or company on an official site you type yourself.'),('Report it.','Tell your fraud agency below.')],
 ['If you sent money, contact your bank or card issuer at once.','If you deposited a cheque, tell your bank.','If you gave identity details, consider a credit freeze.','Expect more scam attempts and ignore them.'],
 ['I got a message saying I won $250,000 in a lottery I never entered. Explain why it is almost certainly a scam and give me steps to check.','Give me a checklist of how real prize draws work compared with fake ones.'],
 [('What if the message came from a friend?','Their account may have been hacked. Call or text them on a number you already have.'),('Can taxes be paid by the winner up front?','Real prizes may carry taxes, but they are never collected by gift card or to a stranger.'),('Is it ever real?','Prize draws you entered can be real. Check the organiser independently.')],
 ['gift-card-and-wire-transfer-scams','how-to-spot-an-ai-scam-text','what-to-do-if-you-fall-for-a-scam'])

mk('is-an-email-from-my-boss-asking-for-gift-cards-a-scam','Is an Email From Your Boss Asking You to Buy Gift Cards a Scam?',
 'A message from your boss, pastor or club leader asks you to buy gift cards quietly? Learn how the gift card impersonation scam works.',
 'Yes. A message from "your boss" asking you to buy gift cards and send the numbers is a well-known scam, even if the name is real.',
 ['The email or text appears to come from your manager, a church leader, a club president or a professor. It says they are in a meeting or unable to talk and need a favour: buy gift cards for a client, then scratch and send the codes. They promise to reimburse you.','The sender uses a free email address with the real person\'s name, or a lookalike address. The name is easy to find on a company or club website.','Once you share the codes, the money is spent within minutes.'],
 ['A request to buy gift cards quietly.','The sender says they cannot talk by phone.','A free email address or a number you do not know.','A tight deadline.','A promise of reimbursement later.'],
 [('Do not reply.','Replying invites more pressure.'),('Check separately.','Phone or message your boss using a number you already have.'),('Look at the address.','Hover over or tap the sender name to see the real address.'),('Report it.','Tell your IT team or club officers so others are warned.')],
 ['If you bought cards, call the gift card company right away with the card numbers and receipt and ask to freeze them.','Report the loss to the store where you bought them.','Report it to your fraud agency below.','If you used a work card, tell your employer.'],
 ['Here is an email that appears to be from my boss asking for gift cards: [paste]. Tell me the red flags and how to confirm it safely.','Write a short note I can send to my team warning them about this scam.'],
 [('Why gift cards?','They are fast, hard to trace and cannot be reversed easily.'),('Does it happen at schools and churches?','Yes. Anyone with a public directory can be copied.'),('Should I tell my boss?','Yes. They may need to warn others and secure their account.')],
 ['gift-card-and-wire-transfer-scams','protect-your-business-from-ai-scams','how-to-spot-an-ai-scam-text'])

if __name__=='__main__':
    urls=[]
    for g in G:
        url='https://riside.com/guides/%s/'%g['slug']
        if os.path.exists('guides/%s/index.html'%g['slug']): print('skip',g['slug']); continue
        urls.append((g,url))
        h=head
        h=re.sub(r'<title>.*?</title>','<title>%s | Riside Learning</title>'%e(g['title']),h)
        for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*']:
            h=re.sub(pat,'\\g<1>'+e(g['desc']),h)
        h=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+e(g['title'])+' | Riside Learning',h)
        h=re.sub(r'(rel="canonical" href=")[^"]*','\\g<1>'+url,h)
        h=re.sub(r'(<meta property="og:url" content=")[^"]*','\\g<1>'+url,h)
        ld=[{"@context":"https://schema.org","@type":"Article","headline":g['title'],"description":g['desc'],"mainEntityOfPage":url,"inLanguage":"en","datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":"Riside Learning"},"publisher":{"@id":"https://riside.com/#org"},"image":"https://riside.com/images/og-image.jpg?v=2"},
            {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g['faq']]},
            {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://riside.com/"},{"@type":"ListItem","position":2,"name":"Guides","item":"https://riside.com/guides/"},{"@type":"ListItem","position":3,"name":g['title'],"item":url}]}]
        rl=list(g['related'])+[x['slug'] for x in G if x['slug']!=g['slug'] and x['slug'] not in g['related']][:3]
        rel=''
        for r in rl:
            p='guides/%s/index.html'%r
            t=re.search(r'<h1>(.*?)</h1>',open(p).read()).group(1) if os.path.exists(p) else next(x['title'] for x in G if x['slug']==r)
            rel+='<li><a href="/guides/%s/">%s</a></li>'%(r,t)
        page=(h+'<script type="application/ld+json">'+json.dumps(ld)+'</script>\n'+style+body_open+
         '<p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a> / %s</p>\n<article><h1>%s</h1><p class="lede">%s</p>'%(e(g['title']),e(g['title']),e(g['lede']))+
         g['body']+'<h2>More guides</h2><ul class="related">%s<li><a href="/ai-classes/">Live AI classes by city</a></li></ul></article>'%rel+foot)
        os.makedirs('guides/'+g['slug'],exist_ok=True)
        open('guides/%s/index.html'%g['slug'],'w').write(page)
    gi=open('guides/index.html').read()
    add=''.join('<li><a href="/guides/%s/">%s<span>%s</span></a></li>'%(g['slug'],e(g['title']),e(g['desc'])) for g,_ in urls if '/guides/%s/'%g['slug'] not in gi)
    if add:
        gi=gi.replace('<h2>Scam safety</h2><ul class="grid">','<h2>Scam safety</h2><ul class="grid">'+add,1); open('guides/index.html','w').write(gi)
    sm=open('sitemap.xml').read()
    for g,u in urls:
        if u not in sm:
            sm=sm.replace('</urlset>','  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>'%(u,TODAY))
    open('sitemap.xml','w').write(sm)
    print('done',len(urls))
