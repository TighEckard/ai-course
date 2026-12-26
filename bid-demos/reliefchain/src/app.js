/* ReliefChain demo: disaster logistics console. All data is fictional sample data. */
(function(){
const {$,$$,fmt,int,icon}=K;
const T0=-48,T1=96;
const COM=[{n:'Meals',u:'meals',unit:21600,ic:'meal',col:'#ffb547'},{n:'Water',u:'L',unit:18000,ic:'drop',col:'#4fc3ff'},{n:'Cots',u:'cots',unit:1200,ic:'bed',col:'#a98bff'},{n:'Generator kits',u:'kits',unit:2,ic:'bolt',col:'#2fd08a'}];
const P=K.proj;
const site=(id,n,st,lat,lon,type)=>{const p=P(lon,lat);return{id,n,st,lat,lon,type,x:p[0],y:p[1]}};
const DCS=[site('ATL','Atlanta DC','GA',33.65,-84.42,'dc'),site('FTW','Fort Worth DC','TX',32.75,-97.33,'dc'),site('FRD','Frederick DC','MD',39.41,-77.41,'dc')];
const SBS=[site('AEX','Alexandria staging base','LA',31.31,-92.45,'sb'),site('HBG','Hattiesburg staging base','MS',31.33,-89.29,'sb'),site('MGM','Montgomery staging base','AL',32.37,-86.30,'sb')];
const PODS=[site('NOLA','New Orleans POD','LA',29.95,-90.07,'pod'),site('HUM','Houma POD','LA',29.60,-90.72,'pod'),site('BTR','Baton Rouge POD','LA',30.45,-91.15,'pod'),site('SLI','Slidell POD','LA',30.28,-89.78,'pod'),site('GPT','Gulfport POD','MS',30.37,-89.09,'pod'),site('PAS','Pascagoula POD','MS',30.37,-88.56,'pod'),site('MOB','Mobile POD','AL',30.69,-88.04,'pod')];
const VEND=site('MEM','Delta Meals Co. yard (vendor)','TN',35.10,-89.95,'vendor');
const ALL=[...DCS,...SBS,...PODS,VEND];
const SITE=Object.fromEntries(ALL.map(s=>[s.id,s]));
const STATE_NAME={LA:'Louisiana',MS:'Mississippi',AL:'Alabama'};
const km=(a,b)=>{const r=Math.PI/180,dl=(b.lat-a.lat)*r,dn=(b.lon-a.lon)*r,h=Math.sin(dl/2)**2+Math.cos(a.lat*r)*Math.cos(b.lat*r)*Math.sin(dn/2)**2;return 2*6371*Math.asin(Math.sqrt(h))*1.22};
const driveH=(a,b)=>km(a,b)/82+0.4;
const mi=k=>Math.round(k*0.621);
// storm track (fictional)
const TRACK=[[-60,23.4,-86.4],[-48,24.6,-87.2],[-36,25.9,-88.3],[-24,27.2,-89.3],[-12,28.5,-90.0],[0,29.5,-90.5],[12,31.2,-90.3],[24,32.9,-89.5],[36,34.6,-88.1],[48,36.3,-86.4],[60,38.0,-84.3]];
const CAT=t=>t<-30?'Category 3':t<2?'Category 4':t<14?'Category 2':t<30?'Tropical storm':'Remnant low';
function stormAt(t){for(let i=0;i<TRACK.length-1;i++){const a=TRACK[i],b=TRACK[i+1];if(t>=a[0]&&t<=b[0]){const f=(t-a[0])/(b[0]-a[0]);return[a[2]+(b[2]-a[2])*f,a[1]+(b[1]-a[1])*f]}}return null}

/* ---------------- scenario generation (fixed seed, so the time slider can go both ways) --------------- */
const rnd=K.rng(20261226);const rr=(a,b)=>a+rnd()*(b-a);const ri=(a,b)=>Math.floor(rr(a,b+1));
const INV0={ATL:[62,110,26,50],FTW:[44,60,18,14],FRD:[52,72,22,36]}; // truckloads (gens in kits)
const inv0={};for(const d of DCS)inv0[d.id]=INV0[d.id].map((v,c)=>c===3?v:v*COM[c].unit);
const avail={};for(const d of DCS)avail[d.id]=inv0[d.id].slice();
const ORD=[],TRK=[],ALERTS=[];let oseq=1040,tseq=4400,mseq={LA:28,MS:11,AL:7};
const CARR=['Gulf Freight','Ridgeline Transport','Bayou Carriers','Summit Logistics','Pinecrest Trucking'];
function addAlert(t,kind,msg,extra={}){ALERTS.push({t,kind,msg,...extra})}
function mkTrucks(o,from,qty,t0,delayFn){const unit=COM[o.c].unit,n=Math.ceil(qty/unit),h=driveH(from,o.to);
  for(let k=0;k<n;k++){const q=Math.min(unit,qty-k*unit);const dep=t0+1.4+k*0.32+rnd()*0.2;let dur=h*(0.92+rnd()*0.16);const delay=delayFn?delayFn(k):0;
    const tr={id:'TRK-'+(tseq++),o,from,to:o.to,c:o.c,q,dep,dur:dur+delay,delay,carrier:CARR[ri(0,4)],bend:rr(-0.22,0.22)};tr.arr=tr.dep+tr.dur;TRK.push(tr);o.trucks.push(tr)}}
function newOrder(kind,to,c,qty,t,due,tmpl){const st=to.st;const o={id:'ORD-'+(oseq++),kind,to,c,qty,created:t,due:t+due,trucks:[],cands:[],tmpl,mission:(STATE_NAME[st]?st+'-'+String(++mseq[st]).padStart(4,'0'):null),src:[]};ORD.push(o);return o}
function sourceFromDCs(o,delayFn){const cands=DCS.map(d=>({d,km:km(d,o.to),h:driveH(d,o.to),av:avail[d.id][o.c]})).sort((a,b)=>a.km-b.km);
  o.cands=cands.map(x=>({id:x.d.id,n:x.d.n,mi:mi(x.km),h:x.h,av:x.av}));
  let pick=cands.find(x=>x.av>=o.qty);
  if(pick){o.src=[{d:pick.d,q:o.qty}];avail[pick.d.id][o.c]-=o.qty;o.pick=pick.d.id;
    const near=cands[0];if(near.d!==pick.d){o.why=`${near.d.n} is closer but has ${fmtQ(o.c,near.av)} available. ${pick.d.n} can fill the whole order in one shipment.`;addAlert(o.created+0.2,'acc',`${o.id}: ${pick.d.n} chosen for ${fmtQ(o.c,o.qty)} to ${o.to.n}; ${near.d.n} did not have enough.`,{oid:o.id})}
    else o.why=`Closest center with enough on hand. ${mi(pick.km)} mi, about ${Math.round(pick.h)} h by road.`;
    mkTrucks(o,pick.d,o.qty,o.created+0.2,delayFn)}
  else{let left=o.qty;for(const x of cands){if(left<=0)break;const q=Math.min(left,Math.floor(x.av*0.75/COM[o.c].unit)*COM[o.c].unit);if(q<=0)continue;o.src.push({d:x.d,q});avail[x.d.id][o.c]-=q;left-=q;mkTrucks(o,x.d,q,o.created+0.3,delayFn)}
    o.split=true;o.pick=o.src.map(s=>s.d.id).join(' + ');o.why=`No single center had ${fmtQ(o.c,o.qty)}. Split across ${o.src.map(s=>s.d.n+' ('+fmtQ(o.c,s.q)+')').join(' and ')}.`;
    addAlert(o.created+0.3,'warn',`${o.id}: split across ${o.src.length} centers. No single center could fill ${fmtQ(o.c,o.qty)}.`,{oid:o.id})}}
function fmtQ(c,q){return c===3?`${int(q)} generator kits`:`${fmt(q)} ${COM[c].u==='L'?'liters of water':COM[c].u}`}

// Phase A: declaration and pre-landfall staging
addAlert(-48,'bad','Emergency declaration for Louisiana, Mississippi and Alabama. Pre-landfall staging orders created from templates.');
addAlert(-47.6,'acc','WebEOC: 12 resource requests received from 3 states and matched to the "Pre-landfall staging" template.');
const STG=[{sb:'AEX',l:[9,12,4,8]},{sb:'HBG',l:[10,13,5,10]},{sb:'MGM',l:[6,8,3,6]}];
const SW=[-47.4,-40,-34,-28,-22,-16,-10].map(t=>[t,0.2]);
for(const [tw,fr] of SW){let ta=tw;if(tw>-47)addAlert(tw,'acc',`Pre-landfall wave ${SW.findIndex(x=>x[0]===tw)+1}: staging orders released to distribution centers.`);
 for(const s of STG)for(let c=0;c<4;c++){if(c>=2&&tw>-25)continue;const L=Math.max(1,Math.round(s.l[c]*fr*(c>=2?1.6:1)));const qty=c===3?L:L*COM[c].unit;const o=newOrder('stage',SITE[s.sb],c,qty,ta,tw<-30?26:20,'Pre-landfall staging');ta+=0.15;sourceFromDCs(o)}}
// Phase B: replenishment waves DC -> staging
const WAVES=[6,14,22,30,38,46,54,62,70,78].map((t,i)=>({t,l:{AEX:[3,4],HBG:[4,4],MGM:[2,3-(i%2)]}}));
for(const w of WAVES){addAlert(w.t,'acc',`Replenishment cycle: ${Object.keys(w.l).length*2} orders to staging bases, sized from the burn-rate forecast.`);let tw=w.t;for(const sb in w.l)for(let c=0;c<2;c++){const o=newOrder('replen',SITE[sb],c,w.l[sb][c]*COM[c].unit,tw,22,'Burn-rate replenishment');tw+=0.12;sourceFromDCs(o)}}
{const c=3,to=SITE.AEX,t=26;const mx=Math.max(...DCS.map(d=>avail[d.id][c]));const o=newOrder('replen',to,c,mx+6+(mx%2),t,30,'Critical facilities power');o.note='Backup power for hospitals and water plants';sourceFromDCs(o);addAlert(t-0.1,'acc',`Louisiana requested ${mx+6+(mx%2)} generator kits for hospitals and water plants (WebEOC ${o.mission}).`,{oid:o.id})}
// Phase C: points of distribution open after the winds pass; shuttle trucks from nearest staging base
const COAST=new Set(['NOLA','SLI','HUM']);
addAlert(-4,'warn','Convoys hold at staging bases while hurricane-force winds cross the coast. Dispatch resumes when roads are cleared.');
addAlert(7,'ok','Winds below 40 mph at the coast. 7 points of distribution cleared to open.');
addAlert(8.6,'bad','I-10 closed near Slidell (debris). Shuttles to New Orleans, Slidell and Houma rerouted via I-12 / US-90.',{});
for(let w=0;w<14;w++){const tw0=7+w*6;for(const p of PODS){const sb=SBS.slice().sort((a,b)=>km(a,p)-km(b,p))[0];for(let c=0;c<4;c++){if(c===2&&w>3)continue;if(c===3&&(w%2===1||w>5))continue;
  const loads=c===0?ri(1,2):c===1?ri(1,3):1;const qty=c===3?2:loads*COM[c].unit;const o=newOrder('pod',p,c,qty,tw0+rnd()*1.5,9,'Point of distribution daily');o.from=sb;o.src=[{d:sb,q:qty}];o.pick=sb.id;o.why=`Nearest staging base to ${p.n}: ${mi(km(sb,p))} mi.`;
  o.cands=SBS.map(s=>({id:s.id,n:s.n,mi:mi(km(s,p)),h:driveH(s,p),av:null})).sort((a,b)=>a.mi-b.mi);
  const dl=(COAST.has(p.id)&&w<4)?(k=>rnd()<.7?rr(3.5,6):rr(.3,1.2)):(k=>rnd()<.05?rr(1,3):0);mkTrucks(o,sb,qty,o.created+0.1,dl)}}}
// late projections become alerts at departure time
ORD.forEach(o=>{o.lastArr=Math.max(...o.trucks.map(t=>t.arr));o.firstDep=Math.min(...o.trucks.map(t=>t.dep));o.late=o.lastArr>o.due;
  const lt=o.trucks.filter(t=>t.arr>o.due);if(lt.length){const t0=Math.min(...lt.map(t=>t.dep))+0.4;o.lateAt=t0;addAlert(t0,'bad',`${o.id}: ${lt.length} truck${lt.length>1?'s':''} projected late to ${o.to.n} (${COM[o.c].n.toLowerCase()}). Carrier and state notified.`,{oid:o.id,attn:true,until:o.lastArr})}
  o.autoPod=o.lastArr+(o.to.id==='NOLA'?3:1.2+rnd()*0.8)});
// reorder point: find when Atlanta meals drop below 35%
(function(){const evs=TRK.filter(t=>t.from.id==='ATL'&&t.c===0).sort((a,b)=>a.dep-b.dep);let v=inv0.ATL[0];for(const t of evs){v-=t.q;if(v<inv0.ATL[0]*0.38){REORDER_T=t.dep;break}}})();
var REORDER_T;if(REORDER_T==null)REORDER_T=40;
addAlert(REORDER_T,'warn','Atlanta DC meals fell below the reorder point. Replenishment order PO-7781 sent to contract vendor Delta Meals Co.',{po:true,attn:true});
const STATE={signed:{},podInfo:{},asn:{},extraTrucks:[],extraAlerts:[],pos:[{id:'PO-7781',t:REORDER_T,vendor:'Delta Meals Co.',dc:'ATL',c:0,loads:18}]};

/* ---------------- derived state at time t ---------------- */
const allTrucks=()=>TRK.concat(STATE.extraTrucks);
function podTime(o){return STATE.signed[o.id]??o.autoPod}
function ordStatus(o,t){
  if(t<o.created)return null;
  const dep=o.trucks.filter(x=>x.dep<=t).length,arr=o.trucks.filter(x=>x.arr<=t).length,n=o.trucks.length;
  const pt=podTime(o);
  if(arr===n){if(pt!=null&&pt<=t)return{k:'pod',l:'POD signed',p:'ok',f:1};return{k:'arrived',l:'Awaiting signature',p:'vio',f:1}}
  const lateNow=o.lateAt!=null&&t>=o.lateAt;
  if(dep===0)return{k:t<o.created+0.3?'new':'loading',l:t<o.created+0.3?'Sourcing':'Loading',p:'acc',f:0.05,late:lateNow};
  return{k:'moving',l:lateNow?'Running late':'In transit',p:lateNow?'bad':'acc',f:0.1+0.9*(arr/n),late:lateNow,arr,dep,n}}
function invAt(dcId,t){const on=inv0[dcId].slice(),al=[0,0,0,0],tr=[0,0,0,0];
  for(const x of allTrucks()){if(x.from.id===dcId){if(x.dep<=t){on[x.c]-=x.q;if(x.arr>t)tr[x.c]+=x.q}else if(x.o.created<=t)al[x.c]+=x.q}
    if(x.to.id===dcId&&x.arr<=t)on[x.c]+=x.q}
  return{on,al,tr}}
const USERS=t=>{const b=60;if(t<-48)return b;if(t<0)return b+200*K.ease((t+48)/48);if(t<14)return 260+380*K.ease(t/14);if(t<40)return 640-((t-14)/26)*40;return Math.max(330,600-(t-40)*4.5)};
let TXK=1;
function txIn24(t){let n=0;for(const x of allTrucks()){if(x.dep>t-24&&x.dep<=t)n++;if(x.arr>t-24&&x.arr<=t)n+=2}for(const o of ORD){if(o.created>t-24&&o.created<=t)n+=3;const p=podTime(o);if(p!=null&&p>t-24&&p<=t)n+=2}return n*TXK}
(function(){let mx=0;for(let t=T0;t<=T1;t+=2)mx=Math.max(mx,txIn24(t));TXK=6800/mx})();
function kpis(t){let moving=0,arrived=0,late=0;const meals=[0],water=[0];
  for(const x of allTrucks()){if(x.dep<=t&&x.arr>t){moving++;if(x.arr>x.o.due&&x.o.lateAt!=null&&t>=x.o.lateAt)late++}
    if(x.arr<=t&&x.to.type!=='dc'&&x.o.kind==='pod'){if(x.c===0)meals[0]+=x.q;if(x.c===1)water[0]+=x.q}}
  let open=0,done=0,ontime=0,attn=0,await_=0;
  for(const o of ORD){const s=ordStatus(o,t);if(!s)continue;if(s.k==='pod'){done++;if(o.lastArr<=o.due)ontime++}else{open++;if(s.late)attn++;if(s.k==='arrived')await_++}}
  return{moving,late,open,done,ontime:done?ontime/done:1,attn,await:await_,meals:meals[0],water:water[0],users:USERS(t),tx:txIn24(t)}}
let HIST=null;function buildHist(){HIST=[];for(let t=T0;t<=T1;t+=2)HIST.push({t,...kpis(t)})}

/* ---------------- map ---------------- */
let now=-30,playing=false,speed=2,lastTs=0,selTruck=null;
const mv=new K.MapView($('#map'),{pad:[70,16,46,16],land:'#121c29',
  stateFill:s=>({Louisiana:1,Mississippi:1,Alabama:1}[s.n]&&now>=-48)?'rgba(255,93,108,.07)':null,
  onTap:(x,y)=>mapTap(x,y),draw:drawOverlay});
function defaultBox(){const w=mv.w;const pts=(w<700?[[-97.4,24.9],[-84.2,34.4]]:[[-98,26.2],[-77.2,39.8]]).map(p=>P(...p));return[pts[0][0],pts[1][1],pts[1][0],pts[0][1]]}
mv.fit(defaultBox(),true);
$('#fit').onclick=()=>mv.fit(defaultBox());
function bez(tr,f){const a=tr.from,b=tr.to,mx=(a.x+b.x)/2,my=(a.y+b.y)/2,dx=b.x-a.x,dy=b.y-a.y,cx=mx-dy*tr.bend,cy=my+dx*tr.bend,u=1-f;return[u*u*a.x+2*u*f*cx+f*f*b.x,u*u*a.y+2*u*f*cy+f*f*b.y]}
function drawOverlay(c,v){const k=v.k,S=p=>v.toScreen(p);const t=now;
  // storm
  const sp=stormAt(t);
  c.save();
  // track: past solid, forecast cone
  const past=[],fut=[];for(let tt=T0-12;tt<=60;tt+=2){const q=stormAt(tt);if(!q)continue;const s=S(P(q[0],q[1]));(tt<=t?past:fut).push([s[0],s[1],tt])}
  if(sp&&fut.length>1){const cur=S(P(sp[0],sp[1]));const L=[],R=[];const pts=[[cur[0],cur[1],t],...fut.filter(p=>p[2]<=t+48)];
    for(let i=0;i<pts.length;i++){const p=pts[i],q=pts[Math.min(i+1,pts.length-1)],o=pts[Math.max(i-1,0)];const dx=q[0]-o[0],dy=q[1]-o[1],l=Math.hypot(dx,dy)||1;const r=(4+(p[2]-t)*0.55)*k*0.9;L.push([p[0]-dy/l*r,p[1]+dx/l*r]);R.push([p[0]+dy/l*r,p[1]-dx/l*r])}
    c.beginPath();L.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));R.reverse().forEach(p=>c.lineTo(...p));c.closePath();c.fillStyle='rgba(255,255,255,.06)';c.fill();c.strokeStyle='rgba(255,255,255,.18)';c.setLineDash([4,4]);c.lineWidth=1;c.stroke();c.setLineDash([]);
    c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle='rgba(255,255,255,.35)';c.setLineDash([2,5]);c.stroke();c.setLineDash([])}
  if(past.length>1){c.beginPath();past.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(sp){const cur=S(P(sp[0],sp[1]));c.lineTo(...cur)}c.strokeStyle='rgba(255,93,108,.55)';c.lineWidth=2;c.stroke()}
  if(sp&&t<54){const s=S(P(sp[0],sp[1]));const fade=t>36?1-(t-36)/18:1;const rad=Math.max(18,9*k)*(t<14?1.35:1);
    const g=c.createRadialGradient(s[0],s[1],0,s[0],s[1],rad*2.4);g.addColorStop(0,`rgba(255,93,108,${.42*fade})`);g.addColorStop(.45,`rgba(255,93,108,${.14*fade})`);g.addColorStop(1,'rgba(255,93,108,0)');c.fillStyle=g;c.beginPath();c.arc(s[0],s[1],rad*2.4,0,7);c.fill();
    c.save();c.translate(s[0],s[1]);c.rotate(-performance.now()/700);c.strokeStyle=`rgba(255,220,225,${.85*fade})`;c.lineWidth=2.2;c.lineCap='round';
    for(let a=0;a<2;a++){c.rotate(Math.PI);c.beginPath();for(let i=0;i<=20;i++){const f=i/20,r=3+f*rad*0.75,an=f*2.6;i?c.lineTo(Math.cos(an)*r,Math.sin(an)*r):c.moveTo(Math.cos(an)*r,Math.sin(an)*r)}c.stroke()}
    c.fillStyle='#fff';c.beginPath();c.arc(0,0,3,0,7);c.fill();c.restore()}
  // lanes (active)
  const trs=allTrucks();const lanes=new Map();
  for(const x of trs){if(x.dep<=t&&x.arr>t){const key=x.from.id+'>'+x.to.id;if(!lanes.has(key))lanes.set(key,x)}}
  c.lineWidth=1.2;for(const x of lanes.values()){c.beginPath();for(let i=0;i<=24;i++){const s=S(bez({...x,bend:0.12},i/24));i?c.lineTo(...s):c.moveTo(...s)}c.strokeStyle='rgba(124,196,255,.16)';c.stroke()}
  // sites
  const lab=(s,txt,dx,dy,col,bold)=>{c.font=`${bold?650:550} ${bold?11.5:10.5}px -apple-system,BlinkMacSystemFont,Inter,sans-serif`;if(s[0]+dx+c.measureText(txt).width>v.w-6)dx=-dx-c.measureText(txt).width;c.lineWidth=3;c.strokeStyle='rgba(8,12,18,.85)';c.strokeText(txt,s[0]+dx,s[1]+dy);c.fillStyle=col;c.fillText(txt,s[0]+dx,s[1]+dy)};
  const showPodLabels=k>2.2;
  for(const p of PODS){const s=S([p.x,p.y]);const open=t>=7;c.beginPath();c.arc(s[0],s[1],4.2,0,7);c.fillStyle=open?'#0b1119':'#0b1119';c.fill();c.lineWidth=2;c.strokeStyle=open?'#2fd08a':'#5b6b80';c.stroke();
    if(showPodLabels||p.id==='NOLA')lab(s,p.n.replace(' POD',''),7,4,'rgba(220,230,240,.85)')}
  for(const b of SBS){const s=S([b.x,b.y]);c.save();c.translate(s[0],s[1]);c.rotate(Math.PI/4);c.fillStyle='#a98bff';c.fillRect(-5,-5,10,10);c.restore();const nm=b.n.replace(' staging base','');if(b.id==='AEX'){c.font='550 10.5px -apple-system,BlinkMacSystemFont,Inter,sans-serif';lab(s,nm,-9-c.measureText(nm).width,4,'#d9ccff')}else lab(s,nm,9,4,'#d9ccff')}
  for(const d of DCS){const s=S([d.x,d.y]);c.fillStyle='rgba(76,157,255,.18)';c.beginPath();c.arc(s[0],s[1],13,0,7);c.fill();c.fillStyle='#4c9dff';c.beginPath();c.roundRect(s[0]-6.5,s[1]-6.5,13,13,3);c.fill();c.fillStyle='#04101f';c.fillRect(s[0]-2.5,s[1]-2.5,5,5);lab(s,d.n,11,4,'#cfe4ff',true)}
  {const s=S([VEND.x,VEND.y]);c.fillStyle='#ffb547';c.beginPath();c.arc(s[0],s[1],4,0,7);c.fill();if(k>1.6||STATE.extraTrucks.length)lab(s,'Vendor yard',7,4,'#ffd89b')}
  // trucks
  for(const x of trs){if(!(x.dep<=t&&x.arr>t))continue;const f=(t-x.dep)/x.dur;const isLate=x.o.lateAt!=null&&t>=x.o.lateAt&&x.arr>x.o.due;
    const col=COM[x.c].col;const tail=Math.min(f,0.07);
    c.beginPath();for(let i=0;i<=6;i++){const s=S(bez(x,f-tail+tail*i/6));i?c.lineTo(...s):c.moveTo(...s)}c.strokeStyle=col+'55';c.lineWidth=2;c.stroke();
    const s=S(bez(x,f));x._s=s;
    if(isLate){c.beginPath();c.arc(s[0],s[1],6.5,0,7);c.strokeStyle='rgba(255,93,108,.9)';c.lineWidth=1.6;c.stroke()}
    c.beginPath();c.arc(s[0],s[1],selTruck===x?5:3,0,7);c.fillStyle=col;c.fill();
    if(selTruck===x){c.beginPath();c.arc(s[0],s[1],10,0,7);c.strokeStyle='#fff';c.lineWidth=1.5;c.stroke()}}
  c.restore()}
