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

# 1
f=[("What is a good first prompt for ChatGPT?","Tell it who you are, what you need and how you want the answer. For example: I am a beginner, explain how a heat pump works in five short sentences."),
("Do prompts have to be perfect?","No. If the first answer misses, reply with what to change. Follow-ups usually work better than starting over."),
("Should I include personal details in prompts?","Leave out passwords, account and card numbers and private medical records. Describe your situation in general terms."),
("Do these prompts work in Claude and Gemini?","Yes. The same plain-language prompts work in all the major chat assistants.")]
PL=[('Writing',['Write a friendly email to my neighbor asking them to keep their dog off my lawn. Keep it polite and under 80 words.','Here is my rough draft: [paste]. Fix the spelling and grammar but keep my voice.','Write a short thank-you note to [name] for [gift or help]. Warm, not formal.','Make this paragraph shorter and easier to read: [paste].']),
('Planning',['Plan a relaxed 3-day trip to [place] for two adults who do not like long walks. Give me a simple day-by-day list.','I have chicken, rice and broccoli. Give me three easy dinner ideas and the steps for the simplest one.','Make a one-week schedule for walking, grocery shopping and calling family, around a doctor visit on Wednesday at 2 pm.','I am hosting 8 people for dinner. Make a shopping list and a timeline for the day.']),
('Learning',['Explain [topic] as if I am smart but new to it. Use an everyday example and keep it under 150 words.','Quiz me with five questions about [topic], one at a time, and tell me if I am right.','Teach me ten useful phrases in [language] for a trip, with simple pronunciation.','What are the pros and cons of [option A] versus [option B]? Put them in a small table.']),
('Paperwork and decisions',['Explain this letter in plain words and tell me what, if anything, I need to do and by when: [paste with names and numbers removed].','Give me ten questions to ask at my doctor appointment about [topic].','Write a polite complaint to [company] about [problem] and ask for a refund.','What should I check before signing a lease or contract like this? List the key things to look for.']),
('Fun and curiosity',['Suggest five books like [favorite book] and say in one line why I might like each.','Write a short bedtime story for a five-year-old about a brave turtle.','Give me a riddle, then wait for my guess before telling me the answer.','I only have 20 minutes a day. Suggest a simple hobby I could start and a first small step.'])]
plhtml=''.join('<h2>%s</h2>'%h+''.join(prompt(p) for p in ps) for h,ps in PL)
G.append(dict(slug='chatgpt-prompts-for-beginners',
 title='ChatGPT Prompts for Beginners: 20 Copy-and-Paste Examples',
 desc='Twenty simple ChatGPT prompts for beginners to copy and paste: writing, planning, learning, paperwork and fun, plus the pattern that makes any prompt better.',
 lede='The hardest part of using ChatGPT is knowing what to type. These twenty prompts cover everyday needs. Copy one, fill in the brackets, and adjust the answer with follow-ups.',
 related=['how-to-write-a-good-prompt','how-to-learn-chatgpt-for-beginners','chatgpt-prompts-for-retirees'],
 faq=f,
 body='''<h2>The pattern behind a good prompt</h2>
<p>Say <b>who you are</b>, <b>what you need</b>, and <b>how you want it</b> (length, tone, format). Every prompt below follows that pattern. For more, see <a href="/guides/how-to-write-a-good-prompt/">how to write a good prompt</a>.</p>'''+plhtml+'''
<h2>When an answer is not right</h2>
<p>Reply as you would to a person: shorter, simpler, more detail, or try a different angle. And always double check health, money and legal answers. See <a href="/guides/ai-mistakes-and-how-to-check/">why AI makes mistakes</a>.</p>'''+HOW+cta('chatgpt-prompts-for-beginners')+faqhtml(f)))

