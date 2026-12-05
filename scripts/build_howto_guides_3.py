#!/usr/bin/env python3
"""Writes how-to and glossary guides to /guides/<slug>/index.html. Idempotent. Reuses the pillar template."""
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

def mk(slug,title,desc,lede,steps,prompts,tips,faq,related,extra=''):
    body='<h2>Step by step</h2><ol class="steps">'+''.join('<li><b>%s</b> %s</li>'%s for s in steps)+'</ol><h2>Prompts to try</h2>'+''.join(prompt(p) for p in prompts)+'<h2>Tips</h2><ul class="loc">'+''.join('<li>%s</li>'%t for t in tips)+'</ul>'+extra+HOW+cta(slug)+faqhtml(faq)
    G.append(dict(slug=slug,title=title,desc=desc,lede=lede,related=related,faq=faq,body=body))

mk('how-to-use-ai-to-write-meeting-agendas','How to Use AI to Write a Meeting Agenda That Keeps Everyone on Track','Use AI to build a clear meeting agenda in minutes: purpose, timed topics, owners and a follow-up note. Includes prompts you can copy.',
 'A good agenda is the difference between a useful meeting and an hour nobody gets back. AI can turn a messy list of topics into a timed agenda and a follow-up note in a couple of minutes.',
 [('Start with the purpose.','Write one sentence on what the meeting must decide or produce.'),('List the topics.','Dump everything on your mind in any order.'),('Ask for a timed agenda.','Give the total length and the people involved.'),('Send it ahead.','Share it a day early so people can prepare.'),('Use it afterwards.','Paste your notes and ask for a summary of decisions and next steps.')],
 ['I am running a 45-minute team meeting. The goal is to decide next month\'s schedule. Topics: [list]. Write a timed agenda with an owner for each item and a 5-minute buffer at the end.','Here are my rough notes from the meeting: [paste]. Write a follow-up email listing decisions, action items with owners and due dates, and open questions.'],
 ['Cut topics that do not need a meeting. A short email may do.','End with five minutes for next steps so nothing is left vague.','Do not paste confidential material into a public chatbot.'],
 [('Can AI take meeting notes?','Some tools can record and summarize, but check your workplace policy first. Pasting your own notes into a chatbot also works.'),('How long should an agenda be?','One page. If it needs more, the meeting probably needs splitting.')],
 ['summarize-meetings-and-notes-with-ai','ai-note-taking-for-meetings-and-classes','time-management-with-ai-for-busy-professionals'])

mk('how-to-use-ai-to-write-an-out-of-office-message','How to Write an Out-of-Office Message with AI: Templates and Tips','Write a clear, professional out-of-office email reply with AI: dates, who to contact, tone options and copy-and-paste templates.',
 'An out-of-office message has one job: tell people when you are back and who to contact instead. AI can draft it in your tone in seconds.',
 [('Decide the dates.','Say when you leave and when you are back.'),('Name a backup.','Give one person and one way to reach them.'),('Pick a tone.','Formal, friendly or short.'),('Check it reads clearly.','Ask AI to cut anything unnecessary.')],
 ['Write a short, friendly out-of-office reply. I am away from [date] to [date]. For urgent matters contact [name] at [email]. Keep it under 60 words.','Write a formal out-of-office message for a vacation with limited email access. Do not say where I am going.'],
 ['Do not share travel details publicly. An auto-reply can tell strangers when your home is empty.','Include the return date, not just away.','Test it by emailing yourself.'],
 [('Should I say where I am going?','No. Keep it general for safety.'),('How long should it be?','Two to four short sentences.')],
 ['write-an-email-with-ai','write-clear-work-emails-with-ai','how-to-dictate-emails-with-ai-instead-of-typing'])