function mapTap(x,y){let best=null,bd=22;
  for(const tr of allTrucks()){if(tr._s&&tr.dep<=now&&tr.arr>now){const d=Math.hypot(tr._s[0]-x,tr._s[1]-y);if(d<bd){bd=d;best={tr}}}}
  for(const s of ALL){const p=mv.toScreen([s.x,s.y]);const d=Math.hypot(p[0]-x,p[1]-y);if(d<bd*0.9){bd=d;best={s}}}
  if(!best)return;if(best.tr){selTruck=best.tr;openTruck(best.tr)}else openSite(best.s)}
$('#mlegend').innerHTML=`<span><i class="sq" style="background:#4c9dff"></i>Warehouse</span><span><i class="dm" style="background:#a98bff"></i>Staging base</span><span><i style="border:2px solid #2fd08a;width:9px;height:9px"></i>Distribution point</span>`+'<br class="lgbr">'+COM.map(c=>`<span><i style="background:${c.col}"></i>${c.n.replace(' kits','s')}</span>`).join('');

/* ---------------- time controls ---------------- */
const tl=$('#tl');
function clockLabel(t){const base=Date.UTC(2027,8,15,2);const d=new Date(base+t*3600e3);const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getUTCDay()];return `${wd} ${String(d.getUTCHours()).padStart(2,'0')}:${String(Math.floor(d.getUTCMinutes()/10)*10).padStart(2,'0')}`}
function hLabel(t){const h=Math.round(t);return h<0?`Landfall in ${-h} h`:h===0?'Landfall':`${h} h after landfall`}
function setPlay(p){playing=p;$('#play').innerHTML=icon(p?'pause':'play')}
$('#play').onclick=()=>{if(now>=T1-0.1)now=T0+8;setPlay(!playing)};
$('#speed').onclick=()=>{speed=speed===2?6:speed===6?1:2;$('#speed').textContent=speed+'×'};
tl.addEventListener('input',()=>{now=+tl.value;dirty=true});
tl.addEventListener('pointerdown',()=>{wasPlaying=playing;setPlay(false)});tl.addEventListener('pointerup',()=>{if(wasPlaying)setPlay(true)});let wasPlaying=false;

