import re,os
links={
'is-a-buyer-sending-me-a-check-for-more-than-the-price-a-scam':['safe-online-marketplaces-buying-and-selling','is-a-paypal-or-venmo-overpayment-request-a-scam','write-a-marketplace-listing-for-things-you-are-selling-with-ai'],
'is-a-call-offering-a-free-medical-alert-or-back-brace-a-scam':['medicare-scams-and-fraud','is-a-call-about-a-new-medicare-card-a-scam'],
'is-a-call-about-lowering-my-credit-card-interest-rate-a-scam':['how-to-block-spam-calls-and-texts','how-to-use-ai-to-negotiate-a-bill'],
'is-a-message-saying-i-won-a-government-grant-a-scam':['gift-card-and-wire-transfer-scams','fake-charity-and-donation-scams'],
'is-a-hotel-or-booking-confirmation-email-a-scam':['travel-scams-to-avoid','plan-a-trip-itinerary-with-ai'],
'is-a-docusign-or-e-signature-email-a-scam':['phishing-emails-how-to-spot','is-this-email-a-scam-ask-ai'],
'write-to-your-childs-school-about-a-concern-with-ai':['write-parent-emails-with-ai','help-with-a-hard-conversation-using-ai'],
'plan-a-funeral-order-of-service-with-ai':['funeral-planning-checklist-with-ai','how-to-use-ai-to-write-a-eulogy-or-toast','ai-for-funeral-directors-and-celebrants'],
'apply-to-college-as-an-adult-with-ai-help':['change-careers-in-midlife-with-ai-help','learn-something-new-with-ai'],
'sell-a-car-privately-with-ai-help':['buy-a-car-with-confidence','write-a-marketplace-listing-for-things-you-are-selling-with-ai'],
'complain-about-a-care-home-or-home-care-service-with-ai':['choose-an-assisted-living-community-with-ai','choose-a-home-care-agency-with-ai','support-for-family-caregivers'],
'start-a-podcast-or-video-channel-after-retirement-with-ai':['start-a-hobby-blog-or-newsletter-with-ai','use-ai-to-plan-your-retirement-days'],
'plan-a-kitchen-or-bathroom-remodel-budget-with-ai':['vet-a-contractor-before-you-hire','compare-solar-panel-quotes-with-ai'],
'what-is-smishing-and-vishing-in-plain-english':['phishing-emails-how-to-spot','is-a-wrong-number-text-a-scam','how-to-spot-an-ai-scam-text'],
'what-is-ransomware-in-plain-english':['back-up-your-photos-and-files','keep-your-phone-and-computer-updated-safely'],
'what-are-browser-cookies-in-plain-english':['ai-and-your-privacy-what-companies-collect','use-public-wifi-safely'],
'what-is-a-neural-network-in-plain-english':['what-is-machine-learning-in-plain-english','what-is-a-large-language-model-in-plain-english','what-is-training-data-in-plain-english'],
'ai-for-private-tutors':['ai-for-retired-teachers-and-tutors','ai-vs-human-tutor'],
'ai-for-dental-and-medical-office-front-desk-staff':['ai-for-physical-therapy-and-small-clinic-office-staff','ai-for-veterinary-clinic-reception-and-office-staff'],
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
