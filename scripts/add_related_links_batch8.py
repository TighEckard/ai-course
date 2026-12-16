import re,os
links={
'is-a-friend-asking-for-a-verification-code-by-text-a-scam':['what-is-two-factor-authentication','how-to-use-a-password-manager'],
'is-an-email-saying-i-was-recorded-and-demanding-bitcoin-a-scam':['phishing-emails-how-to-spot','how-to-use-a-password-manager','is-this-email-a-scam-ask-ai'],
'is-a-text-offering-pay-for-liking-videos-or-online-tasks-a-scam':['fake-job-offer-scams','crypto-and-investment-scams','job-search-after-50-with-ai'],
'is-a-stranger-teaching-me-to-trade-crypto-a-scam':['crypto-and-investment-scams','romance-scams-red-flags'],
'is-an-inheritance-or-unclaimed-money-email-a-scam':['phishing-emails-how-to-spot','what-to-do-if-you-fall-for-a-scam'],
'is-a-solar-panel-or-home-improvement-cold-call-a-scam':['vet-a-contractor-before-you-hire','use-ai-to-lower-your-monthly-bills'],
'is-a-concert-or-event-ticket-resale-listing-a-scam':['safe-online-marketplaces-buying-and-selling','online-shopping-scams'],
'is-a-prize-or-free-gift-survey-popup-a-scam':['tech-support-pop-up-scams','how-to-block-spam-calls-and-texts'],
'prepare-an-advance-directive-conversation-with-ai':['power-of-attorney-basics','wills-and-trusts-explained-with-ai','long-term-care-planning-questions'],
'compare-health-insurance-plans-during-open-enrollment-with-ai':['use-ai-to-prepare-for-medicare-open-enrollment','explain-an-insurance-letter-or-medical-bill'],
'negotiate-your-rent-with-ai':['write-a-letter-to-your-landlord-or-hoa-with-ai','read-a-contract-or-lease-with-ai'],
'write-a-fundraiser-page-with-ai':['fake-charity-and-donation-scams','find-volunteer-opportunities-with-ai'],
'compare-solar-panel-quotes-with-ai':['use-ai-to-lower-your-monthly-bills','vet-a-contractor-before-you-hire'],
'plan-a-solo-trip-with-ai':['plan-a-trip-itinerary-with-ai','travel-scams-to-avoid','use-ai-to-plan-a-budget-trip'],
'prepare-for-a-meeting-with-a-tax-preparer-with-ai':['organize-receipts-and-records-for-tax-time','understand-1099-and-w2-forms'],
'choose-a-home-care-agency-with-ai':['support-for-family-caregivers','set-up-scam-protection-for-an-aging-parent'],
'what-is-a-vpn-in-plain-english':['use-public-wifi-safely','ai-and-your-privacy-what-companies-collect'],
'what-is-the-cloud-in-plain-english':['back-up-your-photos-and-files','how-to-use-a-password-manager'],
'what-is-a-passkey-in-plain-english':['what-is-two-factor-authentication','online-banking-safety-for-beginners'],
'what-is-artificial-intelligence-in-plain-english':['what-is-generative-ai','what-is-a-chatbot-in-plain-english','is-ai-safe-to-use'],
'ai-for-veterinary-clinic-reception-and-office-staff':['use-ai-for-pet-care-questions','ai-for-pet-groomers-and-dog-walkers'],
'ai-for-community-theatre-and-choir-volunteers':['ai-for-non-profit-and-church-volunteers','how-to-use-ai-to-plan-a-community-event','write-a-press-release-for-your-local-paper'],
}
n=0
for new,olds in links.items():
    t=re.search(r'<h1>(.*?)</h1>',open('guides/%s/index.html'%new).read()).group(1)
    li='<li><a href="/guides/%s/">%s</a></li>'%(new,t)
    for o in olds:
        p='guides/%s/index.html'%o
        s=open(p).read()
        if '/guides/%s/"'%new in s: continue
        k='<h2>More guides</h2><ul class="related">'
        if k in s: s=s.replace(k,k+li,1); open(p,'w').write(s); n+=1
        else: print('nokey',o)
print(n)
