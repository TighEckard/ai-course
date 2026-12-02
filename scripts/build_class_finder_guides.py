#!/usr/bin/env python3
"""Writes class-finder / segment guides to /guides/<slug>/index.html. Idempotent. Reuses the pillar template."""
import re, json, os, html
e=lambda x:html.escape(x,quote=True)
tpl=open('guides/how-to-write-a-good-prompt/index.html').read()
head=tpl[:tpl.index('<script type="application/ld+json">')]
style=re.search(r'<style>.*?</style></head>',tpl,re.S).group(0)
body_open=tpl[tpl.index('<body>'):tpl.index('<main>')+6]
foot=tpl[tpl.index('</main>'):]
TODAY='2026-12-02'
def cta(slug,h='Try a live class with a real teacher',p='Your first class is free. Small groups of 12 or fewer on Zoom, no experience needed.'):
    return '<div class="cta"><h2>%s</h2><p>%s</p><a class="btn" href="/?src=guide-%s#reserve">Reserve a free seat</a></div>'%(h,p,slug)
def prompt(t): return '<div class="prompt"><small>Copy and paste</small><p>%s</p></div>'%t
def faqhtml(f): return '<h2>Common questions</h2>'+''.join('<details><summary>%s</summary><p>%s</p></details>'%(q,a) for q,a in f)
HOW='''<h2>How Riside classes work</h2>
<p>Riside Learning runs live AI classes for adults on Zoom, taught by Holden Eckard. Groups hold 12 or fewer people so everyone can ask questions. Classes meet Tuesday and Thursday at 7 pm Eastern, with a Saturday 10 am Eastern backup. Your first class is free, then membership is $46 a month and you can cancel any time.</p>'''
G=[]

# 1
f=[("Are there AI classes near me?","Check your public library, senior center and community college first, since many run technology workshops. If nothing local fits, a live online class gives you the same teacher interaction from home."),
("Is an online AI class as good as an in-person one?","For beginners, a live online class in a small group is very close, because you can ask questions out loud and the teacher can see your screen. A recorded video course is a different thing and does not answer questions."),
("How do I find AI classes in my city?","Search your city name with AI class or technology workshop, call your library, and ask your local Area Agency on Aging. Riside also has a page for many US cities listing local learning resources."),
("What should I ask before signing up?","Ask the class size, whether it starts from zero, the full monthly price, how to cancel, and whether you can try one session first.")]
G.append(dict(slug='ai-classes-near-me',
 title='AI Classes Near Me: How to Find a Good One in Your Area',
 desc='Looking for AI classes near you? Where to check locally, how live online classes compare, and the questions to ask before you sign up.',
 lede='Searching for AI classes near me usually turns up a mix of ads, corporate training and a few real community options. Here is where genuine beginner classes tend to be, and how to pick one without wasting money.',
 related=['ai-classes-for-seniors','free-tech-help-at-libraries-and-senior-centers','online-ai-class-vs-youtube-videos'],
 faq=f,
 body='''<h2>Start with the places that are usually free</h2>
<ol class="steps"><li><b>Your public library.</b> Call or stop by and ask whether they run technology classes or one-on-one tech help. Even if they do not teach AI directly, staff often know who does.</li>
<li><b>Senior and community centers.</b> Many host monthly workshops. The <a href="https://eldercare.acl.gov/" rel="noopener">Eldercare Locator</a> can point you to your local Area Agency on Aging.</li>
<li><b>Community colleges and adult education.</b> Look for non-credit or continuing education listings. Check the posted date, since AI tools change fast and a 2022 syllabus will be out of date.</li>
<li><b>Local business groups.</b> Chambers of commerce and small business development centers often run short AI sessions for owners.</li></ol>
<h2>Why many people end up taking a live online class</h2>
<p>AI classes are unusually well suited to the internet, because the tool itself runs on your own phone or computer. A live class on Zoom lets the teacher watch you try things and fix problems right away. It also removes the drive, the weather and the parking, which matters if mobility is limited, and it means your options are not limited to what your town happens to offer.</p>
<p>The key word is <i>live</i>. A live class in a small group lets you speak up. A pre-recorded course is fine for some people, but you cannot ask it a question. We compare both in <a href="/guides/online-ai-class-vs-youtube-videos/">online AI class versus YouTube videos</a>.</p>
<h2>Look at your city's page</h2>
<p>We keep a page for many US cities with local learning resources, libraries and tips. Browse the <a href="/ai-classes/">AI classes by city directory</a> and find yours.</p>
<h2>A short checklist before you sign up</h2>
<ul class="loc"><li><b>Class size.</b> Twelve or fewer is ideal for beginners.</li><li><b>Starting point.</b> It should assume you know nothing.</li><li><b>Total price.</b> Ask what you pay per month and how to cancel.</li><li><b>Trial.</b> A real class lets you try one session first.</li><li><b>Safety.</b> The teacher should cover what never to type into a chatbot.</li></ul>
'''+HOW+cta('ai-classes-near-me')+faqhtml(f)))