# 2
f=[("What does LLM stand for?","Large language model, the kind of program behind ChatGPT, Claude and Gemini. It learns patterns in huge amounts of text and uses them to write replies."),
("What is a hallucination in AI?","When an AI states something false in a confident tone. Always check important facts."),
("What is a token?","A small chunk of text, often part of a word, that an AI reads and writes. Limits on chat length are counted in tokens."),
("Is generative AI the same as ChatGPT?","ChatGPT is one example of generative AI, which is any AI that creates new text, images, audio or video.")]
terms=[('AI (artificial intelligence)','Computer programs that do tasks that normally need human thinking, such as understanding language or recognizing pictures.'),
('Chatbot','A program you talk to by typing or speaking. ChatGPT, Claude and Gemini are chatbots.'),
('Generative AI','AI that creates new content, such as text, images, music or video, rather than only sorting or labeling existing content.'),
('Large language model (LLM)','The engine inside most chatbots. It learned from enormous amounts of text to predict useful replies.'),
('Prompt','What you type or say to an AI. A clear prompt gets a better answer.'),
('Hallucination','A confident answer that is wrong or made up. See <a href="/guides/what-is-an-ai-hallucination/">what is an AI hallucination</a>.'),
('Token','A small piece of text an AI processes. Chats have a limit measured in tokens.'),
('Training data','The text, images and other material an AI learned from.'),
('Bias','When an AI favors some groups or views because of patterns in its training data. See <a href="/guides/does-ai-have-bias/">does AI have bias</a>.'),
('Deepfake','A fake photo, video or voice made with AI to look or sound like a real person. See <a href="/guides/deepfakes-explained-for-everyday-people/">deepfakes explained</a>.'),
('Voice cloning','Using AI to copy a real person\'s voice from a short sample, which scammers can misuse.'),
('Assistant','A chatbot designed to help with tasks, sometimes connected to your calendar or devices.'),
('Model','The trained AI itself. Companies release new versions, so the same chatbot can improve over time.'),
('Context','Everything the AI can see in the current chat, including what you already said.'),
('Multimodal','An AI that can work with more than one kind of input, such as text and photos together.'),
('Open-source AI','AI whose design is shared publicly so others can use and modify it.'),
('Algorithm','A set of step-by-step instructions a computer follows.'),
('Machine learning','A way of building AI where the computer learns patterns from examples instead of being programmed rule by rule.'),
('Fine-tuning','Extra training that adapts an existing AI to a specific job or style.'),
('Guardrails','Rules built into an AI to stop it from giving harmful or inappropriate answers.')]
thtml='<dl class="loc">'+''.join('<dt><b>%s</b></dt><dd>%s</dd>'%(a,b) for a,b in terms)+'</dl>'
G.append(dict(slug='ai-terms-explained-glossary',
 title='AI Terms Explained: A Plain-English Glossary for Beginners',
 desc='Twenty common AI words explained in plain English: chatbot, prompt, LLM, hallucination, token, deepfake and more, with no jargon.',
 lede='AI comes with a pile of jargon. This glossary explains the words you will hear most, in plain English, with links to deeper guides.',
 related=['what-is-generative-ai','what-is-a-chatbot-in-plain-english','how-ai-chatbots-work-in-plain-words'],
 faq=f,
 body='<h2>The words you will hear most</h2>'+thtml+'''<h2>You do not need to memorize these</h2>
<p>Most people use AI happily knowing only three words: chatbot, prompt and hallucination. Learn the rest as they come up.</p>'''+HOW+cta('ai-terms-explained-glossary')+faqhtml(f)))

