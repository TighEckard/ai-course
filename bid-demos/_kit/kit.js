/* Kalimba demo kit: small helpers for office-software demos (no dependencies). */
(function(){
const K=window.K={};
K.$=(s,r=document)=>r.querySelector(s);
K.$$=(s,r=document)=>[...r.querySelectorAll(s)];

/* ---- numbers / time ---- */
K.fmt=v=>{const a=Math.abs(v);if(a>=1e6)return(v/1e6).toFixed(a>=1e7?1:2).replace(/\.0+$/,'')+'M';if(a>=1e4)return Math.round(v/1e3)+'K';if(a>=1e3)return(v/1e3).toFixed(1).replace(/\.0$/,'')+'K';return Math.round(v).toLocaleString()};
K.int=v=>Math.round(v).toLocaleString();
K.pct=v=>Math.round(v*100)+'%';
K.rng=seed=>{let s=seed>>>0||1;return()=>{s^=s<<13;s>>>=0;s^=s>>17;s^=s<<5;s>>>=0;return s/4294967296}};
K.clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
K.lerp=(a,b,f)=>a+(b-a)*f;
K.ease=f=>f<.5?2*f*f:1-Math.pow(-2*f+2,2)/2;

/* ---- icons (stroke, 24 grid) ---- */
const I={
 truck:'<path d="M3 6h11v10H3z"/><path d="M14 9h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 box:'<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/>',
 meal:'<path d="M4 11h16v2a8 8 0 0 1-16 0z"/><path d="M8 4v4M12 3v5M16 4v4"/>',
 drop:'<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
 bed:'<path d="M3 18V8M21 18v-5a3 3 0 0 0-3-3H9v6"/><path d="M3 15h18"/><circle cx="6" cy="11.5" r="1.5"/>',
 bolt:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 alert:'<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
 check:'<path d="m4 12 5 5L20 6"/>',
 x:'<path d="M6 6l12 12M18 6 6 18"/>',
 live:'<circle cx="12" cy="12" r="3"/><path d="M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8M8.5 8.5a4.5 4.5 0 0 0 0 7M15.5 8.5a4.5 4.5 0 0 1 0 7"/>',
 list:'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/>',
 layers:'<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
 plug:'<path d="M9 2v5M15 2v5"/><path d="M6 7h12v4a6 6 0 0 1-12 0z"/><path d="M12 17v5"/>',
 users:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
 pen:'<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
 play:'<path d="M7 4v16l13-8z" fill="currentColor"/>',
 pause:'<path d="M7 4h3v16H7zM14 4h3v16h-3z" fill="currentColor"/>',
 search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 chev:'<path d="m9 6 6 6-6 6"/>',
 back:'<path d="m15 6-6 6 6 6"/>',
 storm:'<path d="M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0"/><path d="M12 4c-5 0-8 3-8 6 2-2 5-2 5-2M12 20c5 0 8-3 8-6-2 2-5 2-5 2"/>',
 pin:'<path d="M12 21s7-6.2 7-12A7 7 0 0 0 5 9c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 wh:'<path d="M3 21V9l9-6 9 6v12"/><path d="M7 21v-8h10v8M7 17h10"/>',
 shield:'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 sync:'<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 zap:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 split:'<path d="M6 3v6a6 6 0 0 0 6 6h0a6 6 0 0 1 6 6M18 3v6a6 6 0 0 1-6 6"/>',
 file:'<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h7M9 17h7"/>',
 sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 plus:'<path d="M12 5v14M5 12h14"/>',
 info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>'
};
K.icon=(n,cls='')=>`<svg class="i ${cls}" viewBox="0 0 24 24" aria-hidden="true">${I[n]||''}</svg>`;

/* ---- sparkline (svg string) ---- */
K.spark=(vals,color='var(--acc)',opt={})=>{
  const w=120,h=30,n=vals.length;if(n<2)return `<svg class="sp" viewBox="0 0 ${w} ${h}"></svg>`;
  const mx=opt.max??Math.max(...vals,1),mn=opt.min??0;
  const pts=vals.map((v,i)=>[i/(n-1)*w,h-2-((v-mn)/(mx-mn||1))*(h-6)]);
  const d=pts.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join('');
  const id='g'+Math.random().toString(36).slice(2,7);
  return `<svg class="sp" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${color}" stop-opacity=".35"/><stop offset="1" stop-color="${color}" stop-opacity="0"/></linearGradient></defs><path d="${d}L${w} ${h}L0 ${h}Z" fill="url(#${id})"/><path d="${d}" fill="none" stroke="${color}" stroke-width="1.7" vector-effect="non-scaling-stroke"/></svg>`;
};

/* ---- tabs / router ---- */
K.tabs=(onChange)=>{
  const btns=K.$$('.tabbar [data-tab]');
  const go=id=>{btns.forEach(b=>b.classList.toggle('on',b.dataset.tab===id));K.$$('.view').forEach(v=>v.classList.toggle('on',v.id==='v-'+id));onChange&&onChange(id)};
  btns.forEach(b=>b.addEventListener('click',()=>go(b.dataset.tab)));
  return go;
};
K.seg=(el,onChange)=>{el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;K.$$('button',el).forEach(x=>x.classList.toggle('on',x===b));onChange(b.dataset.v)})};