/* ---------------- panels ---------------- */
let dirty=true,lastPanel=0,curTab='live';
function evtCard(t){const sp=stormAt(t);let h;
  if(t<0)h=`<div class="ic">${icon('storm')}</div><div><b>Hurricane Tobin · ${CAT(t)}</b><span>Landfall in ${Math.ceil(-t)} h near Houma, LA · pre-staging supplies</span></div>`;
  else if(t<8)h=`<div class="ic">${icon('storm')}</div><div><b>Landfall · ${CAT(t)}</b><span>Points of distribution open when winds drop below 40 mph</span></div>`;
  else h=`<div class="ic ok">${icon('truck')}</div><div><b>Response day ${Math.floor(t/24)+1}</b><span>7 points of distribution open · ${int(kp.moving)} trucks on the road</span></div>`;
  $('#evt').innerHTML=h}
let kp=null;
function renderKPIs(){const h=HIST.filter(x=>x.t<=now);const ser=k=>h.map(x=>x[k]).concat([kp[k]]);
  const tiles=[
   {l:'Trucks on the road',ic:'truck',v:int(kp.moving),s:kp.late?`<span style="color:var(--bad)">${kp.late} running late</span>`:'all on schedule',sp:K.spark(ser('moving'),'#4c9dff')},
   {l:'On-time delivery',ic:'clock',v:Math.round(kp.ontime*100)+'<small>%</small>',s:`${int(kp.done)} orders signed for`,sp:K.spark(ser('ontime'),'#2fd08a',{min:0.5,max:1})},
   {l:'Meals delivered',ic:'meal',v:fmt(kp.meals),s:`${fmt(kp.water)} L water, at distribution points`,sp:K.spark(ser('meals'),'#ffb547')},
   {l:'Open orders',ic:'list',v:int(kp.open),s:kp.attn?`<span style="color:var(--warn)">${kp.attn} need attention</span>`:'none need attention',sp:K.spark(ser('open'),'#a98bff')},
   {l:'Users online',ic:'users',v:int(kp.users),s:'capacity 1,000',sp:K.spark(ser('users'),'#7cc4ff',{max:1000})},
   {l:'Transactions, last 24 h',ic:'sync',v:fmt(kp.tx),s:'base 5,000 · objective 10,000',sp:K.spark(ser('tx'),'#4fc3ff',{max:10000})}];
  $('#kpis').innerHTML=tiles.map(x=>`<div class="kpi"><div class="l">${icon(x.ic)}${x.l}</div><div class="v">${x.v}</div><div class="s">${x.s}</div>${x.sp}</div>`).join('')}