mk('how-to-use-ai-to-create-a-study-plan','How to Use AI to Create a Study Plan You Can Actually Follow','Build a realistic study plan with AI for a class, test or new skill: weekly schedule, practice quizzes and ways to stay on track.',
 'Whether you are learning for a certificate, a test or just curiosity, a clear plan beats good intentions. AI can build a schedule around your real life and quiz you along the way.',
 [('State the goal and date.','What are you learning and by when?'),('Say how much time you have.','Be honest about hours per week.'),('Ask for a weekly plan.','Break the topic into small weekly pieces.'),('Add practice.','Ask for quizzes and review questions.'),('Adjust.','If you fall behind, tell the AI and ask it to re-plan.')],
 ['I want to learn [topic] in 8 weeks with 3 hours a week. Make a week-by-week plan with a small goal for each week and one practice task.','Quiz me on [topic] with five questions, one at a time, and explain any I miss.','I fell behind this week. Rework my remaining plan so I still finish by [date].'],
 ['Short regular sessions beat long rare ones.','Use real course materials as your source. AI can explain, but check facts against them.','Teach it back: explain what you learned in your own words and ask AI to point out gaps.'],
 [('Can AI replace a teacher?','It is a good helper, but a live teacher can see your confusion and correct it. See our guide on AI versus a human tutor.'),('Is AI accurate enough for studying?','Mostly, but it can be wrong. Check against your textbook or course.')],
 ['ai-vs-human-tutor','learn-something-new-with-ai','use-ai-to-learn-a-new-skill-at-work'])

mk('how-to-use-ai-to-write-a-reference-letter','How to Write a Reference Letter with AI Help (Without Sounding Generic)','Write a specific, credible reference letter with AI: what to include, how to add real examples and a prompt that avoids empty praise.',
 'A strong reference letter is specific. AI can give you the structure and polish, but the real examples must come from you.',
 [('Gather three specifics.','Think of real moments that show the person\'s strengths.'),('State your relationship.','How long and in what role you worked with them.'),('Draft with AI.','Provide the specifics so the letter does not sound generic.'),('Edit in your voice.','Remove any phrase you would never say.'),('Keep it honest.','Only write what you can stand behind.')],
 ['Write a one-page reference letter for [name], who worked for me as [role] for [years]. Include these three specific examples: [examples]. Warm but professional. Avoid empty phrases like hard worker.'],
 ['Specifics beat adjectives. A story about handling a difficult customer is worth more than a paragraph of praise.','Remove personal details you are not comfortable sharing.','Do not exaggerate. Reviewers notice.'],
 [('How long should a reference letter be?','One page is usually right.'),('Can I decline to write one?','Yes. It is better to decline than to write a lukewarm letter.')],
 ['write-a-student-recommendation-letter-with-ai','write-a-linkedin-recommendation-with-ai','write-a-thank-you-note-with-ai'])

mk('how-to-use-ai-to-write-instructions-for-a-house-sitter','How to Use AI to Write Instructions for a House Sitter or Pet Sitter','Create a clear one-page guide for a house or pet sitter with AI: routines, contacts, emergencies and a checklist.',
 'Before you travel, a clear one-page guide saves you worry. AI can turn your scattered notes into a tidy sheet that a sitter can follow.',
 [('List what matters.','Feeding times, medications, plants, mail, trash day, thermostat.'),('Add contacts.','Vet, neighbor, and a way to reach you.'),('Ask for a one-page sheet.','Group items under clear headings.'),('Print it.','Put it on the fridge.'),('Leave out secrets.','Never include passwords, alarm codes or key locations in a document you share online.')],
 ['Turn these notes into a clear one-page guide for a pet and house sitter, with headings for Morning, Evening, Weekly tasks, Contacts and What to do in an emergency: [paste notes].'],
 ['Share alarm codes in person, not in writing.','Ask the sitter to send a daily photo or text.','Include the vet\'s name and your pet\'s medications and doses as written by your vet.'],
 [('Should I put the guide online?','Print it or share it privately. Do not post it publicly.'),('What else should I include?','Where the first aid kit is, and which neighbors to call.')],
 ['packing-list-and-travel-prep-with-ai','use-ai-for-pet-care-questions','organize-your-day-with-ai'])