# 2
f=[("What can a small business owner use AI for first?","The quickest wins are customer emails, review replies, product or service descriptions, social posts and weekly planning. These save time without touching sensitive data."),
("Do I need to be technical to use AI in my business?","No. If you can write an email you can use a chatbot. You describe what you want in plain language and refine the result."),
("Is it safe to put customer information into ChatGPT?","Avoid names, phone numbers, addresses and payment details. Describe the situation generally and add the specifics yourself afterward."),
("How long before AI saves me real time?","Most owners notice it within the first week on repetitive writing tasks such as quotes, follow-ups and listings.")]
G.append(dict(slug='ai-classes-for-small-business-owners',
 title='AI Classes for Small Business Owners: What to Learn First',
 desc='What small business owners should learn first about AI, five tasks to try this week, and how to choose a class that fits a busy schedule.',
 lede='Running a small business means you are the marketing department, bookkeeper and customer service all at once. AI will not replace you, but used well it takes the writing and planning chores off your plate. This guide covers what to learn first and how to find a class that respects your time.',
 related=['ai-for-small-business-getting-started','write-customer-emails-with-ai','answer-customer-reviews-with-ai'],
 faq=f,
 body='''<h2>Five tasks to try this week</h2>
<ol class="steps"><li><b>Customer emails.</b> Quotes, follow-ups, polite reminders about unpaid invoices. Paste a rough draft and ask for a friendlier or firmer version.</li>
<li><b>Review replies.</b> Draft a calm, specific response to a negative review in under a minute. See <a href="/guides/answer-customer-reviews-with-ai/">answering customer reviews with AI</a>.</li>
<li><b>Service or product descriptions.</b> Turn bullet points into clear listings for your website or marketplace.</li>
<li><b>Social posts.</b> A week of posts from one conversation about your business, in your voice.</li>
<li><b>Weekly planning.</b> List everything on your mind and ask for a prioritized plan for the week.</li></ol>
'''+prompt('I run a [type of business] in [town]. Write a short, friendly email to a customer who asked for a quote last week and has not replied. Keep it under 100 words and do not sound pushy.')+'''
<h2>What to be careful about</h2>
<ul class="loc"><li><b>Customer privacy.</b> Leave out names, contact details and payment information. Describe, then fill in.</li><li><b>Pricing and legal claims.</b> Review anything that states a price, a guarantee or a legal term yourself before sending.</li><li><b>Your voice.</b> Give the AI a sample of how you write so it does not sound generic.</li></ul>
<p>Our guide to <a href="/guides/what-never-to-type-into-ai-chatbot/">what never to type into an AI chatbot</a> has the full list.</p>
<h2>Choosing a class that fits a busy schedule</h2>
<p>Look for a small live class, ideally in the evening, that practices on real tasks from your business rather than abstract demos. You should leave each session with something you can use the next morning. Avoid courses that bundle expensive software or promise to automate your whole company.</p>
'''+HOW+'''
<p>Owners who want a team to learn together can also look at our <a href="/partners/">partner options</a>.</p>
'''+cta('ai-classes-for-small-business-owners',h='Learn on your own business tasks',p='Your first class is free. Evening classes in small groups, no technical background needed.')+faqhtml(f)))

