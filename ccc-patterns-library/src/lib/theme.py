"""Shared shell for static pages on cozycrochet.club.

Mirrors the live app: same fonts, colour tokens, sticky header with nav pills,
and the three-column footer, so a static page is indistinguishable from the
React pages around it.
"""
import html
import json

SITE = "https://cozycrochet.club"
APP_STORE = "https://apps.apple.com/app/id6804854860"
PLAY_STORE = "https://play.google.com/store/apps/details?id=club.cozycrochet.app"
LOGO = "https://kwevmydedqcemkxfffad.supabase.co/storage/v1/object/public/site-assets/1dc5e150-4f52-4b1a-ac0c-424950767f26/cozy-logo.png"


def esc(s):
    return html.escape(str(s), quote=True)


CSS = r"""
:root{--bg:#fcf2ec;--fg:#2d211a;--card:#fff;--muted:#f5e7df;--mfg:#6e5e52;--border:#eddbd1;--primary:#b8636f;--pfg:#fff8f0;--psoft:#f3cfd3;--accent:#f9dedc;--afg:#4a3328;--sage:#dbbcaa;--sfg:#4a3a31;--sec:#f5e7df}
*,*::before,*::after{box-sizing:border-box;border:0 solid var(--border);margin:0;padding:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{background:var(--bg);color:var(--fg);font-family:Inter,ui-sans-serif,system-ui,sans-serif;font-feature-settings:"cv11","ss01";-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;line-height:1.5;min-height:100vh;display:flex;flex-direction:column}
a{color:inherit;text-decoration:inherit}
img,svg{display:block;max-width:100%}
img{height:auto}
ol,ul{list-style:none}
table{border-collapse:collapse;width:100%}
button{font:inherit;color:inherit;background:none;cursor:pointer}
h1,h2,h3,h4,h5,h6{font-size:inherit;font-weight:inherit}
.fd{font-family:"Instrument Serif",Georgia,serif;font-weight:400}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
/* header */
.site-h{position:sticky;top:0;z-index:40;border-bottom:1px solid var(--border);background:rgba(252,242,236,.9);-webkit-backdrop-filter:blur(24px);backdrop-filter:blur(24px)}
.hd{margin:0 auto;display:flex;width:100%;max-width:1240px;flex-wrap:wrap;align-items:center;column-gap:16px;row-gap:4px;padding:max(.6rem,env(safe-area-inset-top)) 16px 8px}
.logo{display:flex;flex-shrink:0;align-items:center;gap:8px}
.logo img{height:40px;width:40px;object-fit:contain}
.logo .w{display:flex;flex-direction:column;line-height:1}
.logo .w1{font-family:"Instrument Serif",Georgia,serif;font-size:26px}
.logo .w2{margin-top:2px;font-size:9px;font-weight:500;letter-spacing:.26em;color:var(--mfg);text-transform:uppercase}
.nav{order:3;margin:0 -4px;display:flex;width:100%;align-items:center;gap:4px;overflow-x:auto;padding:0 4px;scrollbar-width:none}
.nav::-webkit-scrollbar{display:none}
.pill{display:flex;flex-shrink:0;align-items:center;gap:6px;border-radius:9999px;padding:8px 12px;font-size:13.5px;white-space:nowrap;color:var(--mfg);transition:background-color .15s,color .15s;-webkit-tap-highlight-color:transparent}
.pill:hover{background:var(--sec);color:var(--fg)}
.pill.on{background:var(--accent);font-weight:500;color:var(--afg)}
.pill.learn{font-weight:500;color:#fff;background:#CF6C7D}
.pill.learn:hover{background:#C4616F}
.hr{margin-left:auto;display:flex;align-items:center;gap:8px}
.getapp{display:none;align-items:center;gap:6px;border-radius:9999px;border:1px solid var(--border);background:var(--card);padding:8px 14px;font-size:13px;color:var(--mfg);transition:background-color .15s,color .15s}
.getapp:hover{background:var(--accent);color:var(--fg)}
.b-ghost{white-space:nowrap;border-radius:9999px;padding:8px 16px;font-size:13.5px;color:var(--mfg);transition:background-color .15s,color .15s}
.b-ghost:hover{background:var(--sec);color:var(--fg)}
.b-join{white-space:nowrap;border-radius:9999px;background:var(--primary);padding:8px 16px;font-size:13.5px;font-weight:500;color:var(--pfg);transition:opacity .15s}
.b-join:hover{opacity:.9}
@media(min-width:1024px){.hd{flex-wrap:nowrap;column-gap:32px}.nav{order:0;width:auto;flex:1}.hr{margin-left:0}}
@media(min-width:1280px){.getapp{display:flex}}
/* page */
main{width:100%;flex:1;padding-bottom:48px}
.wrap{margin:0 auto;width:100%;max-width:1240px}
@media(min-width:1024px){.wrap{padding:0 16px}}
.ph{padding:24px 16px 4px}
@media(min-width:1024px){.ph{padding-left:0;padding-right:0}}
.ph h1{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:34px;line-height:1.08;letter-spacing:-.01em}
.ph .intro{margin-top:10px;max-width:660px;font-size:14.5px;line-height:1.65;color:var(--mfg)}
.ph .intro a{color:var(--fg);text-decoration:underline;text-underline-offset:2px}
.crumb{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--mfg)}
.crumb:hover{color:var(--fg)}
.chips{display:flex;gap:6px;overflow-x:auto;padding:14px 16px 4px;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
@media(min-width:1024px){.chips{padding-left:0;padding-right:0;flex-wrap:wrap}}
.chip{flex-shrink:0;border-radius:9999px;border:1px solid var(--border);background:var(--card);padding:6px 14px;font-size:13px;white-space:nowrap;color:var(--mfg);transition:background-color .15s,color .15s}
.chip:hover{background:var(--sec);color:var(--fg)}
.chip.on{border-color:transparent;background:var(--accent);font-weight:500;color:var(--afg)}
.st{margin:0 0 12px;padding:0 4px;font-size:11px;font-weight:600;letter-spacing:.16em;color:var(--mfg);text-transform:uppercase}
.blk{margin-top:30px;padding:0 16px}
@media(min-width:1024px){.blk{padding:0}}
.grid{display:grid;grid-template-columns:1fr;gap:12px}
@media(min-width:640px){.grid{grid-template-columns:1fr 1fr}}
@media(min-width:1024px){.grid{grid-template-columns:1fr 1fr 1fr}}
.card{position:relative;overflow:hidden;border-radius:16px;border:1px solid var(--border);background:var(--card);transition:box-shadow .2s}
.card:hover{box-shadow:0 6px 20px rgba(184,99,111,.12)}
.card .im{aspect-ratio:16/9;width:100%;overflow:hidden;background:var(--sec)}
.card .im img,.card .im svg{height:100%;width:100%;object-fit:cover}
.cat .th img{height:100%;width:100%;object-fit:cover}
.card .bd{padding:12px 14px 14px}
.card .tt{font-size:14px;line-height:1.35;font-weight:500;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card .mt{margin-top:4px;font-size:12px;color:var(--mfg);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .ds{margin-top:6px;font-size:12.5px;line-height:1.5;color:var(--mfg);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card .badge{position:absolute;top:8px;right:8px;display:flex;height:28px;align-items:center;gap:4px;border-radius:9999px;background:rgba(252,242,236,.92);padding:0 11px;font-size:11.5px;font-weight:500;box-shadow:0 1px 2px rgba(0,0,0,.05)}
.card .by{position:relative;z-index:2}
.card .by a{text-decoration:underline;text-underline-offset:2px}
.card .cover{position:absolute;inset:0;z-index:1}
.tag{display:inline-block;border-radius:8px;padding:4px 10px;font-size:11px;font-weight:500;background:var(--sec);color:var(--mfg)}
.tag.pink{background:var(--accent);color:var(--afg)}
.tag.sage{background:rgba(219,188,170,.35);color:var(--sfg)}
/* article */
.art{margin:0 auto;width:100%;max-width:720px;padding:20px 16px 0}
.hero{margin-top:14px;overflow:hidden;border-radius:16px;border:1px solid var(--border);background:var(--sec)}
.hero svg,.hero img{width:100%;height:auto;aspect-ratio:16/9}
.kick{margin-top:22px;font-size:12px;letter-spacing:.025em;color:var(--mfg)}
.art h1{margin-top:4px;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:36px;line-height:1.05;letter-spacing:-.01em}
.art .by{margin-top:8px;font-size:13px;color:var(--mfg)}
.art .by a{color:var(--fg)}
.tags{margin-top:12px;display:flex;flex-wrap:wrap;gap:6px}
.lead{margin-top:18px}
.lead p,.prose p{font-size:15px;line-height:1.7}
.lead .dek{font-size:16.5px;line-height:1.6;color:var(--mfg)}
.si{margin:0 4px 12px;font-size:14.5px;line-height:1.65;color:var(--mfg)}
.sn{margin:-4px 4px 14px;font-size:13.5px;line-height:1.6;color:var(--mfg)}
.sn+.jump{margin:0 0 4px}
.lead p+p,.prose p+p{margin-top:12px}
.prose a,.lead a,.lines a,.faq a,.note a{color:var(--primary);text-decoration:underline;text-underline-offset:2px}
.facts{margin-top:22px;border-radius:10px;border:1px solid var(--border);background:var(--card)}
.facts .r{display:flex;gap:16px;padding:12px 16px}
.facts .r+.r{border-top:1px solid var(--border)}
.facts .k{width:104px;flex-shrink:0;font-size:12.5px;color:var(--mfg)}
.facts .v{min-width:0;flex:1;font-size:13px;line-height:1.55}
.jump{margin-top:16px;display:flex;flex-wrap:wrap;gap:6px}
.jump a{border-radius:9999px;border:1px solid var(--border);background:var(--card);padding:5px 12px;font-size:12.5px;color:var(--mfg)}
.jump a,.jump button{display:inline-flex;align-items:center;gap:5px}
.jump button{border-radius:9999px;border:1px solid var(--border);background:var(--card);padding:5px 12px;font-size:12.5px;color:var(--mfg)}
.jump a:hover,.jump button:hover{background:var(--sec);color:var(--fg)}
.sec{margin-top:34px;scroll-margin-top:90px}
.sec>.st{padding:0 4px}
.abbr{display:flex;flex-wrap:wrap;gap:6px 20px;font-size:13px;color:var(--mfg)}
.abbr b{font-weight:600;color:var(--fg)}
.lines{display:flex;flex-direction:column;gap:9px}
.lines li{font-size:14.5px;line-height:1.65}
.lines li b{font-weight:600}
.lines .cnt{color:var(--mfg);white-space:nowrap}
.notes li{position:relative;padding-left:16px}
.notes li::before{content:"";position:absolute;left:2px;top:.7em;width:5px;height:5px;border-radius:9999px;background:var(--psoft)}
.sub{margin:18px 4px 8px;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:22px;line-height:1.2}
.tbl{overflow-x:auto;border-radius:10px;border:1px solid var(--border);background:var(--card)}
.tbl table{font-size:13px;min-width:460px}
.tbl th{text-align:left;font-weight:500;font-size:12px;color:var(--mfg);background:#fff8f4;padding:10px 12px;border-bottom:1px solid var(--border);white-space:nowrap}
.tbl td{padding:10px 12px;border-top:1px solid var(--border);white-space:nowrap}
.tbl tr:first-child td{border-top:0}
@media(max-width:639px){.tbl:not(.wide) table{min-width:0}.tbl:not(.wide) th,.tbl:not(.wide) td{padding:9px 10px;white-space:normal}.tbl th{vertical-align:bottom}}
.note{margin-top:14px;border-radius:10px;background:var(--accent);padding:14px 16px;font-size:13.5px;line-height:1.6;color:var(--afg)}
.faq{border-radius:10px;border:1px solid var(--border);background:var(--card)}
.faq details+details{border-top:1px solid var(--border)}
.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px;padding:14px 16px;font-size:14px;font-weight:500}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--mfg);font-weight:400;font-size:18px;line-height:1}
.faq details[open] summary::after{content:"−"}
.faq .a{padding:0 16px 16px;font-size:14px;line-height:1.65;color:var(--mfg)}
.lounge{position:relative;margin-top:36px;overflow:hidden;border-radius:24px;border:3px solid #fff;padding:20px;box-shadow:0 8px 24px rgba(231,121,154,.18);background:linear-gradient(135deg,#FFE6EE 0%,#FFD3E1 100%)}
.lounge .in{display:flex;align-items:flex-start;gap:16px}
.lounge .ic{display:flex;height:48px;width:48px;flex-shrink:0;align-items:center;justify-content:center;border-radius:9999px;border:2px solid #FFD3E1;background:#fff}
.lounge .pl{display:inline-block;border-radius:9999px;background:#fff;padding:2px 10px;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.05em;color:#E7799A}
.lounge h2{margin-top:8px;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:24px;line-height:1.2;color:#6B2C44}
.lounge p{margin-top:4px;font-size:14.5px;line-height:1.55;color:#6B2C44}
.lounge .btns{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px}
.lounge .go{display:inline-flex;align-items:center;gap:8px;border-radius:9999px;background:#E7799A;padding:10px 20px;font-size:14px;font-weight:600;color:#fff}
.lounge .go:hover{background:#dc6a8c}
.lounge .go2{display:inline-flex;align-items:center;gap:8px;border-radius:9999px;background:rgba(255,255,255,.8);padding:10px 18px;font-size:14px;font-weight:500;color:#6B2C44}
.lounge .go2:hover{background:#fff}
.lounge small{display:block;margin-top:10px;font-size:12px;color:#8a4a62}
.cats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
@media(min-width:640px){.cats{grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}}
@media(min-width:1024px){.cats{grid-template-columns:repeat(4,minmax(0,1fr))}}
.cat{display:flex;align-items:center;gap:10px;min-width:0;border-radius:14px;border:1px solid var(--border);background:var(--card);padding:8px;transition:background-color .15s}
.cat:hover{background:#fff8f4}
.cat .th{height:44px;width:56px;flex-shrink:0;overflow:hidden;border-radius:9px;background:var(--sec)}
@media(min-width:640px){.cat{gap:12px;padding:10px}.cat .th{height:52px;width:72px}}
.cat .th svg,.cat .th img{height:100%;width:100%;object-fit:cover}
.cat .tx{min-width:0}
.cat .nm{display:block;font-size:14px;font-weight:500;line-height:1.25}
.cat .ct{display:block;margin-top:2px;font-size:12px;color:var(--mfg)}
.prose{max-width:720px}
.prose h2{margin-top:6px;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:26px;line-height:1.15}
.prose h3{margin-top:18px;font-size:15px;font-weight:600}
.prose h2+p,.prose h3+p{margin-top:8px}
.prose p+h2,.prose ul+h2,.prose .gt+h2{margin-top:28px}
.prose .gt{margin-top:14px}
.prose .gt+p{margin-top:12px}
.prose ul+p{margin-top:12px}
.prose ul{margin-top:10px;display:flex;flex-direction:column;gap:6px}
.prose ul li{position:relative;padding-left:16px;font-size:15px;line-height:1.65}
.prose ul li::before{content:"";position:absolute;left:2px;top:.72em;width:5px;height:5px;border-radius:9999px;background:var(--psoft)}
.more{margin-top:14px;display:inline-flex;align-items:center;gap:6px;border-radius:9999px;border:1px solid var(--border);background:var(--card);padding:8px 16px;font-size:13px;color:var(--mfg)}
.more:hover{background:var(--sec);color:var(--fg)}
/* footer */
.site-f{border-top:1px solid var(--border);background:rgba(255,255,255,.4)}
.fi{margin:0 auto;width:100%;max-width:1180px;padding:40px 16px}
.fr{display:flex;flex-direction:column;gap:32px}
@media(min-width:768px){.fr{flex-direction:row;align-items:flex-start;justify-content:space-between}}
.fl{max-width:320px}
.fl .logo img{height:32px;width:32px}
.fl .logo .w1{font-size:19px}
.fl p{margin-top:12px;font-size:13px;line-height:1.625;color:var(--mfg)}
.fc{display:grid;grid-template-columns:1fr 1fr;column-gap:40px;row-gap:24px;font-size:13px}
@media(min-width:640px){.fc{grid-template-columns:repeat(3,1fr)}}
.fc div{display:flex;flex-direction:column;gap:8px}
.fc span{font-size:11px;letter-spacing:.18em;color:var(--mfg);text-transform:uppercase}
.fc a{color:var(--mfg)}
.fc a:hover{color:var(--fg)}
.cp{margin-top:32px;font-size:12px;color:var(--mfg)}
@media print{.site-h,.site-f,.lounge,.jump,.rel{display:none}body{background:#fff}}
"""

