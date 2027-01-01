import re
links={
'is-a-facebook-message-from-a-friend-asking-for-money-a-scam':['romance-and-friendship-scams-online','facebook-privacy-settings-for-beginners','grandparent-and-family-emergency-scams'],
'is-a-message-saying-my-page-will-be-disabled-for-copyright-a-scam':['protect-your-business-from-ai-scams','phishing-emails-how-to-spot'],
'is-a-customer-service-number-from-a-search-result-a-scam':['tech-support-pop-up-scams','what-to-do-if-you-fall-for-a-scam'],
'is-a-host-asking-me-to-pay-outside-airbnb-or-booking-a-scam':['travel-scams-to-avoid','is-a-hotel-or-booking-confirmation-email-a-scam'],
'is-a-job-that-asks-me-to-receive-and-reship-packages-a-scam':['fake-job-offer-scams','job-search-after-50-with-ai'],
'is-an-offer-to-recover-my-lost-money-a-scam':['what-to-do-if-you-fall-for-a-scam','crypto-and-investment-scams'],
'is-a-call-offering-student-loan-forgiveness-a-scam':['is-a-loan-offer-that-asks-for-a-fee-first-a-scam','use-ai-to-lower-your-monthly-bills'],
'ai-for-travel-agents-and-tour-guides':['plan-a-trip-itinerary-with-ai','ai-for-bed-and-breakfast-and-vacation-rentals'],
'ai-for-massage-therapists-and-chiropractors':['ai-for-fitness-trainers-and-yoga-teachers','ai-for-salons-barbers-and-spas'],
'ai-for-mortgage-brokers-and-loan-officers':['ai-for-insurance-agents-and-brokers','ai-for-real-estate-agents'],
'ai-for-paralegals-and-legal-assistants':['how-to-use-ai-to-understand-a-legal-letter','ai-for-hr-and-office-managers'],
'ai-for-grant-writers-and-nonprofit-fundraisers':['ai-for-non-profit-and-church-volunteers','write-a-fundraiser-page-with-ai'],
'ai-for-moving-companies-and-movers':['plan-a-move-to-a-new-home-with-ai','ai-for-trades-and-home-service-businesses'],
'ai-for-antique-dealers-and-auctioneers':['plan-an-estate-sale-or-downsizing-sale','ai-for-etsy-sellers-and-craft-makers'],
'use-ai-to-set-new-year-goals-that-you-will-keep':['keep-a-gratitude-or-daily-journal-with-ai','organize-your-day-with-ai'],
'gather-your-tax-documents-with-ai-help':['understand-1099-and-w2-forms','organize-receipts-and-records-for-tax-time'],
'declutter-your-home-room-by-room-with-ai':['use-ai-to-organize-your-home-or-garage','sort-heirlooms-and-family-belongings'],
'winter-driving-and-emergency-car-kit-checklist-with-ai':['winterize-your-home-checklist','car-maintenance-questions-with-ai'],
'build-a-morning-routine-with-ai':['organize-your-day-with-ai','how-to-use-ai-reminders-daily-routine'],
'learn-to-draw-or-paint-with-ai-help':['learn-something-new-with-ai','learn-guitar-or-piano-with-ai-help'],
'prepare-questions-for-your-pharmacist-with-ai':['make-a-medication-list-with-ai','medication-reminders-and-organizing-pills'],
'host-a-dinner-party-with-ai-help':['weekly-meal-plan-with-ai','use-ai-to-plan-meals-around-dietary-needs'],
'prepare-for-jury-duty-with-ai':['is-a-jury-duty-phone-call-a-scam','prepare-for-small-claims-court'],
'set-and-track-a-yearly-reading-challenge-with-ai':['book-club-questions-with-ai','borrow-ebooks-and-audiobooks-from-your-library'],
'start-a-walking-group-with-ai-help':['plan-gentle-exercise-and-walking-routines-with-ai','how-to-use-ai-to-plan-a-community-event'],
'clean-up-your-email-inbox-with-ai-help':['create-an-email-signature-and-filters-with-ai','phishing-emails-how-to-spot'],
'what-is-a-web-browser-in-plain-english':['what-are-browser-cookies-in-plain-english','what-is-the-cloud-in-plain-english'],
'what-is-a-pdf-in-plain-english':['summarize-a-long-document-with-ai','back-up-your-photos-and-files'],
'what-is-a-screenshot-in-plain-english':['ask-ai-about-a-photo','use-ai-to-explain-error-messages'],
'what-is-a-download-in-plain-english':['keep-your-phone-and-computer-updated-safely','what-is-ransomware-in-plain-english'],
}
n=0
for new,olds in links.items():
    t=re.search(r'<h1>(.*?)</h1>',open('guides/%s/index.html'%new).read()).group(1)
    li='<li><a href="/guides/%s/">%s</a></li>'%(new,t)
    for o in olds:
        p='guides/%s/index.html'%o; s=open(p).read()
        if '/guides/%s/"'%new in s: continue
        k='<h2>More guides</h2><ul class="related">'
        if k in s: open(p,'w').write(s.replace(k,k+li,1)); n+=1
        else: print('nokey',o)
print(n)