/* ---- sheet ---- */
let scrim,sheet;
K.sheet={
  open(title,body,opt={}){
    if(!scrim){scrim=document.createElement('div');scrim.className='scrim';document.body.appendChild(scrim);scrim.onclick=()=>K.sheet.close();
      sheet=document.createElement('div');sheet.className='sheet';document.body.appendChild(sheet);
      let y0=null;sheet.addEventListener('touchstart',e=>{if(e.target.closest('.grab,.sh-h'))y0=e.touches[0].clientY},{passive:true});
      sheet.addEventListener('touchmove',e=>{if(y0!=null){const dy=e.touches[0].clientY-y0;if(dy>0)sheet.style.transform=`translateY(${dy}px)`}},{passive:true});
      sheet.addEventListener('touchend',e=>{if(y0!=null){const dy=e.changedTouches[0].clientY-y0;sheet.style.transform='';if(dy>90)K.sheet.close();y0=null}});}
    sheet.innerHTML=`<div class="grab"></div><div class="sh-h"><div class="grow">${title}</div><button class="btn icon" data-close aria-label="Close">${K.icon('x')}</button></div><div class="sh-b">${body}</div>`;
    sheet.querySelector('[data-close]').onclick=()=>K.sheet.close();
    requestAnimationFrame(()=>{scrim.classList.add('on');sheet.classList.add('on')});
    K.sheet.el=sheet.querySelector('.sh-b');K.sheet.onclose=opt.onclose;return K.sheet.el;
  },
  body(html){if(K.sheet.el)K.sheet.el.innerHTML=html;return K.sheet.el},
  close(){if(!sheet)return;scrim.classList.remove('on');sheet.classList.remove('on');const f=K.sheet.onclose;K.sheet.onclose=null;K.sheet.el=null;f&&f()},
  isOpen(){return !!(sheet&&sheet.classList.contains('on'))}
};

/* ---- toast ---- */
let toastEl,toastT;
K.toast=(msg,icon='check')=>{if(!toastEl){toastEl=document.createElement('div');toastEl.className='toast';document.body.appendChild(toastEl)}
  toastEl.innerHTML=K.icon(icon)+'<span>'+msg+'</span>';toastEl.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>toastEl.classList.remove('on'),2600)};

/* ---- signature pad ---- */
K.sigpad=cv=>{const D=devicePixelRatio||1;const r=cv.getBoundingClientRect();cv.width=r.width*D;cv.height=r.height*D;const c=cv.getContext('2d');c.scale(D,D);
  c.lineWidth=2.4;c.lineCap='round';c.lineJoin='round';c.strokeStyle=getComputedStyle(document.documentElement).getPropertyValue('--ink').trim()||'#fff';
  let drawing=false,last=null,len=0;const pos=e=>{const b=cv.getBoundingClientRect();return[e.clientX-b.left,e.clientY-b.top]};
  cv.addEventListener('pointerdown',e=>{drawing=true;last=pos(e);cv.setPointerCapture(e.pointerId)});
  cv.addEventListener('pointermove',e=>{if(!drawing)return;const p=pos(e);c.beginPath();c.moveTo(...last);c.lineTo(...p);c.stroke();len+=Math.hypot(p[0]-last[0],p[1]-last[1]);last=p;cv.dispatchEvent(new Event('sig'))});
  cv.addEventListener('pointerup',()=>drawing=false);
  return{get len(){return len},clear(){c.clearRect(0,0,cv.width,cv.height);len=0},
    auto(){/* draws a sample cursive signature */const w=r.width,h=r.height;const R=Math.min(h*.16,16);c.beginPath();
      for(let i=0;i<=260;i++){const f=i/260,a=f*Math.PI*2*5.5,env=(f<.16?1.9:0.55+0.35*Math.sin(f*17))*(1-f*.3),x=w*.14+f*w*.62+R*.8*env*Math.sin(a),y=h*.52-R*env*(Math.cos(a)*1.1)+(f>.55?Math.sin(f*9)*R*.3:0);i?c.lineTo(x,y):c.moveTo(x,y)}c.stroke();
      c.beginPath();c.moveTo(w*.12,h*.78);c.bezierCurveTo(w*.35,h*.7,w*.6,h*.86,w*.86,h*.68);c.stroke();len=400;cv.dispatchEvent(new Event('sig'))}};
};

/* ---- geo: Albers USA (lower 48), matches us-atlas states-albers-10m (975x610) ---- */
const R=Math.PI/180,p1=29.5*R,p2=45.5*R,n=(Math.sin(p1)+Math.sin(p2))/2,C=Math.cos(p1)**2+2*n*Math.sin(p1);
const raw=(lon,lat)=>{const l=(lon+96)*R,f=lat*R,r=Math.sqrt(C-2*n*Math.sin(f))/n,t=n*l;return[r*Math.sin(t),Math.sqrt(C)/n-r*Math.cos(t)]};
const c0=raw(-96.6,38.7);
K.proj=(lon,lat)=>{const q=raw(lon,lat);return[487.5+1300*(q[0]-c0[0]),305-1300*(q[1]-c0[1])]};