function allAlerts(){return ALERTS.concat(STATE.extraAlerts).filter(a=>a.t<=now).sort((a,b)=>b.t-a.t)}
function renderFeeds(){const al=allAlerts();
  const att=[];
  const waiting=ORD.filter(o=>{const s=ordStatus(o,now);return s&&s.k==='arrived'&&o.to.st==='LA'});
  if(waiting.length)att.push({kind:'acc',msg:`${waiting.length} load${waiting.length>1?'s':''} at Louisiana sites waiting for the state's signature.`,w:'Proof of delivery',act:`<button class="btn sm pri" data-go="sign">${icon('pen')}Sign now</button>`});
  for(const a of al){if(!a.attn)continue;if(a.until!=null&&now>a.until)continue;if(a.po&&STATE.asn['PO-7781'])continue;
    att.push({kind:a.kind,msg:a.msg,w:clockLabel(a.t),act:a.oid?`<button class="btn sm" data-oid="${a.oid}">View order</button>`:a.po?`<button class="btn sm" data-go="vendor">Open vendor portal</button>`:''})
    if(att.length>=4)break}
  $('#attnN').textContent=att.length?att.length+' open':'';
  $('#attn').innerHTML=att.length?att.map(a=>`<div class="it ${a.kind}"><div class="bar"></div><div class="grow"><div class="m">${a.msg}</div><div class="w">${a.w}</div>${a.act?`<div class="acts">${a.act}</div>`:''}</div></div>`).join(''):`<div class="empty">${icon('check')} Nothing needs attention right now.</div>`;
  $('#act').innerHTML=al.slice(0,7).map(a=>`<div class="it ${a.kind}"><div class="bar"></div><div class="grow"><div class="m">${a.msg}</div><div class="w">${clockLabel(a.t)}</div></div></div>`).join('')||'<div class="empty">The exercise starts with the emergency declaration.</div>';
  const nAttn=kp.attn;const d=$('#dotOrders');d.hidden=!nAttn;d.textContent=nAttn;const dp=$('#dotPortal');dp.hidden=!waiting.length;dp.textContent=waiting.length}
$('#tryit').innerHTML=[['sign','pen','Sign for a delivery'],['late','alert','Open a late order'],['why','split','Why this warehouse?'],['vendor','box','Vendor ship notice']].map(x=>`<button class="chip" data-go="${x[0]}">${icon(x[1])}${x[2]}</button>`).join('');
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){tryIt(g.dataset.go);return}const o=e.target.closest('[data-oid]');if(o){openOrder(ORD.find(x=>x.id===o.dataset.oid)||null)}});
function tryIt(k){
  if(k==='sign'){if(K.sheet.isOpen())K.sheet.close();let w=ORD.filter(o=>{const s=ordStatus(o,now);return s&&s.k==='arrived'&&o.to.st==='LA'});
    if(!w.length){const first=ORD.filter(o=>o.to.id==='NOLA').sort((a,b)=>a.lastArr-b.lastArr).find(o=>STATE.signed[o.id]==null);if(first&&now<first.lastArr){now=first.lastArr+0.3;dirty=true;w=[first]}}
    go('portal');portSeg('state');setTimeout(()=>{if(w.length)openReceive(w[0])},250)}
  else if(k==='late'){let o=ORD.find(o=>{const s=ordStatus(o,now);return s&&s.late&&o.kind==='pod'});if(!o){o=ORD.filter(o=>o.late&&o.kind==='pod').sort((a,b)=>a.lateAt-b.lateAt)[0];if(now<o.lateAt||now>o.lastArr){now=o.lateAt+1;dirty=true}}openOrder(o)}
  else if(k==='why'){let o=ORD.find(o=>o.created<=now&&(o.split||(o.kind!=='pod'&&o.cands[0]&&o.cands[0].id!==o.pick)))||ORD.find(o=>o.split);openOrder(o,true)}
  else if(k==='vendor'){if(K.sheet.isOpen())K.sheet.close();if(now<REORDER_T){now=REORDER_T+0.5;dirty=true}go('portal');portSeg('vendor')}}