ICONS = {
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><path d="M16 3.128a4 4 0 0 1 0 7.744"></path><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><circle cx="9" cy="7" r="4"></circle>',
    "grid": '<path d="M12 3v18"></path><path d="M3 12h18"></path><rect x="3" y="3" width="18" height="18" rx="2"></rect>',
    "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"></path><path d="M22 10v6"></path><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"></path>',
    "friend": '<path d="M2 21a8 8 0 0 1 13.292-6"></path><circle cx="10" cy="8" r="5"></circle><path d="M19 16v6"></path><path d="M22 19h-6"></path>',
    "folder": '<path d="M10.638 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H20a2 2 0 0 1 2 2v3.417"></path><path d="M14.62 18.8A2.25 2.25 0 1 1 18 15.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"></path>',
    "phone": '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"></rect><path d="M12 18h.01"></path>',
    "left": '<path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path>',
    "right": '<path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path>',
    "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"></path><circle cx="12" cy="13" r="3"></circle>',
    "out": '<path d="M15 3h6v6"></path><path d="M10 14 21 3"></path><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>',
    "play": '<polygon points="6 3 20 12 6 21 6 3"></polygon>',
    "print": '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"></path><rect x="6" y="14" width="12" height="8" rx="1"></rect>',
}


def icon(name, size=16, color="currentColor", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{c}>{ICONS[name]}</svg>')


def header(active="patterns"):
    def pill(href, ic, text, key):
        cls = "pill learn" if key == "learn" else ("pill on" if key == active else "pill")
        return f'<a class="{cls}" href="{href}">{icon(ic)}<span>{text}</span></a>'
    return (
        '<header class="site-h"><div class="hd">'
        f'<a aria-label="Cozy Crochet home" class="logo" href="/"><img src="{LOGO}" alt="" width="40" height="40">'
        '<span class="w"><span class="w1">Cozy</span><span class="w2">Crochet</span></span></a>'
        '<nav class="nav" aria-label="main">'
        + pill("/", "users", "community", "community")
        + pill("/free-crochet-patterns", "grid", "patterns", "patterns")
        + pill("/learn", "cap", "learn", "learn")
        + pill("/friends", "friend", "friends", "friends")
        + pill("/projects", "folder", "projects", "projects")
        + '</nav><div class="hr">'
        f'<a class="getapp" href="/get-the-app">{icon("phone", 14)} get the app</a>'
        '<a class="b-ghost" href="/auth">sign in</a><a class="b-join" href="/auth">join free</a>'
        '</div></div></header>'
    )


def footer():
    return (
        '<footer class="site-f"><div class="fi"><div class="fr"><div class="fl">'
        f'<a aria-label="Cozy Crochet home" class="logo" href="/"><img src="{LOGO}" alt="" width="32" height="32">'
        '<span class="w"><span class="w1">Cozy</span><span class="w2">Crochet</span></span></a>'
        '<p>a soft little world for crocheters; patterns, photos, events and people who get it.</p></div>'
        '<div class="fc">'
        '<div><span>the club</span><a href="/free-crochet-patterns">free patterns</a><a href="/free">pattern finder</a>'
        f'<a href="/community">community</a><a href="{APP_STORE}">app store</a><a href="{PLAY_STORE}">google play</a></div>'
        '<div><span>creators</span><a href="/creators">creator program</a><a href="/creators">apply to join</a></div>'
        '<div><span>the small print</span><a href="/legal/privacy">privacy policy</a><a href="/legal/terms">terms of service</a>'
        '<a href="/legal/guidelines">community guidelines</a><a href="mailto:hello@cozycrochet.club">contact us</a></div>'
        '</div></div><p class="cp">© 2026 Cozy Crochet ♡</p></div></footer>'
    )


def page(title, description, canonical, body, jsonld=None, og_image=None, og_type="website", active="patterns",
         extra_head="", og_size=(1200, 630)):
    ld = ""
    if jsonld:
        ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False, separators=(",", ":"))}</script>'
    ogi = ""
    if og_image:
        ogi = (f'<meta property="og:image" content="{esc(og_image)}"><meta property="og:image:width" content="{og_size[0]}">'
               f'<meta property="og:image:height" content="{og_size[1]}"><meta name="twitter:image" content="{esc(og_image)}">')
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        f'<title>{esc(title)}</title><meta name="description" content="{esc(description)}">'
        f'<link rel="canonical" href="{esc(canonical)}">'
        '<meta name="robots" content="index,follow,max-image-preview:large">'
        f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">'
        f'<meta property="og:type" content="{og_type}"><meta property="og:url" content="{esc(canonical)}">'
        '<meta property="og:site_name" content="Cozy Crochet Club"><meta name="twitter:card" content="summary_large_image">'
        f'{ogi}<meta name="theme-color" content="#fcf2ec"><link rel="icon" href="/favicon.png">'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Instrument+Serif:ital@0;1&amp;display=swap">'
        f'<style>{CSS}</style>{ld}{extra_head}</head><body>'
        f'{header(active)}<main><div class="wrap">{body}</div></main>{footer()}</body></html>'
    )


def lounge_cta(title, text, small=None, pill="in the app"):
    return (
        '<section class="lounge"><div class="in">'
        f'<div class="ic">{icon("camera", 22, "#E7799A")}</div><div style="min-width:0">'
        f'<span class="pl">{esc(pill)}</span><h2>{esc(title)}</h2><p>{text}</p>'
        f'<div class="btns"><a class="go" href="{APP_STORE}">{icon("phone", 15)} get it on iPhone</a>'
        f'<a class="go2" href="{PLAY_STORE}">android</a></div>'
        + (f'<small>{small}</small>' if small else "")
        + '</div></div></section>'
    )