mk('how-to-use-ai-to-write-a-professional-bio','How to Use AI to Write a Professional Bio (Short, Medium and Long)','Write a professional bio with AI for a website, speaker page or LinkedIn: three lengths, a prompt and tips for sounding like you.',
 'You need a bio more often than you think: for a speaker page, a board, a website. AI can turn your facts into three lengths you can reuse.',
 [('Gather your facts.','Current role, past roles, key achievements, one personal detail.'),('Choose the voice.','First person or third person.'),('Ask for three lengths.','One sentence, one paragraph, and a longer version.'),('Edit for accuracy.','Check every date and claim.')],
 ['Write three versions of a professional bio in third person: 25 words, 80 words and 200 words. Facts: [list]. Warm, confident, no buzzwords.'],
 ['Do not let AI add awards or numbers you did not give it.','Add one human detail, such as a hobby, to be memorable.','Update it once a year.'],
 [('First or third person?','Third person for formal pages, first person for personal sites.'),('How long should it be?','Keep a short and a medium version ready.')],
 ['write-your-business-bio-and-about-page-with-ai','improve-your-linkedin-profile-with-ai','write-a-better-resume-with-ai'])

mk('how-to-use-ai-to-plan-a-childs-birthday-party','How to Use AI to Plan a Child\'s Birthday Party (Budget, Schedule and Games)','Plan a birthday party with AI: guest list, budget, timeline, games and a shopping list. Includes copy-and-paste prompts.',
 'A great party is mostly planning. AI can build a schedule, a shopping list and a few games in minutes, so you can enjoy the day.',
 [('Set the basics.','Child\'s age, number of kids, budget, location and time.'),('Get a timeline.','Ask for a simple hour-by-hour plan.'),('Pick games.','Ask for age-appropriate activities with little setup.'),('Make the shopping list.','Include food, decorations and prizes.'),('Plan for allergies.','Ask guests ahead and plan around them.')],
 ['Plan a 2-hour birthday party for eight 6-year-olds at home with a $150 budget. Give me a timeline, three simple games, a snack menu and a shopping list.','Suggest five low-cost party favor ideas for 6-year-olds that are not candy.'],
 ['Check food allergies with parents.','Have a backup indoor plan for outdoor parties.','Keep the schedule short for young children.'],
 [('How early should I plan?','Two to three weeks ahead is comfortable.'),('Can AI suggest themes?','Yes. Ask for five theme ideas based on what the child loves.')],
 ['plan-an-anniversary-or-party-with-ai','gift-ideas-with-ai','plan-a-family-reunion-with-ai'])

mk('how-to-use-ai-to-write-a-complaint-to-an-airline','How to Use AI to Write a Complaint to an Airline About a Delay or Lost Bag','Write a clear complaint to an airline with AI: facts to gather, a prompt, and tips for getting a refund or compensation.',
 'Airline complaints work best when they are calm, specific and short. AI helps you organize the facts and keep the tone firm but polite.',
 [('Gather the facts.','Flight number, date, booking reference, what happened and what it cost you.'),('Say what you want.','A refund, a voucher or compensation.'),('Draft with AI.','Ask for a calm, specific message.'),('Send in writing.','Use the airline\'s official form or email and keep a copy.'),('Escalate if needed.','If there is no reply, look up your options with a consumer protection agency.')],
 ['Write a polite but firm complaint to an airline. Flight [number] on [date] was delayed [hours]. I missed [consequence] and spent $[amount]. I would like a refund of [amount]. Keep it under 150 words and list the facts first.'],
 ['Keep receipts and screenshots.','Rules differ by country and flight, so check your rights before you write.','Do not include full card numbers.'],
 [('Will AI know my rights?','It can explain general rules, but check the airline\'s policy and official sources.'),('How long should I wait for a reply?','Note the airline\'s stated response time and follow up after.')],
 ['write-a-complaint-letter-with-ai','ai-polite-complaint-letter','travel-scams-to-avoid'])