/* ---------------- order sheet ---------------- */
function routeLine(o){const fr=o.src.map(s=>s.d.n.replace(' staging base','').replace(' DC',' DC')).join(' + ');return `${fr} ${icon('chev')} ${o.to.n}`}
function etaText(o,s){if(!s)return'';if(s.k==='pod')return`Signed ${clockLabel(podTime(o))}`;if(s.k==='arrived')return`Arrived ${clockLabel(o.lastArr)} · waiting for signature`;return`${s.late?'Late · ':''}ETA ${clockLabel(o.lastArr)} · due ${clockLabel(o.due)}`}
function orderRow(o){const s=ordStatus(o,now);return `<div class="li ${s.late?'late':''}" data-oid="${o.id}"><div class="ic c${o.c}">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><div class="row sb"><span class="t">${fmtQ(o.c,o.qty)}</span><span class="pill ${s.p}">${s.l}</span></div><div class="route ellip">${routeLine(o)}</div><div class="eta">${o.id} · ${etaText(o,s)}</div><div class="prog ${s.k==='pod'?'ok':s.late?'bad':''}"><i style="width:${Math.round(s.f*100)}%"></i></div></div><div class="cols">${o.trucks.length} truck${o.trucks.length>1?'s':''}<br><span class="mut">${o.tmpl}</span></div></div>`}
function openOrder(o,scrollWhy){if(!o)return;if(o.created>now){now=o.created+3;dirty=true}
  const render=()=>{const s=ordStatus(o,now)||{k:'new',l:'Planned',p:'acc',f:0};const n=o.trucks.length,dep=o.trucks.filter(x=>x.dep<=now).length,arr=o.trucks.filter(x=>x.arr<=now).length;const pt=podTime(o);
    const step=(done,nowS,tt,ts)=>`<div class="step ${done?'done':nowS?'now':''}"><div class="k">${done?icon('check'):''}</div><div><div class="tt">${tt}</div><div class="ts">${ts}</div></div></div>`;
    const steps=[step(true,false,'Requested',`${o.mission?`WebEOC mission ${o.mission} · `:''}template "${o.tmpl}" · ${clockLabel(o.created)}`),
      step(now>=o.created+0.3,now<o.created+0.3,`Sourced from ${o.src.map(x=>x.d.n).join(' + ')}`,o.why),
      step(dep>0,dep===0&&now>=o.created+0.3,'Loaded and dispatched',dep?`${dep} of ${n} trucks departed`:`First truck departs ${clockLabel(o.firstDep)}`),
      step(arr===n,dep>0&&arr<n,'In transit',arr===n?`All ${n} arrived`:`${arr} of ${n} arrived · ETA ${clockLabel(o.lastArr)}${s.late?' · <span style="color:var(--bad)">late</span>':''}`),
      step(pt!=null&&pt<=now,arr===n&&!(pt!=null&&pt<=now),'Proof of delivery signed',pt!=null&&pt<=now?`${STATE.podInfo[o.id]?.by||'Site lead'} · ${clockLabel(pt)}${STATE.podInfo[o.id]?.short?` · ${STATE.podInfo[o.id].short}`:''}`:'Signed by the receiving site in the state portal')];
    const kit=o.c===3?`<div class="card" style="margin-top:12px"><div class="row">${icon('layers','c3')}<div class="grow"><b>Ships as one kit line</b><div class="small mut">Each kit: 60 kW generator, fuel bladder, cable set, light tower, install packet</div></div></div></div>`:'';
    const cand=o.cands.length?`<div class="card" style="margin-top:12px" id="why"><div class="hd"><h3>Why this ${o.kind==='pod'?'staging base':'warehouse'}</h3><span class="pill ${o.split?'warn':'ok'}">${o.split?'Split':'Best fit'}</span></div><div class="cand"><span class="hdr">${o.kind==='pod'?'Staging base':'Center'}</span><span class="hdr">Distance</span><span class="hdr">${o.kind==='pod'?'Drive':'Available then'}</span>${o.cands.map(x=>{const win=o.src.some(s=>s.d.id===x.id);return `<span class="${win?'win':''}">${win?'✓ ':''}${x.n}</span><span class="num">${x.mi} mi</span><span class="num ${x.av!=null&&x.av<o.qty&&!win?'':'mut'}" style="${x.av!=null&&x.av<o.qty?'color:var(--warn)':''}">${x.av==null?Math.round(x.h*10)/10+' h':fmtQ(o.c,x.av).replace(/ (liters of water|meals|cots|generator kits)/,'')}</span>`}).join('')}</div><p class="small ink2" style="margin:10px 0 0">${o.why}</p></div>`:'';
    const trucks=o.trucks.map(x=>{const st=x.arr<=now?'Arrived':x.dep<=now?(x.o.lateAt!=null&&now>=x.o.lateAt&&x.arr>o.due?'Late':'Rolling'):'Loading';return `<div class="li" data-trk="${x.id}"><div class="grow"><div class="t" style="font-size:13px">${x.id} <span class="mut" style="font-weight:500">· ${x.carrier}</span></div><div class="sub">${fmtQ(x.c,x.q)} · ${st==='Arrived'?'arrived '+clockLabel(x.arr):'ETA '+clockLabel(x.arr)}${x.delay>2?' · rerouted':''}</div></div><span class="pill ${st==='Arrived'?'ok':st==='Late'?'bad':st==='Rolling'?'acc':''}">${st}</span></div>`}).join('');
    K.sheet.body(`<div class="row" style="margin-bottom:12px"><div class="ic c${o.c}" style="width:44px;height:44px;border-radius:12px;display:grid;place-items:center">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><div style="font-size:18px;font-weight:700">${fmtQ(o.c,o.qty)}</div><div class="small ink2">to ${o.to.n}, ${STATE_NAME[o.to.st]||o.to.st}</div></div></div>
      <div class="card"><div class="row sb small"><span>${arr} of ${n} trucks delivered</span><span class="mut">due ${clockLabel(o.due)}</span></div><div class="prog ${s.k==='pod'?'ok':s.late?'bad':''}"><i style="width:${Math.round(arr/n*100)}%"></i></div></div>
      <div class="card" style="margin-top:12px"><div class="steps">${steps.join('')}</div></div>${kit}${cand}
      <div class="sec"><h3>Trucks</h3><span class="tiny mut">GPS from carrier feed</span></div><div class="list">${trucks}</div>
      <div class="row" style="margin-top:14px;gap:8px">${s.k==='moving'||s.k==='loading'?`<button class="btn grow" data-act="exp">${icon('zap')}Expedite</button>`:''}<button class="btn grow" data-act="map">${icon('pin')}Show on map</button></div>`)};
  const sh=K.sheet.open(`<div class="sh-title"><div class="row"><span class="t">${o.id}</span><span class="pill ${(ordStatus(o,now)||{p:'acc'}).p}">${(ordStatus(o,now)||{l:'Planned'}).l}</span></div><div class="s">${o.tmpl} · ${STATE_NAME[o.to.st]||''}</div></div>`,'');
  render();openSheetRender=render;
  sh.onclick=e=>{const a=e.target.closest('[data-act]');if(a){if(a.dataset.act==='exp'){K.toast('Carrier asked to expedite. State notified of new ETA.','zap')}else{K.sheet.close();go('live');const pts=[o.to,...o.src.map(x=>x.d)];const xs=pts.map(p=>p.x),ys=pts.map(p=>p.y);mv.fit([Math.min(...xs)-30,Math.min(...ys)-30,Math.max(...xs)+30,Math.max(...ys)+30]);selTruck=o.trucks.find(x=>x.dep<=now&&x.arr>now)||null}return}
    const tr=e.target.closest('[data-trk]');if(tr){openTruck(o.trucks.find(x=>x.id===tr.dataset.trk))}};
  if(scrollWhy)setTimeout(()=>{const w=$('#why',sh);w&&w.scrollIntoView({behavior:'smooth',block:'center'})},350)}
let openSheetRender=null;
function openTruck(x){openSheetRender=null;const o=x.o;const st=x.arr<=now?'Arrived':x.dep<=now?'Rolling':'Loading';const f=K.clamp((now-x.dep)/x.dur,0,1);
  const sh=K.sheet.open(`<div class="sh-title"><div class="row"><span class="t">${x.id}</span><span class="pill ${st==='Rolling'?'acc':st==='Arrived'?'ok':''}">${st}</span></div><div class="s">${x.carrier} · sample carrier</div></div>`,
  `<div class="card"><div class="row sb"><div><div class="small mut">From</div><b>${x.from.n}</b></div>${icon('truck','c'+x.c)}<div style="text-align:right"><div class="small mut">To</div><b>${x.to.n}</b></div></div><div class="prog" style="margin-top:12px"><i style="width:${Math.round(f*100)}%;background:${COM[x.c].col}"></i></div><div class="row sb small mut" style="margin-top:6px"><span>Departed ${clockLabel(x.dep)}</span><span>ETA ${clockLabel(x.arr)}</span></div></div>
   <dl class="kv card" style="margin-top:12px"><dt>Load</dt><dd>${fmtQ(x.c,x.q)}</dd><dt>Order</dt><dd><a href="#" data-oid="${o.id}" style="color:var(--acc2)">${o.id}</a></dd><dt>Last GPS ping</dt><dd>${st==='Rolling'?'38 seconds ago':'-'}</dd><dt>Route</dt><dd>${x.delay>2?'Rerouted around closure (+'+Math.round(x.delay)+' h)':'Planned route'}</dd><dt>Seal</dt><dd class="mono">${'SL'+(x.id.slice(4)*7919%99991)}</dd></dl>`,{onclose:()=>{selTruck=null}})}
function openSite(s){openSheetRender=null;let body='';
  if(s.type==='dc'){const v=invAt(s.id,now);body=`<div class="card">${COM.map((c,i)=>invRow(i,v,inv0[s.id][i])).join('')}</div>`}
  else{const ins=ORD.filter(o=>o.to.id===s.id&&o.created<=now);const out=ORD.filter(o=>o.src.some(x=>x.d.id===s.id)&&o.created<=now);
    body=`<div class="sec"><h3>Inbound orders</h3><span class="tiny mut">${ins.length}</span></div><div class="list">${ins.slice(-8).reverse().map(orderRow).join('')||'<div class="empty">None yet</div>'}</div>`+(out.length?`<div class="sec"><h3>Outbound</h3><span class="tiny mut">${out.length}</span></div><div class="list">${out.slice(-5).reverse().map(orderRow).join('')}</div>`:'')}
  K.sheet.open(`<div class="sh-title"><div class="t">${s.n}</div><div class="s">${{dc:'Distribution center',sb:'State staging base',pod:'Point of distribution',vendor:'Contract vendor'}[s.type]} · ${s.st}</div></div>`,body)}