/* ---- MapView: canvas map with pan / pinch / wheel zoom. draw(ctx, view) is called every frame. ---- */
K.MapView=class{
  constructor(cv,opt){this.cv=cv;this.opt=opt;this.k=1;this.x=0;this.y=0;this.target=null;this.paths=null;this.ptrs=new Map();
    const G=window.USGEO;this.states=G.states.map(s=>({...s,p:new Path2D(s.d)}));this.inner=new Path2D(G.inner);this.nation=new Path2D(G.nation);
    this.resize();addEventListener('resize',()=>this.resize());
    cv.addEventListener('pointerdown',e=>{this.ptrs.set(e.pointerId,[e.clientX,e.clientY]);cv.setPointerCapture(e.pointerId);this.target=null;this.moved=0});
    cv.addEventListener('pointermove',e=>{if(!this.ptrs.has(e.pointerId))return;const prev=[...this.ptrs.values()];const old=this.ptrs.get(e.pointerId);this.ptrs.set(e.pointerId,[e.clientX,e.clientY]);
      if(this.ptrs.size===1){this.x+=e.clientX-old[0];this.y+=e.clientY-old[1];this.moved+=Math.abs(e.clientX-old[0])+Math.abs(e.clientY-old[1])}
      else if(this.ptrs.size===2){const now=[...this.ptrs.values()];const d0=Math.hypot(prev[0][0]-prev[1][0],prev[0][1]-prev[1][1]),d1=Math.hypot(now[0][0]-now[1][0],now[0][1]-now[1][1]);const b=cv.getBoundingClientRect();const cx=(now[0][0]+now[1][0])/2-b.left,cy=(now[0][1]+now[1][1])/2-b.top;this.zoomAt(cx,cy,d1/(d0||1));this.moved+=99}});
    const up=e=>{const was=this.ptrs.size===1&&this.moved<6;this.ptrs.delete(e.pointerId);if(was&&opt.onTap){const b=cv.getBoundingClientRect();opt.onTap(e.clientX-b.left,e.clientY-b.top)}};
    cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',e=>this.ptrs.delete(e.pointerId));
    cv.addEventListener('wheel',e=>{e.preventDefault();const b=cv.getBoundingClientRect();this.zoomAt(e.clientX-b.left,e.clientY-b.top,Math.exp(-e.deltaY*0.0015));this.target=null},{passive:false});
  }
  resize(){const b=this.cv.getBoundingClientRect();this.w=b.width;this.h=b.height;const D=this.D=Math.min(devicePixelRatio||1,2.5);this.cv.width=b.width*D;this.cv.height=b.height*D;if(this.box)this.fit(this.box,true)}
  zoomAt(cx,cy,f){const k2=K.clamp(this.k*f,this.minK||0.5,(this.minK||1)*14);f=k2/this.k;this.x=cx-(cx-this.x)*f;this.y=cy-(cy-this.y)*f;this.k=k2}
  /* fit a box [x0,y0,x1,y1] in map units */
  fit(box,instant){this.box=box;const pad=this.opt.pad||[20,20,20,20];const W=this.w-pad[1]-pad[3],H=this.h-pad[0]-pad[2];const k=Math.min(W/(box[2]-box[0]),H/(box[3]-box[1]));
    const t={k,x:pad[3]+(W-(box[2]-box[0])*k)/2-box[0]*k,y:pad[0]+(H-(box[3]-box[1])*k)/2-box[1]*k};this.minK=k*0.6;
    if(instant){Object.assign(this,t);this.target=null}else this.target=t}
  toScreen(p){return[this.x+p[0]*this.k,this.y+p[1]*this.k]}
  frame(){const c=this.cv.getContext('2d');if(this.target){const t=this.target,f=0.14;this.k+=(t.k-this.k)*f;this.x+=(t.x-this.x)*f;this.y+=(t.y-this.y)*f;if(Math.abs(t.k-this.k)<1e-3*t.k&&Math.abs(t.x-this.x)<.3)this.target=null}
    c.setTransform(this.D,0,0,this.D,0,0);c.clearRect(0,0,this.w,this.h);
    c.save();c.translate(this.x,this.y);c.scale(this.k,this.k);
    const o=this.opt;c.fillStyle=o.land||'#141e2b';c.fill(this.nation);
    if(o.stateFill)for(const s of this.states){const f=o.stateFill(s);if(f){c.fillStyle=f;c.fill(s.p)}}
    c.lineWidth=0.7/this.k;c.strokeStyle=o.border||'rgba(140,170,210,.18)';c.stroke(this.inner);
    c.lineWidth=1.1/this.k;c.strokeStyle=o.coast||'rgba(140,170,210,.32)';c.stroke(this.nation);
    o.drawMap&&o.drawMap(c,this);c.restore();o.draw&&o.draw(c,this)}
};
})();