# 3
f=[("What can teachers use AI for?","Lesson planning, differentiating materials, drafting parent emails, building rubrics and quiz questions, and reducing paperwork. Students' personal information should stay out of it."),
("Is it okay to use AI as a teacher?","Check your school or district policy first. Many allow it for planning and communication but not for entering student data."),
("Will AI do my grading?","It can help draft feedback and rubrics, but you remain the judge. Always review what it produces."),
("Are there AI classes for teachers?","Some districts and education groups offer sessions. A live evening class is a flexible option that does not depend on your district.")]
G.append(dict(slug='ai-classes-for-teachers',
 title='AI Classes for Teachers: Save Time Without Cutting Corners',
 desc='How teachers can use AI for planning and communication, what to avoid, and how to find a class that fits around a school day.',
 lede='Teachers already carry a heavy load of planning, communication and paperwork. AI can take a real chunk of that away if you use it for the right things and keep student information out of it. Here is how to get started and what to look for in a class.',
 related=['ai-for-teachers-getting-started','write-a-lesson-plan-with-ai','write-parent-emails-with-ai'],
 faq=f,
 body='''<h2>Where AI helps most</h2>
<ul class="loc"><li><b>Lesson planning.</b> Ask for an outline, then adjust it. See <a href="/guides/write-a-lesson-plan-with-ai/">writing a lesson plan with AI</a>.</li><li><b>Differentiation.</b> Rewrite one reading at three levels.</li><li><b>Parent communication.</b> Draft a clear, kind note, then add the specifics. See <a href="/guides/write-parent-emails-with-ai/">parent emails with AI</a>.</li><li><b>Rubrics and quizzes.</b> Generate a first version in minutes.</li><li><b>Substitute plans and newsletters.</b> Routine documents that eat evenings.</li></ul>
'''+prompt('I teach 5th grade. Write a one-page lesson outline on fractions as parts of a whole, with a 10-minute warm-up, a hands-on activity using paper, and three exit-ticket questions.')+'''
<h2>Guardrails that matter</h2>
<ul class="loc"><li><b>Student privacy.</b> Never enter names, grades, IEP details or anything identifying.</li><li><b>School policy.</b> Know what your district allows before you start.</li><li><b>Accuracy.</b> Check facts, dates and examples. AI can be confidently wrong.</li><li><b>Your judgment.</b> Use it for drafts, not decisions about students.</li></ul>
<h2>What to look for in a class</h2>
<p>Pick a small live class with hands-on practice using your own subject and grade level, held after school hours. Be wary of anything that tells you AI will replace lesson planning altogether, or that asks you to upload student work.</p>
'''+HOW+cta('ai-classes-for-teachers',h='Try a free evening class',p='Your first class is free. Small groups on Zoom after the school day.')+faqhtml(f)))