# 3
f=[("Is Claude free?","Claude has a free version with usage limits and paid plans with more. Check the current options on the company's site."),
("How is Claude different from ChatGPT?","Both are chat assistants. They differ in style and strengths, so many people try both. See our comparison."),
("Can I use Claude on my phone?","Yes, through the website or the app on supported phones and tablets."),
("Is it safe to share personal information with Claude?","Treat it like any chatbot: leave out passwords, card numbers and private medical records.")]
G.append(dict(slug='how-to-use-claude-ai-for-beginners',
 title='How to Use Claude AI for Beginners: First Steps and Easy Prompts',
 desc='A beginner walkthrough for Claude AI: how to start, five easy things to try, how to get better answers, and what to keep private.',
 lede='Claude is a chat assistant from Anthropic that many people like for clear, careful writing and for working with long documents. Here is how to get started and what to try first.',
 related=['what-is-claude-ai','chatgpt-vs-claude','how-to-write-a-good-prompt'],
 faq=f,
 body='''<h2>Getting started</h2>
<ol class="steps"><li><b>Open it.</b> Go to the Claude website or install the app, then create an account with your email.</li><li><b>Type naturally.</b> Write as you would to a knowledgeable friend.</li><li><b>Keep chatting.</b> Reply to refine the answer rather than starting a new chat.</li></ol>
<h2>Five easy things to try</h2>'''+prompt('Explain what you can help me with in three short sentences, and suggest three things a beginner could try today.')+prompt('Here is a letter I received: [paste, with names and numbers removed]. Explain it in plain words and tell me if I need to act.')+prompt('Help me write a kind reply to an old friend I have not spoken to in years. Keep it under 100 words.')+prompt('Summarize this article in five bullet points: [paste].')+prompt('Plan a simple weekly dinner menu for two, with a shopping list.')+'''
<h2>Getting better answers</h2>
<ul class="loc"><li>Say who the answer is for and how long it should be.</li><li>Paste in your own text when you want it edited.</li><li>Ask it to check its work or list what it is unsure about.</li></ul>
<h2>Keep this private</h2>
<p>Do not type passwords, bank or card numbers, or private medical records. See <a href="/guides/what-never-to-type-into-ai-chatbot/">what never to type into an AI chatbot</a>. Not sure whether to choose Claude or something else? Read <a href="/guides/chatgpt-vs-claude-vs-gemini/">ChatGPT vs Claude vs Gemini</a>.</p>'''+HOW+cta('how-to-use-claude-ai-for-beginners')+faqhtml(f)))

# 4
f=[("Is Google Gemini free?","There is a free version, with paid plans for extra features. Check Google's site for current options."),
("Do I need a Google account for Gemini?","Usually yes. If you already use Gmail, you have one."),
("How is Gemini different from Google Search?","Search gives you a list of sources. Gemini writes a direct answer and lets you keep asking follow-ups. It can still be wrong, so check what matters."),
("Can Gemini use my photos?","Some versions let you upload a photo and ask about it. Only share pictures you are comfortable sending.")]
G.append(dict(slug='how-to-use-google-gemini-for-beginners',
 title='How to Use Google Gemini for Beginners: A Simple Starter Guide',
 desc='How to start with Google Gemini: signing in, what to ask first, how it differs from Google Search, and how to stay safe.',
 lede='Gemini is Google\'s AI assistant. If you already use Gmail or a Google account, you are most of the way to trying it. This guide covers the first steps and good beginner questions.',
 related=['what-is-google-gemini','chatgpt-vs-gemini','chatgpt-vs-google-search'],
 faq=f,
 body='''<h2>Getting started</h2>
<ol class="steps"><li><b>Sign in</b> with your Google account on the Gemini website or the Google app on your phone.</li><li><b>Ask a question</b> in plain words.</li><li><b>Follow up</b> to narrow, simplify or change the answer.</li></ol>
<h2>Good first questions</h2>'''+prompt('Explain in simple words how to tell if an email is a scam.')+prompt('Plan a relaxed one-day visit to [city] for two adults.')+prompt('Write a short note thanking my neighbor for watering my plants.')+'''
<h2>Gemini versus Google Search</h2>
<p>Search is best when you want sources, news or a specific website. An assistant is best when you want something explained, drafted or planned. Our guide <a href="/guides/chatgpt-vs-google-search/">ChatGPT vs Google Search</a> shows when to use which.</p>
<h2>Stay safe</h2>
<p>Do not type passwords, card numbers or private medical records, and double check important answers. See <a href="/guides/is-ai-safe-to-use/">is AI safe to use?</a></p>'''+HOW+cta('how-to-use-google-gemini-for-beginners')+faqhtml(f)))