/* ---------------- orders view ---------------- */
let ordFilter='all',ordQ='';
K.seg($('#ordSeg'),v=>{ordFilter=v;renderOrders()});
$('#q').addEventListener('input',e=>{ordQ=e.target.value.toLowerCase();renderOrders()});
function renderOrders(){const vis=ORD.filter(o=>o.created<=now).map(o=>({o,s:ordStatus(o,now)}));
  const f=vis.filter(({o,s})=>(ordFilter==='all'||(ordFilter==='attn'&&(s.late||s.k==='arrived'))||(ordFilter==='moving'&&(s.k==='moving'||s.k==='loading'))||(ordFilter==='done'&&s.k==='pod'))&&(!ordQ||(o.id+' '+o.to.n+' '+(STATE_NAME[o.to.st]||'')+' '+o.to.st+' '+COM[o.c].n+' '+o.src.map(x=>x.d.n).join(' ')).toLowerCase().includes(ordQ)));
  f.sort((a,b)=>{const r=x=>x.s.late?0:x.s.k==='arrived'?1:x.s.k==='moving'||x.s.k==='loading'?2:3;return r(a)-r(b)||b.o.created-a.o.created});
  const cnt={all:vis.length,attn:vis.filter(x=>x.s.late||x.s.k==='arrived').length,moving:vis.filter(x=>x.s.k==='moving'||x.s.k==='loading').length,done:vis.filter(x=>x.s.k==='pod').length};
  $$('#ordSeg button').forEach(b=>{b.innerHTML=b.textContent.replace(/\d+$/,'').trim()+`<span class="c">${cnt[b.dataset.v]}</span>`});
  $('#ordSub').textContent=`${vis.length} orders since the declaration · ${clockLabel(now)}`;
  $('#ordList').innerHTML=f.slice(0,60).map(x=>orderRow(x.o)).join('')||'<div class="empty">No orders match.</div>'}

/* ---------------- inventory view ---------------- */
function invRow(i,v,cap){const on=Math.max(0,v.on[i]),al=v.al[i],tr=v.tr[i],tot=Math.max(cap,on+tr);const avail=Math.max(0,on-al);const low=on<cap*0.38;
  return `<div class="crow"><div class="row sb"><span>${icon(COM[i].ic,'c'+i)} ${COM[i].n}</span><span><b>${i===3?int(on):fmt(on)}</b> <span class="mut">on hand</span>${low?` <span class="pill warn">${i===0?'Reorder':'Low'}</span>`:''}</span></div><div class="sbar"><i style="width:${avail/tot*100}%;background:${COM[i].col}"></i><i style="width:${Math.min(al,on)/tot*100}%;background:${COM[i].col}66"></i><i style="width:${tr/tot*100}%;background:repeating-linear-gradient(45deg,${COM[i].col}55 0 3px,transparent 3px 6px)"></i></div><div class="row sb tiny mut" style="margin-top:4px"><span>${i===3?int(avail):fmt(avail)} free</span><span>${i===3?int(al):fmt(al)} allocated</span><span>${i===3?int(tr):fmt(tr)} on trucks</span></div></div>`}
function renderInv(){
  const po=STATE.pos.filter(p=>p.t<=now);
  $('#invTop').innerHTML=po.map(p=>`<div class="card" style="margin-bottom:12px;border-color:${STATE.asn[p.id]?'var(--line)':'rgba(255,181,71,.4)'}"><div class="row"><div class="ic" style="width:38px;height:38px;border-radius:10px;display:grid;place-items:center;background:var(--warnbg);color:var(--warn)">${icon('alert')}</div><div class="grow"><b>Atlanta DC meals below reorder point</b><div class="small mut">Replenishment ${p.id}: ${p.loads} truckloads (${fmt(p.loads*COM[0].unit)} meals) from ${p.vendor}</div></div><span class="pill ${STATE.asn[p.id]?'ok':'warn'}">${STATE.asn[p.id]?'Ship notice in':'Awaiting vendor'}</span></div></div>`).join('')||`<div class="card" style="margin-bottom:12px"><div class="row">${icon('check','c3')}<div class="grow small">All centers above reorder points. Replenishment orders are created automatically when one drops below.</div></div></div>`;
  $('#invDCs').innerHTML=DCS.map(d=>{const v=invAt(d.id,now);const burn=ORD.filter(o=>o.src.some(s=>s.d.id===d.id)&&o.c===0&&o.created>now-24&&o.created<=now).reduce((a,o)=>a+o.qty,0);const dos=burn?Math.max(0,v.on[0]/burn):null;
    return `<div class="card dc"><div class="row sb"><div><h3>${d.n}</h3><div class="tiny mut">${d.st} · ${ORD.filter(o=>o.src.some(s=>s.d.id===d.id)&&o.created<=now).length} orders filled</div></div><span class="pill ${dos!=null&&dos<2?'warn':'ok'}">${dos==null?'Steady':dos.toFixed(1)+' days of meals'}</span></div>${COM.map((c,i)=>invRow(i,v,inv0[d.id][i])).join('')}</div>`}).join('');
  const kits=DCS.reduce((a,d)=>a+invAt(d.id,now).on[3],0);
  $('#kits').innerHTML=`<div class="card"><div class="row"><div class="ic c3" style="width:38px;height:38px;border-radius:10px;display:grid;place-items:center">${icon('bolt','c3')}</div><div class="grow"><b>Generator kit, 60 kW</b><div class="small mut">Stored and ordered as one item. One order line ships all 5 parts together.</div></div><div style="text-align:right"><div class="big" style="font-size:22px">${int(kits)}</div><div class="tiny mut">ready</div></div></div><div class="toggle" style="margin-top:12px"><button>Generator</button><button>Fuel bladder</button><button>Cable set</button><button>Light tower</button><button>Install packet</button></div></div>
  <div class="legend" style="margin:12px 2px"><span><b style="background:#8aa"></b>Free</span><span><b style="background:#8aa6"></b>Allocated to an order</span><span><b style="background:repeating-linear-gradient(45deg,#8aa8 0 2px,transparent 2px 4px)"></b>On trucks</span></div>`}