mk('how-to-use-ai-to-write-a-letter-to-a-neighbor','How to Use AI to Write a Polite Letter to a Neighbor About a Problem','Write a calm, kind note to a neighbor about noise, a fence, parking or a pet: a structure and prompts that avoid starting a feud.',
 'Neighbor problems often grow because the first message is too sharp. AI can help you write a note that is clear, kind and hard to take offense at.',
 [('Describe the issue neutrally.','Facts only, no blame.'),('Say what you would like.','One simple request.'),('Add something warm.','A line that shows you value being neighbors.'),('Deliver kindly.','A short handwritten or printed note, or a face-to-face chat.')],
 ['Write a friendly note to my neighbor about [issue]. Start with something kind, state the problem without blame, make one clear request and end warmly. Under 100 words.'],
 ['Read it as if you were the neighbor. Would it sting?','Talk in person first if you can.','For serious issues, check local rules and keep records.'],
 [('Should I send it or talk first?','Talk first when it is safe. A note is a good backup.'),('What if it does not work?','Your city or HOA may have a process.')],
 ['write-a-letter-to-your-landlord-or-hoa-with-ai','help-with-a-hard-conversation-using-ai','reply-to-a-difficult-email'])

mk('ai-prompts-for-teachers','AI Prompts for Teachers: 15 Ready-to-Use Examples','Fifteen copy-and-paste AI prompts for teachers: lesson plans, parent emails, rubrics, differentiation and more, with privacy tips.',
 'Here are fifteen prompts teachers use most, organized by task. Replace the brackets, then adjust the output to fit your class. Keep student names and details out of every prompt.',
 [('Planning.','Lesson outlines, warm-ups, exit tickets.'),('Materials.','Readings at different levels, quizzes, rubrics.'),('Communication.','Parent emails, newsletters, substitute plans.'),('Review.','Always read and edit before using.')],
 ['Create a 45-minute lesson plan on [topic] for [grade] with a warm-up, direct instruction, practice and an exit ticket.','Rewrite this passage at a [grade] reading level and at a [grade] reading level: [paste].','Write a 4-level rubric for a [grade] persuasive essay with criteria for claim, evidence, organization and conventions.','Write a kind parent email about [general situation] with a clear next step. Do not include any student names.','Give me 10 quick formative assessment ideas for [topic].','Create a one-page substitute plan for a [grade] [subject] class with a clear schedule and instructions.','Write 10 multiple-choice questions on [topic] with answer key and a one-line explanation for each answer.','Suggest three hands-on activities for [topic] using materials found in most classrooms.'],
 ['Never enter student names, grades or support plans.','Check your district\'s policy.','Verify facts and examples before using them.'],
 [('Is it okay to use AI as a teacher?','Check your school policy. Many allow it for planning and communication.'),('Will AI replace lesson planning?','It speeds up drafts. Your judgment about your students still decides what works.')],
 ['ai-classes-for-teachers','write-a-lesson-plan-with-ai','write-parent-emails-with-ai'])

mk('ai-prompts-for-small-business-owners','AI Prompts for Small Business Owners: 15 Time-Saving Examples','Fifteen AI prompts for small business owners: customer emails, social posts, listings, reviews, weekly planning and more.',
 'These fifteen prompts cover the writing and planning chores that eat an owner\'s week. Fill in the brackets and keep customer details out.',
 [('Customers.','Quotes, follow-ups, reminders, review replies.'),('Marketing.','Posts, descriptions, newsletters.'),('Operations.','Checklists, procedures, weekly planning.'),('Review.','Check prices, claims and tone before sending.')],
 ['Write a friendly follow-up email to a customer who requested a quote and has not replied. Under 80 words.','Draft a calm reply to a negative review that mentions [issue]. Apologize, offer to make it right and keep it under 80 words.','Write five social media posts for a [type of business] in [town] for next week, each with a different angle.','Write a product or service description from these bullet points: [list]. Friendly, clear, 60 words.','Create a step-by-step checklist for opening my [type of business] each morning.','Write a polite but firm reminder about an invoice that is [days] overdue.','Turn these notes into a one-page standard operating procedure: [notes].','Make a weekly plan from this to-do list, with the three most important tasks first: [list].'],
 ['Avoid customer names, phone numbers and payment details.','Review prices and promises yourself.','Give AI a sample of your own writing so it matches your voice.'],
 [('Which prompt should I try first?','Customer follow-ups. They are quick and low risk.'),('Can AI write my website?','It can draft the text, but you should review and edit everything.')],
 ['ai-classes-for-small-business-owners','ai-for-small-business-getting-started','write-customer-emails-with-ai'])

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
