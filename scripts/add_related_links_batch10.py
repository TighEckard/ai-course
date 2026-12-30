import re
links={
'is-a-timeshare-exit-or-resale-offer-a-scam':['gift-card-and-wire-transfer-scams','is-a-lottery-or-sweepstakes-win-letter-a-scam'],
'is-a-free-trial-offer-that-asks-for-my-card-a-scam':['cancel-a-membership-or-subscription-with-ai','find-and-cancel-forgotten-subscriptions'],
'plan-a-move-to-a-new-home-with-ai':['vet-a-contractor-before-you-hire','write-a-letter-to-your-landlord-or-hoa-with-ai'],
'respond-to-a-rent-increase-notice-with-ai':['write-a-letter-to-your-landlord-or-hoa-with-ai','ai-for-property-managers-and-landlords-with-tenants'],
'replace-a-lost-passport-or-birth-certificate-with-ai-help':['recover-from-identity-theft-checklist','back-up-your-photos-and-files'],
'plan-pet-vet-costs-and-pet-insurance-with-ai':['use-ai-for-pet-care-questions','ai-for-pet-groomers-and-dog-walkers'],
'what-is-bluetooth-in-plain-english':['smart-home-basics-for-beginners','what-is-a-vpn-in-plain-english'],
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