# 5
f=[("Can AI really help me lower a bill?","It can help you prepare: find what to ask for, draft a polite script or message, and organize your points. You still make the call or send the message."),
("What bills can I negotiate?","Common ones are internet, cell phone, cable, insurance renewals and sometimes medical bills. Success varies."),
("Is it safe to paste my bill into AI?","Remove your name, address and account numbers first."),
("What if the company says no?","Ask politely if there is a retention or loyalty offer, and consider asking again later or comparing other providers.")]
G.append(dict(slug='how-to-use-ai-to-negotiate-a-bill',
 title='How to Use AI to Negotiate a Bill: Script, Email and Checklist',
 desc='Use AI to prepare for lowering a bill: what to gather, a phone script, a polite email and what to do if the answer is no.',
 lede='Calling to lower a bill is easier when you are prepared. AI will not do the negotiating for you, but it can write the script, organize your points and draft the email.',
 related=['use-ai-to-lower-your-monthly-bills','how-to-use-ai-to-understand-a-utility-or-insurance-bill','cancel-a-membership-or-subscription-with-ai'],
 faq=f,
 body='''<h2>Step 1: Gather the facts</h2>
<p>Write down your current price, how long you have been a customer, and any competitor offers you can find. Remove your name, address and account number before pasting anything into a chatbot.</p>
<h2>Step 2: Get a script</h2>'''+prompt('I pay $[amount] a month for [service] and have been a customer for [years] years. A competitor offers [offer]. Write a polite 60-second phone script asking for a lower rate, with a calm response if they say no.')+'''
<h2>Step 3: Or send a message</h2>'''+prompt('Write a short, polite email to [company] asking whether any loyalty or retention discount is available, mentioning that I have been a customer for [years] years and have seen a lower price elsewhere.')+'''
<h2>Step 4: Make the call</h2>
<ul class="loc"><li>Be friendly and specific.</li><li>Ask for the retention or loyalty department.</li><li>Write down the name of the person and what was promised.</li><li>Ask for any new price in writing.</li></ul>
<h2>If they say no</h2>
<p>Thank them, ask whether anything could change later, and compare alternatives. For more ideas see <a href="/guides/use-ai-to-lower-your-monthly-bills/">using AI to lower your monthly bills</a>.</p>'''+HOW+cta('how-to-use-ai-to-negotiate-a-bill')+faqhtml(f)))

# 6
f=[("How long should a resignation letter be?","Short is fine: a few sentences stating your last day and thanking them."),
("Do I have to explain why I am leaving?","No. You can keep the reason private."),
("How much notice should I give?","Two weeks is common, but check your contract or employer policy."),
("Should I send it by email?","Often yes, and follow up in person with your manager first when possible.")]
G.append(dict(slug='how-to-write-a-resignation-letter-with-ai',
 title='How to Write a Resignation Letter with AI: Examples and Tips',
 desc='Write a clear, gracious resignation letter with AI: what to include, copy-and-paste prompts and mistakes to avoid.',
 lede='A resignation letter should be short, gracious and clear about your last day. AI can give you a clean first draft in seconds that you then make your own.',
 related=['write-an-email-with-ai','handle-a-difficult-coworker-with-ai-coaching','prepare-for-a-job-interview-with-ai'],
 faq=f,
 body='''<h2>What to include</h2>
<ol class="steps"><li>That you are resigning, and your last day.</li><li>A short thank-you.</li><li>An offer to help with the handoff.</li></ol>
<h2>Try this prompt</h2>'''+prompt('Write a short, gracious resignation letter from [your role] to [manager name]. My last day is [date]. Thank them for the opportunity, offer to help with the handoff, and do not give a reason. Keep it under 120 words.')+'''
<h2>If you are leaving on difficult terms</h2>'''+prompt('Rewrite this resignation letter so it is neutral, professional and removes any frustration: [paste draft].')+'''
<h2>Mistakes to avoid</h2>
<ul class="loc"><li>Venting or criticizing. The letter may be kept in your file.</li><li>Forgetting a specific last day.</li><li>Telling coworkers before your manager.</li></ul>
<p>Also see <a href="/guides/prepare-a-handoff-document-with-ai/">preparing a handoff document with AI</a> for the transition.</p>'''+HOW+cta('how-to-write-a-resignation-letter-with-ai')+faqhtml(f)))