/* ---------------- portals ---------------- */
let portMode='state';
function portSeg(v){portMode=v;$$('#portSeg button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));renderPortal()}
K.seg($('#portSeg'),v=>{portMode=v;renderPortal()});
function renderPortal(){const el=$('#portal');
  if(portMode==='state'){const la=ORD.filter(o=>o.to.st==='LA'&&o.created<=now).map(o=>({o,s:ordStatus(o,now)}));
    const wait=la.filter(x=>x.s.k==='arrived'),way=la.filter(x=>x.s.k==='moving'||x.s.k==='loading').sort((a,b)=>a.o.lastArr-b.o.lastArr),got=la.filter(x=>x.s.k==='pod').sort((a,b)=>podTime(b.o)-podTime(a.o));
    const row=(x,btn)=>`<div class="li" data-oid="${x.o.id}"><div class="ic c${x.o.c}">${icon(COM[x.o.c].ic,'c'+x.o.c)}</div><div class="grow"><div class="t">${fmtQ(x.o.c,x.o.qty)}</div><div class="sub">${x.o.to.n} · ${x.o.trucks.length} truck${x.o.trucks.length>1?'s':''} · ${x.o.mission}</div><div class="eta" ${x.s.late?'style="color:var(--bad)"':''}>${etaText(x.o,x.s)}</div></div>${btn?`<button class="btn sm pri" data-recv="${x.o.id}">Receive</button>`:''}</div>`;
    el.innerHTML=`<div class="card" style="margin-bottom:12px"><div class="row"><div class="ic" style="width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--accbg);color:var(--acc2)">${icon('users')}</div><div class="grow"><b>Signed in as Louisiana state logistics</b><div class="small mut">Sample user · sees only Louisiana requests and deliveries</div></div></div></div>
    <div class="sec"><h3>Waiting for your signature</h3><span class="tiny mut">${wait.length}</span></div><div class="list">${wait.map(x=>row(x,1)).join('')||`<div class="empty">No loads waiting. Next arrival ${way[0]?clockLabel(way[0].o.lastArr):'—'}.<br><button class="btn sm" style="margin-top:10px" data-go="sign">Skip ahead to the next arrival</button></div>`}</div>
    <div class="sec"><h3>On the way</h3><span class="tiny mut">${way.length}</span></div><div class="list">${way.slice(0,8).map(x=>row(x)).join('')||'<div class="empty">Nothing in transit.</div>'}</div>
    <div class="sec"><h3>Received</h3><span class="tiny mut">${got.length}</span></div><div class="list">${got.slice(0,6).map(x=>row(x)).join('')||'<div class="empty">No signed deliveries yet.</div>'}</div>`}
  else{const pos=STATE.pos.filter(p=>p.t<=now);
    el.innerHTML=`<div class="card" style="margin-bottom:12px"><div class="row"><div class="ic" style="width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--warnbg);color:var(--warn)">${icon('box')}</div><div class="grow"><b>Signed in as Delta Meals Co.</b><div class="small mut">Fictional contract vendor · sees only its own orders</div></div></div></div>
    <div class="sec"><h3>Replenishment orders</h3></div><div class="list">${pos.map(p=>`<div class="li" style="cursor:default"><div class="ic c0">${icon('meal','c0')}</div><div class="grow"><div class="t">${p.id} · ${fmt(p.loads*COM[0].unit)} meals</div><div class="sub">Deliver to Atlanta DC · ${p.loads} truckloads · issued ${clockLabel(p.t)}</div>${STATE.asn[p.id]?`<div class="eta" style="color:var(--ok)">Ship notice ${STATE.asn[p.id].id} · ${STATE.asn[p.id].n} trucks · first arrival ${clockLabel(STATE.asn[p.id].first)}</div>`:''}</div>${STATE.asn[p.id]?'<span class="pill ok">Sent</span>':`<button class="btn sm pri" data-asn="${p.id}">Ship notice</button>`}</div>`).join('')||`<div class="empty">No open orders yet. The first replenishment is issued when a center drops below its reorder point (${clockLabel(REORDER_T)}).<br><button class="btn sm" style="margin-top:10px" data-go="vendor">Skip ahead</button></div>`}</div>
    <div class="card" style="margin-top:12px"><div class="small ink2">Carriers post truck GPS through an API; parcel shipments pull tracking from carrier feeds. Ship notices and bills of lading arrive by portal or EDI 856.</div></div>`}}
$('#portal').addEventListener('click',e=>{const r=e.target.closest('[data-recv]');if(r){e.stopPropagation();openReceive(ORD.find(o=>o.id===r.dataset.recv));return}const a=e.target.closest('[data-asn]');if(a){e.stopPropagation();openASN(STATE.pos.find(p=>p.id===a.dataset.asn))}},true);
function openReceive(o){openSheetRender=null;const n=o.trucks.length,unit=o.c===3?1:COM[o.c].unit/ (o.c===2?100:o.c===1?1000:1080);
  let rec=o.qty,dmg=0;const step=o.c===3?1:o.c===2?100:o.c===1?1000:1080;
  const sh=K.sheet.open(`<div class="sh-title"><div class="t">Receive delivery</div><div class="s">${o.id} · ${o.to.n} · ${o.mission}</div></div>`,
  `<div class="card"><div class="row"><div class="ic c${o.c}" style="width:40px;height:40px;border-radius:10px;display:grid;place-items:center">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><b>${fmtQ(o.c,o.qty)} expected</b><div class="small mut">${n} truck${n>1?'s':''} · ${[...new Set(o.trucks.map(t=>t.carrier))].join(', ')}</div></div></div></div>
  <div class="card" style="margin-top:12px"><div class="field"><span>Received in good condition</span><div class="qty"><button data-q="rec" data-d="-1">−</button><span id="vRec" class="num"></span><button data-q="rec" data-d="1">+</button></div></div><div class="field"><span>Damaged</span><div class="qty"><button data-q="dmg" data-d="-1">−</button><span id="vDmg" class="num"></span><button data-q="dmg" data-d="1">+</button></div></div><div class="field"><span class="mut">Short</span><b id="vShort" class="num"></b></div></div>
  <div class="toggle" style="margin:12px 0"><button class="on" data-tg>Seals intact</button><button class="on" data-tg>Count matches bill of lading</button><button data-tg>Photos attached</button></div>
  <div class="row sb small" style="margin:4px 2px 6px"><span class="mut">Sign with your finger</span><button class="btn ghost sm" id="sigAuto">Use sample signature</button></div>
  <canvas class="sig" id="sig"></canvas>
  <button class="btn ok blk" id="sigGo" style="margin-top:12px" disabled>${icon('pen')}Sign for ${n} load${n>1?'s':''}</button>
  <p class="tiny mut" style="text-align:center;margin:8px 0 0">Signing closes the order, updates inventory and sends the receipt to the state's records.</p>`);
  const upd=()=>{const sh_=Math.max(0,o.qty-rec-dmg);$('#vRec').textContent=o.c===3?int(rec):fmt(rec);$('#vDmg').textContent=o.c===3?int(dmg):fmt(dmg);$('#vShort').textContent=o.c===3?int(sh_):fmt(sh_)};upd();
  sh.addEventListener('click',e=>{const q=e.target.closest('[data-q]');if(q){const d=+q.dataset.d*step;if(q.dataset.q==='rec')rec=K.clamp(rec+d,0,o.qty-dmg);else{dmg=K.clamp(dmg+d,0,o.qty);if(rec+dmg>o.qty)rec=o.qty-dmg}upd()}const tg=e.target.closest('[data-tg]');if(tg)tg.classList.toggle('on')});
  const pad=K.sigpad($('#sig'));const go_=$('#sigGo');$('#sig').addEventListener('sig',()=>{go_.disabled=pad.len<40});$('#sigAuto').onclick=()=>pad.auto();
  go_.onclick=()=>{const short=o.qty-rec-dmg;STATE.signed[o.id]=now;STATE.podInfo[o.id]={by:'Louisiana site lead (you)',short:(short||dmg)?`${short?fmtQ(o.c,short)+' short':''}${short&&dmg?', ':''}${dmg?fmtQ(o.c,dmg)+' damaged':''}`:''};
    STATE.extraAlerts.push({t:now,kind:'ok',msg:`POD signed for ${o.id} at ${o.to.n}${(short||dmg)?'. Discrepancy logged for reconciliation.':'. Count matched.'}`});buildHist();dirty=true;
    K.sheet.body(`<div class="okmark">${icon('check')}</div><h2 style="text-align:center;margin:0 0 4px;font-size:20px">Delivery received</h2><p class="small mut" style="text-align:center;margin:0 0 16px">POD-${o.id.slice(4)}-${String(Math.round(now*10)).replace('-','N')} · ${clockLabel(now)}</p>
    <dl class="kv card"><dt>Order</dt><dd>${o.id} closed</dd><dt>Received</dt><dd>${fmtQ(o.c,rec)}</dd>${dmg?`<dt>Damaged</dt><dd style="color:var(--warn)">${fmtQ(o.c,dmg)}</dd>`:''}${short?`<dt>Short</dt><dd style="color:var(--warn)">${fmtQ(o.c,short)}</dd>`:''}<dt>Signed by</dt><dd>Louisiana site lead</dd><dt>Sent to</dt><dd>State records, FEMA logistics, carrier</dd></dl>
    ${(short||dmg)?`<div class="card" style="margin-top:12px;border-color:rgba(255,181,71,.35)"><div class="row">${icon('alert','')}<div class="small">Discrepancy opened for reconciliation. The carrier and ${o.src[0].d.n} are asked to confirm counts.</div></div></div>`:''}
    <button class="btn blk" style="margin-top:14px" data-close2>Done</button>`);
    K.sheet.el.querySelector('[data-close2]').onclick=()=>K.sheet.close()}}
function openASN(p){openSheetRender=null;let nT=p.loads,first=Math.ceil(now+6);
  const sh=K.sheet.open(`<div class="sh-title"><div class="t">Advance ship notice</div><div class="s">${p.id} · Delta Meals Co. → Atlanta DC</div></div>`,
  `<div class="card"><div class="field"><span>Trucks</span><div class="qty"><button data-n="-1">−</button><span id="aN" class="num"></span><button data-n="1">+</button></div></div><div class="field"><span>Meals on this notice</span><b id="aQ" class="num"></b></div><div class="field"><span>First arrival</span><b id="aF" class="num"></b></div></div>
   <div class="card" style="margin-top:12px"><div class="row">${icon('file')}<div class="grow small" id="bol">Bill of lading</div><button class="btn sm" id="bolBtn">Attach</button></div></div>
   <button class="btn pri blk" id="asnGo" style="margin-top:14px">Send ship notice</button><p class="tiny mut" style="text-align:center;margin:8px 0 0">Trucks appear on the map as soon as they depart.</p>`);
  const upd=()=>{$('#aN').textContent=nT;$('#aQ').textContent=fmt(nT*COM[0].unit);const leg=driveH(VEND,SITE.ATL);$('#aF').textContent=clockLabel(now+1.4+leg)};upd();
  sh.addEventListener('click',e=>{const b=e.target.closest('[data-n]');if(b){nT=K.clamp(nT+ +b.dataset.n,1,30);upd()}});
  $('#bolBtn').onclick=()=>{$('#bol').innerHTML=`<b>BOL-${p.id.slice(3)}.pdf</b> <span class="mut">· 214 KB</span>`;$('#bolBtn').textContent='Replace'};
  $('#asnGo').onclick=()=>{const o={id:p.id,kind:'vendor',to:SITE.ATL,c:0,qty:nT*COM[0].unit,created:now,due:now+30,trucks:[],src:[{d:VEND,q:nT*COM[0].unit}]};
    for(let k=0;k<nT;k++){const dep=now+0.6+k*0.25,dur=driveH(VEND,SITE.ATL)*(0.95+Math.random()*0.1);STATE.extraTrucks.push({id:'VND-'+(301+k),o,from:VEND,to:SITE.ATL,c:0,q:COM[0].unit,dep,dur,arr:dep+dur,delay:0,carrier:'Delta Meals Co. fleet',bend:(Math.random()-.5)*0.3})}
    o.trucks=STATE.extraTrucks.filter(t=>t.o===o);o.lastArr=Math.max(...o.trucks.map(t=>t.arr));
    STATE.asn[p.id]={id:'ASN-'+(5100+Math.round(Math.random()*800)),n:nT,first:o.trucks[0].arr};
    STATE.extraAlerts.push({t:now,kind:'ok',msg:`Ship notice ${STATE.asn[p.id].id} received for ${p.id}: ${nT} trucks of meals to Atlanta DC, first arrival ${clockLabel(o.trucks[0].arr)}.`});buildHist();dirty=true;
    K.sheet.body(`<div class="okmark">${icon('check')}</div><h2 style="text-align:center;margin:0 0 4px;font-size:20px">Ship notice sent</h2><p class="small mut" style="text-align:center;margin:0 0 16px">${STATE.asn[p.id].id} · ${nT} trucks · first arrival ${clockLabel(o.trucks[0].arr)}</p><button class="btn pri blk" id="seeMap">${icon('pin')}Watch the trucks on the map</button>`);
    $('#seeMap').onclick=()=>{K.sheet.close();go('live');mv.fit([VEND.x-40,SITE.ATL.y-60,SITE.ATL.x+40,VEND.y+60]);setPlay(true)}}}

/* ---------------- system view ---------------- */
function renderSys(){const t=now;const k=kp;
  const act=allTrucks().filter(x=>x.dep<=t&&x.arr>t).length;
  const rate=(lo,hi)=>Math.round(lo+(hi-lo)*Math.min(1,k.users/640));
  const hist=(fn)=>{const a=[];for(let i=24;i>=0;i--)a.push(fn(t-i));return a};
  const ifs=[
   {n:'WebEOC',d:'State resource requests in, mission status out',m:`${rate(4,46)} msgs/h`,s:hist(x=>ORD.filter(o=>o.created>x-1&&o.created<=x).length+1)},
   {n:'Carrier GPS API',d:'Truck positions from 5 carriers, every 60 s',m:`${int(act)} trucks reporting`,s:hist(x=>allTrucks().filter(y=>y.dep<=x&&y.arr>x).length)},
   {n:'EDI 856 / 940 / 945',d:'Ship notices and warehouse orders with vendors',m:`${rate(2,19)} docs/h`,s:hist(x=>allTrucks().filter(y=>y.dep>x-1&&y.dep<=x).length),warn:t>REORDER_T&&t<REORDER_T+3?'2 retries to Delta Meals Co., recovered':''},
   {n:'DLA GEX',d:'Requisitions to Defense Logistics Agency',m:`${rate(0,6)} msgs/h`,s:hist(x=>Math.max(0,Math.sin(x/5)+1))},
   {n:'Sunflower',d:'Accountable property: generators, kits',m:'synced 4 min ago',s:hist(x=>1+((x*7)%3))},
   {n:'Financial system',d:'Obligations and receipts for reconciliation',m:`${rate(1,12)} postings/h`,s:hist(x=>ORD.filter(o=>{const p=podTime(o);return p!=null&&p>x-1&&p<=x}).length)}];
  const rec=Math.round(k.tx*0.98),held=t>REORDER_T&&t<REORDER_T+10?3:0;
  $('#sys').innerHTML=`
  <div class="sec" style="margin-top:4px"><h3>Interfaces</h3><span class="pill ok live"><span class="d"></span>${ifs.filter(x=>!x.warn).length} of ${ifs.length} healthy</span></div>
  <div class="list ifc">${ifs.map(x=>`<div class="li"><div class="ic" style="color:${x.warn?'var(--warn)':'var(--ok)'}">${icon(x.warn?'alert':'sync')}</div><div class="grow"><div class="t" style="font-size:13.5px">${x.n}</div><div class="sub">${x.warn||x.d}</div></div><div class="r"><div class="small num">${x.m}</div>${K.spark(x.s,x.warn?'#ffb547':'#2fd08a').replace('class="sp"','class="sp" style="width:84px;height:24px"')}</div></div>`).join('')}</div>
  <div class="sec"><h3>Parallel run vs current system</h3><span class="tiny mut">daily reconciliation</span></div>
  <div class="card"><div class="row" style="gap:16px"><svg class="ring" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.5" fill="none" stroke="var(--line)" stroke-width="4"/><circle cx="18" cy="18" r="15.5" fill="none" stroke="var(--ok)" stroke-width="4" stroke-dasharray="${(rec-held)/Math.max(rec,1)*97.4} 100" transform="rotate(-90 18 18)" stroke-linecap="round"/></svg><div class="grow"><div class="big">${rec?((rec-held)/rec*100).toFixed(held?2:1):'100.0'}%</div><div class="small ink2">${int(rec)} orders, shipments and receipts compared in the last 24 h · ${int(rec-held)} match${held?` · <span style="color:var(--warn)">${held} held for review</span>`:''}</div></div></div><p class="small mut" style="margin:10px 0 0">The current system stays the system of record until each region's records match for two event periods in a row.</p></div>
  <div class="sec"><h3>Surge capacity</h3></div>
  <div class="card"><div class="row sb small"><span>Concurrent users</span><b class="num">${int(k.users)}</b></div><div class="gauge" style="margin:10px 0 22px"><i style="width:${k.users/1000*100}%"></i><div class="mk" style="left:40%"><span>400 base</span></div><div class="mk" style="left:99.5%"><span style="transform:translateX(-90%)">1,000 surge</span></div></div>
  <div class="row sb small"><span>Dispatch and receipt transactions, 24 h</span><b class="num">${int(k.tx)}</b></div><div class="gauge" style="margin:10px 0 22px"><i style="width:${Math.min(100,k.tx/10000*100)}%;background:linear-gradient(90deg,#2fd08a,#7cf2c0)"></i><div class="mk" style="left:50%"><span>5,000 base</span></div><div class="mk" style="left:99.5%"><span style="transform:translateX(-90%)">10,000 objective</span></div></div>
  <p class="small mut" style="margin:0">App servers add capacity automatically as users sign in after a declaration; nothing has to be switched on by hand.</p></div>
  <div class="sec"><h3>Access and records</h3></div>
  <div class="grid" style="grid-template-columns:1fr 1fr">${[['shield','PIV / CAC sign-in'],['users','Separate views for FEMA, states and vendors'],['file','Full audit trail on every change'],['check','Section 508 accessible']].map(x=>`<div class="card row" style="padding:12px">${icon(x[0])}<span class="small" style="font-weight:600">${x[1]}</span></div>`).join('')}</div>
  <div class="sec"><h3>Audit log</h3></div>
  <div class="list feed">${allAlerts().slice(0,5).map(a=>`<div class="it"><div class="grow"><div class="m mono" style="font-size:11.5px">${clockLabel(a.t)} · ${a.kind==='ok'&&/POD|Ship notice/.test(a.msg)?'user':'system'} · ${a.msg.slice(0,90)}${a.msg.length>90?'…':''}</div></div></div>`).join('')}</div>
  <p class="tiny mut" style="margin:14px 2px">Sample data. Interface names show the kinds of systems this console connects to; no live connections.</p>`}

/* ---------------- routing + loop ---------------- */
const go=K.tabs(id=>{curTab=id;dirty=true;if(id==='live')setTimeout(()=>mv.resize(),0)});
function renderPanels(){kp=kpis(now);evtCard(now);
  tl.value=now;tl.style.setProperty('--p',((now-T0)/(T1-T0)*100)+'%');$('#clock').textContent=clockLabel(now);$('#hlabel').textContent=hLabel(now);
  if(curTab==='live'){renderKPIs();renderFeeds()}else{renderFeeds()}
  if(curTab==='orders')renderOrders();if(curTab==='inv')renderInv();if(curTab==='portal')renderPortal();if(curTab==='sys')renderSys();
  if(openSheetRender&&K.sheet.isOpen())openSheetRender()}
function loop(ts){const dt=Math.min(0.1,(ts-lastTs)/1000||0);lastTs=ts;
  if(playing){now=Math.min(T1,now+dt*speed*0.9);if(now>=T1)setPlay(false);dirty=true}
  if(curTab==='live'||mv.target)mv.frame();
  if(dirty&&ts-lastPanel>(playing?350:60)){lastPanel=ts;dirty=false;renderPanels()}
  requestAnimationFrame(loop)}
buildHist();setPlay(false);
const params=new URLSearchParams(location.search);
if(params.has('t'))now=+params.get('t');
if(params.has('nointro'))$('#intro').classList.add('off');
$('#start').onclick=()=>{$('#intro').classList.add('off');setPlay(true)};
$('#intro').addEventListener('click',e=>{if(e.target.id==='intro'){$('#intro').classList.add('off');setPlay(true)}});
if(params.has('play'))setPlay(true);
renderPanels();requestAnimationFrame(loop);
window.RC={get now(){return now},set now(v){now=v;dirty=true},go,tryIt,openOrder:id=>openOrder(ORD.find(o=>o.id===id)),ORD,setPlay,mv,renderPanels};
})();
