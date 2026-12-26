"""Inline the demo kit + an app into one index.html.
usage: python3 build.py <app_src_dir> <out_html>
app_src_dir has app.html (with /*KIT_CSS*/ /*APP_CSS*/ /*GEO_JS*/ /*KIT_JS*/ /*APP_JS*/ markers, and __I_name__ icon / __LOGO__ placeholders), app.css, app.js."""
import sys,os,re
kit=os.path.dirname(os.path.abspath(__file__))
src,out=sys.argv[1],sys.argv[2]
r=lambda p:open(p,encoding='utf-8').read()
h=r(os.path.join(src,'app.html'))
# icons: pull path data out of kit.js
kj=r(os.path.join(kit,'kit.js'))
icons=dict(re.findall(r"^\s*(\w+):'(<[^']*)'",kj,re.M))
h=re.sub(r'__I_(\w+)__',lambda m:f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{icons[m.group(1)]}</svg>',h)
logo=os.path.join(src,'logo.svg')
h=h.replace('__LOGO__',r(logo) if os.path.exists(logo) else f'<svg class="i" viewBox="0 0 24 24">{icons["layers"]}</svg>')
for k,v in {'KIT_CSS':r(os.path.join(kit,'kit.css')),'APP_CSS':r(os.path.join(src,'app.css')),'GEO_JS':r(os.path.join(kit,'geo','us-states.js')),'KIT_JS':kj,'APP_JS':r(os.path.join(src,'app.js'))}.items():
    h=h.replace('/*'+k+'*/',v.replace('</script','<\\/script'))
open(out,'w',encoding='utf-8').write(h);print(out,len(h))