# 4
f=[("Which AI skills matter most at work?","Writing clear prompts, checking outputs, summarizing documents, drafting communication and knowing what not to share with a tool."),
("Will AI take my job?","Some tasks change, and people who can use AI well tend to be more valuable. Learning it is a practical hedge."),
("Can I use ChatGPT on work documents?","Check your employer's policy. Many companies restrict sharing confidential material with public tools."),
("How much time do I need to learn?","Ten to fifteen minutes a day plus one live session a week is enough to build real confidence in a month.")]
G.append(dict(slug='ai-training-for-working-professionals',
 title='AI Training for Working Professionals: A Practical Starting Plan',
 desc='A practical plan for mid-career professionals to learn AI: skills that matter, a four-week routine, and how to pick training that fits your schedule.',
 lede='You do not need to become a programmer to stay relevant. For most mid-career professionals, the useful skills are knowing how to ask well, how to check what comes back, and where AI saves time in your week. This plan fits around a full-time job.',
 related=['ai-at-work-for-non-technical-people','time-management-with-ai-for-busy-professionals','will-ai-take-my-job'],
 faq=f,
 body='''<h2>The skills that actually transfer</h2>
<ol class="steps"><li><b>Asking clearly.</b> Say what you want, who it is for and what good looks like. See <a href="/guides/how-to-write-a-good-prompt/">how to write a good prompt</a>.</li>
<li><b>Checking the output.</b> Treat it like a capable intern whose work you still review.</li>
<li><b>Summarizing and drafting.</b> Long documents, meeting notes, status updates and emails.</li>
<li><b>Knowing the limits.</b> Confidential information and unverifiable claims stay out.</li></ol>
<h2>A four-week routine</h2>
<ul class="loc"><li><b>Week 1.</b> Use a free chatbot for one email a day.</li><li><b>Week 2.</b> Summarize one long document or meeting a day.</li><li><b>Week 3.</b> Plan your day or week with it each morning.</li><li><b>Week 4.</b> Build a saved prompt for a task you repeat and share it with a colleague.</li></ul>
'''+prompt('Here are my rough notes from today\'s meeting. Turn them into a clear summary with decisions made, open questions and who owns each action. Keep it under 150 words.')+'''
<h2>Choosing training that fits</h2>
<p>For most people, short live sessions in the evening beat a long weekend course, because you can practice during the week and bring questions back. Look for practice on your own work tasks and a clear statement about privacy and confidential information.</p>
'''+HOW+cta('ai-training-for-working-professionals',h='Fit AI into your week',p='Your first class is free. Evening sessions in small groups.')+faqhtml(f)))

# 5
f=[("Is ChatGPT hard to learn?","No. You type in plain language. The skill is in asking clearly and checking answers, which a few weeks of practice builds."),
("Do I have to pay to use ChatGPT?","There is a free version with limits. Beginners can learn the basics without paying."),
("What is the difference between ChatGPT, Claude and Gemini?","They are similar chat assistants from different companies with different strengths. Learning one makes the others easy."),
("Can I take a ChatGPT class if I am not good with computers?","Yes. A good beginner class starts from opening the app.")]
G.append(dict(slug='chatgpt-classes-for-adults',
 title='ChatGPT Classes for Adults: What a Good Beginner Class Covers',
 desc='What a beginner ChatGPT class for adults should cover, how long it takes to feel comfortable, and how to try one free.',
 lede='ChatGPT classes for adults vary widely. Some are slide decks about the future of AI, others are hands-on practice. Here is what a genuinely useful beginner class covers so you can compare options.',
 related=['how-to-learn-chatgpt-for-beginners','what-is-chatgpt','free-vs-paid-ai-chatbots'],
 faq=f,
 body='''<h2>The six things a beginner class should cover</h2>
<ol class="steps"><li><b>Getting set up.</b> Opening the app or website and creating an account safely.</li><li><b>Asking questions.</b> Plain-language requests and how to add context.</li><li><b>Follow-ups.</b> Refining an answer instead of starting over.</li><li><b>Everyday uses.</b> Emails, letters, planning, explaining confusing documents.</li><li><b>Checking accuracy.</b> Why AI makes mistakes and how to verify. See <a href="/guides/what-is-an-ai-hallucination/">what is an AI hallucination</a>.</li><li><b>Privacy and scams.</b> What never to type, and how to spot AI-powered scams.</li></ol>
<h2>How long until you feel comfortable?</h2>
<p>Most adults feel comfortable after three to four weeks of regular use, around ten minutes a day, with one live session a week to ask questions. That rhythm matters more than the length of any single class.</p>
<h2>Free or paid?</h2>
<p>You can learn everything a beginner needs on the free version of ChatGPT. Paying becomes worthwhile only if you hit the limits. Read <a href="/guides/free-vs-paid-ai-chatbots/">free versus paid AI chatbots</a> before spending anything.</p>
'''+HOW+cta('chatgpt-classes-for-adults')+faqhtml(f)))

