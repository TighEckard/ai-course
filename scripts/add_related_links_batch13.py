import re
links={
'is-a-text-that-appears-to-come-from-my-own-number-a-scam':['how-to-block-spam-calls-and-texts','how-to-spot-an-ai-scam-text'],
'is-a-qr-code-on-a-parking-meter-or-sign-a-scam':['travel-scams-to-avoid','phishing-emails-how-to-spot'],
'is-a-charity-call-after-a-disaster-a-scam':['what-to-do-if-you-fall-for-a-scam','protect-your-business-from-ai-scams'],
'is-a-call-saying-my-power-will-be-cut-off-a-scam':['use-ai-to-lower-your-monthly-bills','tech-support-pop-up-scams'],
'is-a-subscription-renewal-invoice-email-a-scam':['phishing-emails-how-to-spot','use-ai-to-lower-your-monthly-bills'],
'is-a-puppy-or-pet-for-sale-online-a-scam':['romance-and-friendship-scams-online','is-a-too-cheap-apartment-rental-listing-a-scam'],
'ai-for-dog-walkers-and-pet-sitters':['ai-for-small-business-getting-started','ai-for-trades-and-home-service-businesses'],
'ai-for-bookkeepers-and-small-accountants':['ai-for-insurance-agents-and-brokers','organize-receipts-and-records-for-tax-time'],
'ai-for-florists-and-garden-centers':['ai-for-etsy-sellers-and-craft-makers','garden-planning-with-ai'],
'ai-for-tutors-and-music-teachers':['ai-for-musicians-and-music-teachers','ai-for-retired-teachers-and-tutors'],
'ai-for-farmers-market-and-food-truck-vendors':['ai-for-restaurants-cafes-and-food-businesses','make-a-simple-business-plan-with-ai'],
'build-a-post-holiday-budget-reset-with-ai':['use-ai-to-lower-your-monthly-bills','use-ai-to-set-new-year-goals-that-you-will-keep'],
'plan-a-winter-staycation-with-ai':['plan-a-trip-itinerary-with-ai','organize-your-day-with-ai'],
'write-thank-you-notes-after-the-holidays-with-ai':['write-a-thank-you-note-with-ai','write-a-holiday-letter-with-ai'],
'return-or-exchange-a-gift-with-ai-help':['write-a-complaint-letter-with-ai','warranty-and-refund-letters-with-ai'],
'check-your-credit-report-for-mistakes-with-ai':['recover-from-identity-theft-checklist','keep-private-information-safe-using-ai'],
'prepare-for-a-winter-storm-or-power-cut-with-ai':['winterize-your-home-checklist','winter-driving-and-emergency-car-kit-checklist-with-ai'],
'cancel-unused-subscriptions-with-ai-help':['use-ai-to-lower-your-monthly-bills','is-a-subscription-renewal-invoice-email-a-scam'],
'start-seeds-indoors-with-ai-help':['garden-planning-with-ai','plan-a-garden-or-yard-project-with-ai'],
'learn-a-language-with-ai-in-15-minutes-a-day':['learn-something-new-with-ai','use-ai-to-set-new-year-goals-that-you-will-keep'],
'update-your-resume-for-the-new-year-with-ai':['write-a-cover-letter-with-ai','prepare-for-a-job-interview-with-ai'],
'track-a-new-fitness-habit-with-ai':['plan-gentle-exercise-and-walking-routines-with-ai','start-a-walking-group-with-ai-help'],
'sort-and-name-your-holiday-photos-with-ai-help':['back-up-your-photos-and-files','scrapbook-captions-with-ai'],
'write-a-complaint-about-a-late-or-damaged-delivery-with-ai':['write-a-complaint-letter-with-ai','ai-polite-complaint-letter'],
'what-is-a-qr-code-in-plain-english':['what-is-a-web-browser-in-plain-english','phishing-emails-how-to-spot'],
'what-is-wi-fi-versus-mobile-data-in-plain-english':['what-is-a-vpn-in-plain-english','what-is-a-web-browser-in-plain-english'],
'what-is-a-hashtag-in-plain-english':['facebook-privacy-settings-for-beginners','what-is-a-screenshot-in-plain-english'],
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