# 7
f=[("What should I say in a condolence message?","Acknowledge the loss, share a brief memory or what the person meant to you, and offer something specific if you can."),
("Is it okay to use AI for something so personal?","Many people use it only to find the first words, then rewrite in their own voice. The care in the message should be yours."),
("How long should it be?","A few sentences is enough. Sincerity matters more than length."),
("What should I avoid saying?","Avoid cliches like they are in a better place unless you know it fits, and avoid comparing losses.")]
G.append(dict(slug='how-to-write-a-condolence-message-with-ai',
 title='How to Write a Condolence Message with AI Help',
 desc='Find the right words for a condolence card or message: what to say, what to avoid, and gentle prompts to get started when words are hard.',
 lede='When someone is grieving, many people freeze because they are afraid of saying the wrong thing. AI can help you find a starting point, which you then change into your own words.',
 related=['write-through-grief-with-ai-support','write-a-thank-you-note-with-ai','how-to-use-ai-to-write-a-eulogy-or-toast'],
 faq=f,
 body='''<h2>A simple structure</h2>
<ol class="steps"><li><b>Acknowledge the loss.</b> I was so sorry to hear about...</li><li><b>Share a memory or quality.</b> One real detail beats a general phrase.</li><li><b>Offer something specific.</b> I will bring dinner Thursday, or I am here when you want to talk.</li></ol>
<h2>Try this prompt</h2>'''+prompt('Help me write a short condolence card to [name] whose [relationship] passed away. I remember [one real memory]. Keep it warm, sincere and under 80 words, without clichés.')+'''
<h2>Make it yours</h2>
<p>Read the draft aloud. Change any word that does not sound like you, and add the detail only you would know. That is what the person will remember.</p>
<h2>What to avoid</h2>
<ul class="loc"><li>Phrases that minimize the loss.</li><li>Asking for details of how they died.</li><li>Making it about yourself.</li></ul>'''+HOW+cta('how-to-write-a-condolence-message-with-ai')+faqhtml(f)))

# 8
f=[("Can I reliably tell if text was written by AI?","No. Even AI detectors make mistakes, so treat any single sign as a clue rather than proof."),
("What are common signs?","Very smooth, generic wording, no personal detail, repeated structure, and confident claims with no sources."),
("Are AI detectors accurate?","They are not reliable, and they can wrongly flag human writing. Do not use them as proof."),
("Why does it matter?","It helps you judge scam messages, fake reviews and misleading posts.")]
G.append(dict(slug='how-to-tell-if-text-was-written-by-ai',
 title='How to Tell If Text Was Written by AI: Clues and Limits',
 desc='Clues that a message, review or article may be AI-written, why detectors are unreliable, and better ways to judge whether something is trustworthy.',
 lede='People often want to know whether an email, review or article was written by a machine. There is no sure way to tell, but there are clues, and better questions to ask than who wrote it.',
 related=['how-to-spot-an-ai-scam-text','how-to-spot-fake-reviews-and-fake-news-with-ai-help','how-to-tell-if-a-photo-or-video-is-ai-made'],
 faq=f,
 body='''<h2>Common clues</h2>
<ul class="loc"><li><b>Smooth but empty.</b> Lots of words, few specifics.</li><li><b>No personal detail.</b> No real names, places or stories.</li><li><b>Same shape every time.</b> Neat lists and tidy conclusions.</li><li><b>Confident claims, no sources.</b></li><li><b>Odd mismatch.</b> A message that claims to be from a friend but does not sound like them.</li></ul>
<h2>Why detectors are not the answer</h2>
<p>AI detection tools make mistakes in both directions. They can flag real human writing, and they can miss AI text. Never treat a score as proof.</p>
<h2>Better questions to ask</h2>
<ol class="steps"><li><b>Can I verify the facts</b> in a trusted source?</li><li><b>Does it pressure me</b> to act quickly or send money?</li><li><b>Is the sender who they claim?</b> Contact them another way.</li><li><b>Does it have named sources</b> I can check?</li></ol>
<p>These matter more than who or what wrote it. For scam messages specifically, read <a href="/guides/how-to-spot-an-ai-scam-text/">how to spot an AI scam text</a>.</p>'''+HOW+cta('how-to-tell-if-text-was-written-by-ai')+faqhtml(f)))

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