# 6
f=[("What should retirees use AI for?","Everyday questions, letters, trip planning, hobbies, family history and understanding paperwork. It is a patient helper for anything you would otherwise search or ask a relative about."),
("Is AI safe for retirees?","Yes, with basic habits: never share passwords or financial details, double check important answers, and be alert to scams that use AI voices."),
("Do I need a smartphone?","A phone, tablet or computer all work. Use whatever you are most comfortable with."),
("Are classes for retirees different?","Good ones go slower, start from zero and use examples from daily life.")]
G.append(dict(slug='ai-classes-for-retirees',
 title='AI Classes for Retirees: Learning at Your Own Pace',
 desc='Why AI is worth learning in retirement, what to use it for, how to stay safe, and what a good class for retirees looks like.',
 lede='Retirement is a great time to learn something new, and AI is a patient, always-available helper for hobbies, travel, letters and paperwork. This guide covers what to try and how to find a class that moves at a comfortable pace.',
 related=['chatgpt-prompts-for-retirees','use-ai-to-plan-your-retirement-days','ai-classes-for-seniors'],
 faq=f,
 body='''<h2>Ten ideas to try</h2>
<ul class="loc"><li>Plan a trip or a day out.</li><li>Draft a letter or a thank-you note.</li><li>Explain a confusing bill or form in plain words.</li><li>Look up recipes from what is in the fridge.</li><li>Start writing your life story.</li><li>Learn about your family history.</li><li>Practice a language before a trip.</li><li>Get gift or hobby ideas.</li><li>Learn the rules of a new game.</li><li>Ask the questions you never got around to.</li></ul>
<p>See <a href="/guides/chatgpt-prompts-for-retirees/">ChatGPT prompts for retirees</a> for ready-to-use examples.</p>
<h2>Staying safe</h2>
<ul class="loc"><li>Never type passwords, card or bank numbers.</li><li>Be skeptical of calls that sound like family asking for money, since voices can be faked. Agree on a family code word.</li><li>Check important health, money and legal answers with a professional.</li></ul>
<h2>What a good class looks like</h2>
<p>Small groups, a slow pace, patience with repeated questions, and lots of practice on topics you care about. You should never feel rushed or embarrassed to ask.</p>
'''+HOW+cta('ai-classes-for-retirees')+faqhtml(f)))

# 7
f=[("Can we host an AI class for our club or church group?","Yes. Riside works with groups that want a class for their members. See the partner options or contact us."),
("How big should a group class be?","Twelve or fewer works best for beginners, because everyone can ask questions."),
("What does a group need?","A meeting space with internet, or Zoom for remote members, and a screen if you are meeting in person."),
("Does it cost the group anything?","Contact us to discuss options for your group.")]
G.append(dict(slug='ai-classes-for-clubs-and-community-groups',
 title='AI Classes for Clubs and Community Groups: How to Set One Up',
 desc='How libraries, clubs, churches and community groups can offer an AI class for members, what to plan and what to avoid.',
 lede='If your library, club, church or neighborhood group wants to offer an AI class, the setup is simpler than most organizers expect. Here is how to plan one that members actually come back to.',
 related=['ai-classes-for-seniors','free-tech-help-at-libraries-and-senior-centers','what-to-expect-in-your-first-live-ai-class'],
 faq=f,
 body='''<h2>Planning checklist</h2>
<ol class="steps"><li><b>Pick a size.</b> Twelve or fewer per group for beginners.</li><li><b>Pick a format.</b> In person, on Zoom, or both.</li><li><b>Set a rhythm.</b> A weekly one-hour session builds more skill than a one-time workshop.</li><li><b>Choose practical topics.</b> Emails, planning, scam safety and everyday questions.</li><li><b>Settle safety rules up front.</b> No passwords or private details typed into chatbots.</li></ol>
<h2>Common mistakes</h2>
<ul class="loc"><li>Making it too big to ask questions.</li><li>Starting with theory instead of hands-on practice.</li><li>Forgetting that some attendees will need help signing in.</li></ul>
<h2>Getting help</h2>
<p>Riside Learning teaches live AI classes for adult groups. Organizations can see our <a href="/partners/">partner page</a> for options, and members get recordings so no one misses out.</p>
'''+HOW+cta('ai-classes-for-clubs-and-community-groups',h='See how a class feels first',p='Your first class is free. Join one session and see if it would suit your group.')+faqhtml(f)))

urls=[]
for g in G:
    url='https://riside.com/guides/%s/'%g['slug']; urls.append((g,url))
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
