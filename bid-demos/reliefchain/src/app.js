/* ReliefChain demo: disaster logistics console. All data is fictional sample data. */
(function(){
const {$,$$,fmt,int,icon}=K;
const T0=-48,T1=96;
function hm(t){return clockLabel(t).split(' ')[1]}
function durTxt(h){const m=Math.round(h*6)*10;return m>=60?`${Math.floor(m/60)} h${m%60?' '+(m%60)+' min':''}`:`${m} min`}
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
const CAT=t=>t<-30?'Category 3, strengthening':t<2?'Category 4':t<14?'Category 2':t<30?'Tropical storm':'Remnant low';
function stormAt(t){for(let i=0;i<TRACK.length-1;i++){const a=TRACK[i],b=TRACK[i+1];if(t>=a[0]&&t<=b[0]){const f=(t-a[0])/(b[0]-a[0]);return[a[2]+(b[2]-a[2])*f,a[1]+(b[1]-a[1])*f]}}return null}

/* ---------------- scenario generation (fixed seed, so the time slider can go both ways) --------------- */
const rnd=K.rng(20261226);const rr=(a,b)=>a+rnd()*(b-a);const ri=(a,b)=>Math.floor(rr(a,b+1));
const INV0={ATL:[62,110,26,50],FTW:[44,60,18,14],FRD:[52,72,22,36]}; // truckloads (gens in kits)
const inv0={};for(const d of DCS)inv0[d.id]=INV0[d.id].map((v,c)=>c===3?v:v*COM[c].unit);
const avail={};for(const d of DCS)avail[d.id]=inv0[d.id].slice();
const ORD=[],TRK=[],ALERTS=[];let oseq=1040,tseq=4400,mseq={LA:28,MS:11,AL:7};
const CARR=['Gulf Freight','Ridgeline Transport','Bayou Carriers','Summit Logistics','Pinecrest Trucking'];
const FEED_OUT={carrier:'Ridgeline Transport',t0:20,t1:22.5};const feedDown=(x,t)=>x.carrier===FEED_OUT.carrier&&t>=FEED_OUT.t0&&t<FEED_OUT.t1;
function addAlert(t,kind,msg,extra={}){ALERTS.push({t,kind,msg,...extra})}
function mkTrucks(o,from,qty,t0,delayFn){const unit=COM[o.c].unit,n=Math.ceil(qty/unit),h=driveH(from,o.to);
  for(let k=0;k<n;k++){const q=Math.min(unit,qty-k*unit);const dep=t0+1.4+k*0.32+rnd()*0.2;let dur=h*(0.92+rnd()*0.16);const delay=delayFn?delayFn(k):0;
    const tr={id:'TRK-'+(tseq++),o,from,to:o.to,c:o.c,q,dep,dur:dur+delay,delay,carrier:CARR[ri(0,4)],bend:rr(-0.22,0.22)};tr.arr=tr.dep+tr.dur;TRK.push(tr);o.trucks.push(tr)}}
function newOrder(kind,to,c,qty,t,due,tmpl){const st=to.st;const o={id:'ORD-'+(oseq++),kind,to,c,qty,created:t,due:t+due,trucks:[],cands:[],tmpl,mission:(STATE_NAME[st]?st+'-'+String(++mseq[st]).padStart(4,'0'):null),src:[]};ORD.push(o);return o}
function sourceFromDCs(o,delayFn){const cands=DCS.map(d=>({d,km:km(d,o.to),h:driveH(d,o.to),av:avail[d.id][o.c]})).sort((a,b)=>a.km-b.km);
  o.cands=cands.map(x=>({id:x.d.id,n:x.d.n,mi:mi(x.km),h:x.h,av:x.av}));
  let pick=cands.find(x=>x.av>=o.qty);let bal=null;
  if(pick&&o.c<3){const lowRatio=pick.av/inv0[pick.d.id][o.c];const alt=cands.find(x=>x!==pick&&x.av>=o.qty&&x.av/inv0[x.d.id][o.c]>0.7&&x.km<pick.km*2.8&&x.h*1.15+2.5<o.due-o.created);if(lowRatio<0.55&&alt){bal=pick;pick=alt}}
  if(pick){o.src=[{d:pick.d,q:o.qty}];avail[pick.d.id][o.c]-=o.qty;o.pick=pick.d.id;if(pick.h*1.05+1.6>o.due-o.created)o.noOnTime=true;
    const near=cands[0];if(bal){o.why=`${bal.d.n} is closer but down to ${Math.round(bal.av/inv0[bal.d.id][o.c]*100)}% of normal stock. ${pick.d.n} is at ${Math.round(pick.av/inv0[pick.d.id][o.c]*100)}%, so it fills this order and ${bal.d.n} keeps its reserve.`;addAlert(o.created+0.2,'acc',`${o.id}: ${pick.d.n} fills ${fmtQ(o.c,o.qty)} for ${o.to.n} to protect ${bal.d.n}'s reserve.`,{oid:o.id})}
    else if(near.d!==pick.d){o.why=`${near.d.n} is closer but has ${fmtQ(o.c,near.av)} available. ${pick.d.n} can fill the whole order in one shipment.`;addAlert(o.created+0.2,'acc',`${o.id}: ${pick.d.n} chosen for ${fmtQ(o.c,o.qty)} to ${o.to.n}; ${near.d.n} did not have enough.`,{oid:o.id})}
    else o.why=`Closest center with enough on hand. ${mi(pick.km)} mi, about ${Math.round(pick.h)} h by road.`;
    mkTrucks(o,pick.d,o.qty,o.created+0.2,delayFn)}
  else{let left=o.qty;for(const x of cands){if(left<=0)break;const q=Math.min(left,Math.floor(x.av*0.75/COM[o.c].unit)*COM[o.c].unit);if(q<=0)continue;o.src.push({d:x.d,q});avail[x.d.id][o.c]-=q;left-=q;mkTrucks(o,x.d,q,o.created+0.3,delayFn)}
    o.split=true;o.pick=o.src.map(s=>s.d.id).join(' + ');o.why=`No single center had ${fmtQ(o.c,o.qty)}. Split across ${o.src.map(s=>s.d.n+' ('+fmtQ(o.c,s.q)+')').join(' and ')}.`;
    addAlert(o.created+0.3,'warn',`${o.id}: split across ${o.src.length} centers. No single center could fill ${fmtQ(o.c,o.qty)}.`,{oid:o.id})}}
function fmtQ(c,q){return c===3?`${int(q)} generator kits`:`${fmt(q)} ${COM[c].u==='L'?'liters of water':COM[c].u}`}

// ---- requests: collected first, then processed in time order so stock, vendor restock and sourcing stay consistent ----
const REQ=[];const rq=(kind,to,c,qty,t,due,tmpl,x={})=>REQ.push({kind,to,c,qty,t,due,tmpl,...x});
addAlert(FEED_OUT.t0,'warn',`Carrier GPS: ${FEED_OUT.carrier} feed stopped sending (cell outage). Its trucks are shown at positions estimated from route and last speed; ETAs keep updating from those estimates.`);addAlert(FEED_OUT.t1,'ok',`Carrier GPS: ${FEED_OUT.carrier} feed restored. Estimated positions replaced with live pings; largest correction 3 mi.`);
addAlert(-48,'bad','Emergency declaration for Louisiana, Mississippi and Alabama. Pre-landfall staging orders created from templates.');
addAlert(-47.6,'acc','WebEOC: 12 resource requests received from 3 states and matched to the "Pre-landfall staging" template.');
const STG=[{sb:'AEX',l:[9,12,4,8]},{sb:'HBG',l:[10,13,5,10]},{sb:'MGM',l:[6,8,3,6]}];
const SW=[-47.4,-40,-34,-28,-22,-16,-10];
SW.forEach((tw,wi)=>{let ta=tw;if(wi)addAlert(tw,'acc',`Pre-landfall wave ${wi+1}: staging orders released to distribution centers.`);
 for(const s of STG)for(let c=0;c<4;c++){if(c>=2&&tw>-25)continue;const L=Math.max(1,Math.round(s.l[c]*0.2*(c>=2?1.6:1)));rq('stage',SITE[s.sb],c,c===3?L:L*COM[c].unit,ta,tw<-30?26:20,'Pre-landfall staging');ta+=0.15}});
const WAVES=[6,14,22,30,38,46,54,62,70,78].map((t,i)=>({t,l:{AEX:[3,4],HBG:[4,4],MGM:[2,3-(i%2)]}}));
for(const w of WAVES)rq('wave',null,0,0,w.t,0,'',{w});
rq('replen',SITE.AEX,3,0,26,30,'Critical facilities power',{splitDemo:true});
const COAST=new Set(['NOLA','SLI','HUM']);
addAlert(-4,'warn','Convoys hold at staging bases while hurricane-force winds cross the coast. Dispatch resumes when roads are cleared.');
addAlert(7,'ok','Winds below 40 mph at the coast. 7 points of distribution cleared to open.');
addAlert(8.6,'bad','I-10 closed near Slidell (debris). Shuttles to New Orleans, Slidell and Houma rerouted via I-12 / US-90.',{});
for(let w=0;w<14;w++){const tw0=7+w*6;for(const p of PODS)for(let c=0;c<4;c++){if(c===2&&w>3)continue;if(c===3&&(w%2===1||w>5))continue;
  const loads=c===0?ri(1,2):c===1?ri(1,3):1;rq('pod',p,c,c===3?2:loads*COM[c].unit,tw0+rnd()*1.5,9,'Point of distribution daily',{coastW:COAST.has(p.id)&&w<4})}}
REQ.sort((a,b)=>a.t-b.t);
const POS=[];let poSeq=7781;const VNAME='Delta Supply Co.';const pending=[];
function checkReorder(t){for(const d of DCS)for(const c of [0,1,3]){if(avail[d.id][c]>=inv0[d.id][c]*0.38)continue;if(POS.some(p=>p.dc===d.id&&p.c===c&&!(p.closedAt<=t)))continue;
  const loads=c===3?Math.max(4,Math.round((inv0[d.id][c]*0.75-avail[d.id][c])/2)):Math.max(6,Math.round((inv0[d.id][c]*0.75-avail[d.id][c])/COM[c].unit));const qtyU=c===3?2:COM[c].unit;const po={id:'PO-'+(poSeq++),t,dc:d.id,c,loads,vendor:VNAME,autoAsn:t+4,trucks:[]};POS.push(po);
  const o={id:po.id,kind:'vendor',to:d,c,qty:loads*qtyU,created:t,due:t+30,trucks:[],src:[{d:VEND,q:loads*qtyU}]};po.o=o;
  for(let k=0;k<loads;k++){const dep=po.autoAsn+1+k*0.3,dur=driveH(VEND,d)*(0.95+rnd()*0.1);const tr={id:'VND-'+(300+TRK.length%700),o,from:VEND,to:d,c,q:qtyU,dep,dur,arr:dep+dur,delay:0,carrier:VNAME+' fleet',bend:rr(-0.15,0.15),vendor:true};TRK.push(tr);o.trucks.push(tr);po.trucks.push(tr);pending.push(tr)}
  po.closedAt=Math.max(...po.trucks.map(x=>x.arr));
  addAlert(t,'warn',`${d.n} ${COM[c].n.toLowerCase()} fell below the reorder point. ${po.id} for ${loads} truckloads sent to contract vendor ${VNAME}`,{po:po.id,attn:true,until:po.autoAsn});
  addAlert(po.autoAsn,'ok',`Ship notice received from ${VNAME} for ${po.id}: ${loads} trucks to ${d.n}.`,{poAuto:po.id})}}
function sbStockAt(id,c,t){let v=0;for(const x of TRK){if(x.c!==c||x.cancel)continue;if(x.to.id===id&&x.arr<=t)v+=x.q;if(x.from.id===id&&x.o.created<=t)v-=x.q}return v}
function sbInbound(id,c,t){let v=0;for(const x of TRK)if(x.c===c&&!x.cancel&&x.to.id===id&&x.arr>t)v+=x.q;return v}
function sbBurn(id,c,t,h){let v=0;for(const x of TRK)if(x.c===c&&x.from.id===id&&x.o.created<=t&&x.o.created>t-h)v+=x.q;return v}
for(const r of REQ){
  for(let i=pending.length-1;i>=0;i--){const x=pending[i];if(x.arr<=r.t){avail[x.to.id][x.c]+=x.q;pending.splice(i,1)}}
  if(r.kind==='wave'){let tw=r.t,n=0;for(const sb of SBS)for(let c=0;c<4;c++){if(c>=2&&r.t>40)continue;const U=c===3?2:COM[c].unit;const st=sbStockAt(sb.id,c,tw),burn=sbBurn(sb.id,c,tw,12);const need=Math.max(burn*3,U*(c<2?4:1))-st-sbInbound(sb.id,c,tw);const loads=K.clamp(Math.ceil(need/U),0,c<2?18:3);if(!loads)continue;
      const o=newOrder('replen',sb,c,loads*U,tw,28,'Burn-rate replenishment');sourceFromDCs(o);checkReorder(tw+0.25);tw+=0.12;n++}
    addAlert(r.t,'acc',`Replenishment cycle: ${n} order${n===1?'':'s'} to staging bases, sized from each base’s stock and the last 12 h of outbound loads.`);continue}
  if(r.splitDemo)r.qty=(()=>{const mx=Math.max(...DCS.map(d=>avail[d.id][3]));return mx+6+(mx%2)})();
  const o=newOrder(r.kind,r.to,r.c,r.qty,r.t,r.due,r.tmpl);
  if(r.kind==='pod'){const p=r.to,bySb=SBS.slice().sort((a,b)=>km(a,p)-km(b,p)).map(b=>({b,av:sbStockAt(b.id,r.c,r.t)}));const near=bySb[0];let ch=bySb.find(x=>x.av>=o.qty&&km(x.b,p)<km(near.b,p)*2.5+80);if(!ch){sourceFromDCs(o,r.coastW?(k=>rnd()<.7?rr(3.5,6):rr(.3,1.2)):null);o.why=`No staging base within reach has ${fmtQ(r.c,o.qty)} on hand (nearest, ${near.b.n}, has ${fmtQ(r.c,Math.max(0,near.av))}). `+o.why;checkReorder(r.t+0.25);continue}const sb=ch.b;
    o.from=sb;o.src=[{d:sb,q:o.qty}];o.pick=sb.id;o.why=sb===near.b?`Nearest staging base to ${p.n} with enough on hand: ${mi(km(sb,p))} mi.`:`${near.b.n} is closer but has only ${fmtQ(r.c,Math.max(0,near.av))} on hand. ${sb.n} fills it (${mi(km(sb,p))} mi).`;
    o.cands=bySb.map(x=>({id:x.b.id,n:x.b.n,mi:mi(km(x.b,p)),h:driveH(x.b,p),av:Math.max(0,x.av)}));
    mkTrucks(o,sb,o.qty,o.created+0.1,r.coastW?(k=>rnd()<.7?rr(3.5,6):rr(.3,1.2)):(k=>rnd()<.05?rr(1,3):0))}
  else{sourceFromDCs(o);if(r.splitDemo){o.note='Backup power for hospitals and water plants';addAlert(r.t-0.1,'acc',`Louisiana requested ${o.qty} generator kits for hospitals and water plants (WebEOC ${o.mission}).`,{oid:o.id})}checkReorder(r.t+0.25)}}
// late projections become alerts at departure time
function finishOrder(o){o.lastArr=Math.max(...o.trucks.map(t=>t.arr));o.firstDep=Math.min(...o.trucks.map(t=>t.dep));o.late=o.lastArr>o.due}
ORD.forEach(o=>{finishOrder(o);
  const lt=o.trucks.filter(t=>t.arr>o.due);if(lt.length&&o.noOnTime){o.why+=` No source with stock can drive here by the due time (${clockLabel(o.due)}), so the state was told the expected arrival when the order was placed.`;o.lateAt=o.created+0.2;addAlert(o.lateAt,'bad',`${o.id}: no source can reach ${o.to.n} by ${clockLabel(o.due)}; expected ${clockLabel(o.lastArr)}. State notified at order time.`,{oid:o.id,attn:true,until:o.lastArr})}else if(lt.length){const t0=Math.min(...lt.map(t=>t.dep))+0.4;o.lateAt=t0;addAlert(t0,'bad',`${o.id}: ${lt.length} truck${lt.length>1?'s':''} projected late to ${o.to.n} (${COM[o.c].n.toLowerCase()}). Carrier and state notified.`,{oid:o.id,attn:true,until:o.lastArr})}
  o.autoPod=o.lastArr+(o.to.id==='NOLA'?2:1.2+rnd()*0.8)});
const REORDER_T=POS.length?POS[0].t:40;
const STATE={signed:{},podInfo:{},asn:{},extraTrucks:[],extraAlerts:[],pos:POS,exp:{},disc:[]};

/* ---------------- derived state at time t ---------------- */
let ALLT=[];function refreshTrucks(){ALLT=TRK.filter(x=>!x.cancel).concat(STATE.extraTrucks)}refreshTrucks();
const allTrucks=()=>ALLT;
const openDisc=o=>STATE.disc.find(d=>d.oid===o.id&&d.t<=now);
function needsAttn(o,s){return !!(s&&(s.late||s.k==='arrived'||openDisc(o)))}
function asnOf(p){return STATE.asn[p.id]||(now>=p.autoAsn?{id:'ASN-'+(5000+(+p.id.slice(3))%1000),n:p.loads,first:p.trucks[0].arr,auto:true}:null)}
function podTime(o){return STATE.signed[o.id]??o.autoPod}
function ordStatus(o,t){
  if(t<o.created)return null;
  const dep=o.trucks.filter(x=>x.dep<=t).length,arr=o.trucks.filter(x=>x.arr<=t).length,n=o.trucks.length;
  const pt=podTime(o);
  if(arr===n){if(pt!=null&&pt<=t)return{k:'pod',l:'POD signed',p:'ok',f:1};return{k:'arrived',l:'Awaiting signature',p:'vio',f:1}}
  const lateNow=(o.lateAt!=null&&t>=o.lateAt)||(t>o.due&&arr<n);
  if(dep===0)return{k:t<o.created+0.3?'new':'loading',l:(t<o.created+0.3?'Sourcing':'Loading')+(lateNow?' · will be late':''),p:lateNow?'bad':'acc',f:0.05,late:lateNow};
  return{k:'moving',l:lateNow?'Running late':'In transit',p:lateNow?'bad':'acc',f:0.1+0.9*(arr/n),late:lateNow,arr,dep,n}}
function sbAt(id,t){const on=[0,0,0,0],inb=[0,0,0,0];for(const d of STATE.disc)if(d.to===id&&d.t<=t)on[d.c]-=d.short+d.dmg;for(const x of allTrucks()){if(x.to.id===id){if(x.arr<=t)on[x.c]+=x.q;else if(x.dep<=t)inb[x.c]+=x.q}if(x.from.id===id&&x.o.created<=t)on[x.c]-=x.q}return{on,inb}}
function invAt(dcId,t){const on=inv0[dcId].slice(),al=[0,0,0,0],tr=[0,0,0,0];for(const d of STATE.disc)if(d.to===dcId&&d.t<=t)on[d.c]-=d.short+d.dmg;
  for(const x of allTrucks()){if(x.from.id===dcId){if(x.dep<=t){on[x.c]-=x.q;if(x.arr>t)tr[x.c]+=x.q}else if(x.o.created<=t)al[x.c]+=x.q}
    if(x.to.id===dcId&&x.arr<=t)on[x.c]+=x.q}
  return{on,al,tr}}
const USERS=t=>{const b=60;if(t<-48)return b;if(t<0)return b+230*K.ease((t+48)/48);if(t<14)return 290+80*K.ease(t/14);if(t<40)return 370-((t-14)/26)*60;return Math.max(220,310-(t-40)*1.6)};
const PAL=[1,1,1,1]; // pallet lines per truckload: each is scanned once at dispatch and once at receipt
function txIn24(t){let n=0;for(const p of POS){if(p.t>t-24&&p.t<=t)n++;const at=STATE.asn[p.id]?STATE.asn[p.id].t:p.autoAsn;if(at!=null&&at>t-24&&at<=t)n++}for(const x of allTrucks()){if(x.dep>t-24&&x.dep<=t)n+=PAL[x.c];if(x.arr>t-24&&x.arr<=t)n+=PAL[x.c]}for(const o of ORD){if(o.created>t-24&&o.created<=t)n++;const p=podTime(o);if(p!=null&&p>t-24&&p<=t)n++}return n}
function kpis(t){let moving=0,arrived=0,late=0;const meals=[0],water=[0];
  for(const x of allTrucks()){if(x.dep<=t&&x.arr>t){moving++;if(x.arr>x.o.due&&x.o.lateAt!=null&&t>=x.o.lateAt)late++}
    if(x.arr<=t&&x.to.type==='pod'){if(x.c===0)meals[0]+=x.q;if(x.c===1)water[0]+=x.q}}
  let open=0,done=0,ontime=0,attn=0,await_=0;
  for(const o of ORD){const s=ordStatus(o,t);if(!s)continue;if(needsAttn(o,s))attn++;if(s.k==='pod'){done++;if(o.lastArr<=o.due)ontime++}else{open++;if(s.k==='arrived')await_++}}
  for(const d of STATE.disc){if(d.t<=t&&d.toType==='pod'){if(d.c===0)meals[0]-=d.short+d.dmg;if(d.c===1)water[0]-=d.short+d.dmg}}
  return{moving,late,open,done,ontime:done?ontime/done:1,attn,await:await_,meals:meals[0],water:water[0],users:USERS(t),tx:txIn24(t)}}
let HIST=null;function buildHist(){HIST=[];for(let t=T0;t<=T1;t+=2)HIST.push({t,...kpis(t)})}

/* ---------------- map ---------------- */
let now=-48.4,playing=false,speed=1,lastTs=0,selTruck=null;
const mv=new K.MapView($('#map'),{pad:[70,16,46,16],land:'#121c29',
  stateFill:s=>({Louisiana:1,Mississippi:1,Alabama:1}[s.n]&&now>=-48)?'rgba(255,93,108,.07)':null,
  onTap:(x,y)=>mapTap(x,y),draw:drawOverlay});
function defaultBox(){const w=mv.w;const pts=(w<700?[[-97.6,28.2],[-84.0,35.0]]:[[-98.2,24.6],[-81.5,37.2]]).map(p=>P(...p));return[pts[0][0],pts[1][1],pts[1][0],pts[0][1]]}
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
  // trucks
  let coT=null;
  for(const x of trs){if(!(x.dep<=t&&x.arr>t))continue;const f=(t-x.dep)/x.dur;const dim=story&&focusO&&x.o!==focusO;c.globalAlpha=dim?.18:1;const isLate=x.o.lateAt!=null&&t>=x.o.lateAt&&x.arr>x.o.due&&(!story||x.o===focusO);
    const col=COM[x.c].col;const tail=Math.min(f,0.07);
    c.beginPath();for(let i=0;i<=6;i++){const s=S(bez(x,f-tail+tail*i/6));i?c.lineTo(...s):c.moveTo(...s)}c.strokeStyle=col+'55';c.lineWidth=2;c.stroke();
    const s=S(bez(x,f));x._s=s;
    if(isLate){c.beginPath();c.arc(s[0],s[1],5.6,0,7);c.strokeStyle='rgba(255,93,108,.7)';c.lineWidth=1.3;c.stroke()}
    if(feedDown(x,t)){c.save();c.setLineDash([2,2]);c.beginPath();c.arc(s[0],s[1],5,0,7);c.strokeStyle=col;c.lineWidth=1.4;c.stroke();c.restore()}else{c.beginPath();c.arc(s[0],s[1],selTruck===x?5.5:(story&&v.w<700?3.6:3),0,7);c.fillStyle=col;c.fill()}
    if(selTruck===x){c.beginPath();c.arc(s[0],s[1],10,0,7);c.strokeStyle='#fff';c.lineWidth=1.5;c.stroke();if(story)coT={s,x,isLate};}}c.globalAlpha=1;
  // sites
  const placed=[];{const ev=document.getElementById('evt'),cv=c.canvas;if(ev&&ev.offsetParent){const r1=ev.getBoundingClientRect(),r0=cv.getBoundingClientRect();placed.push([r1.left-r0.left-4,r1.top-r0.top-4,r1.width+8,r1.height+12])}}
  const hit=(x,y,w,h,noM)=>placed.some(r=>!(noM&&r[4])&&x<r[0]+r[2]&&x+w>r[0]&&y<r[1]+r[3]&&y+h>r[1]);
  const lab=(s,txt,dx,dy,col,bold,force)=>{c.font=`${bold?650:550} ${bold?11.5:10.5}px -apple-system,BlinkMacSystemFont,Inter,sans-serif`;const tw=c.measureText(txt).width;if(s[0]+dx+tw>v.w-6)dx=-dx-tw;
    if(!force&&(s[0]<0||s[0]>v.w||s[1]<0||s[1]>v.h))return;
    if(!force){let ok=false;for(const ddy of [0,13,-13,24]){if(!hit(s[0]+dx-2,s[1]+dy+ddy-11,tw+4,14,true)){dy+=ddy;ok=true;break}}if(!ok)return}
    placed.push([s[0]+dx-2,s[1]+dy-11,tw+4,14]);c.lineJoin='round';c.miterLimit=2;c.lineWidth=3;c.strokeStyle='rgba(8,12,18,.85)';c.strokeText(txt,s[0]+dx,s[1]+dy);c.fillStyle=col;c.fillText(txt,s[0]+dx,s[1]+dy)};
  for(const m of [...DCS,...SBS]){const q=S([m.x,m.y]);const r=m.type==='dc'?9:7;placed.push([q[0]-r,q[1]-r,2*r,2*r,1])}
  const offP=[];c.font='650 11px -apple-system,BlinkMacSystemFont,Inter,sans-serif';
  for(const d of DCS){const s=S([d.x,d.y]);if(s[0]>=0&&s[0]<=v.w&&s[1]>=0&&s[1]<=v.h)continue;const cx=v.w/2,cy=v.h/2,dx=s[0]-cx,dy=s[1]-cy,f=Math.min((v.w/2-14)/Math.abs(dx||1),(v.h/2-14)/Math.abs(dy||1));const e=[cx+dx*f,cy+dy*f];
    if(v.w<700){offP.push({e,a:Math.atan2(dy,dx),noTxt:true});continue}const txt=d.n+' (off map)';const tw=c.measureText(txt).width;const px=K.clamp(e[0]-(dx>0?tw+20:-8),2,v.w-tw-14);const py0=e[1]+(dy>0?-18:0);let py=null;for(let n=0;n<15;n++){const o=(n%2?-1:1)*Math.ceil(n/2)*6;const y=K.clamp(py0+o,2,v.h-20);if(!hit(px,y,tw+12,18)){py=y;break}}if(py==null)continue;placed.push([px,py,tw+12,18]);offP.push({e,a:Math.atan2(dy,dx),txt,tw,px,py})}
  const showPodLabels=k>2.2;
  for(const p of PODS){const s=S([p.x,p.y]);const open=t>=7;c.beginPath();c.arc(s[0],s[1],4.2,0,7);c.fillStyle=open?'#0b1119':'#0b1119';c.fill();c.lineWidth=2;c.strokeStyle=open?'#2fd08a':'#5b6b80';c.stroke();
    if(showPodLabels||p.id==='NOLA')lab(s,p.n.replace(' POD',''),7,4,'rgba(220,230,240,.85)')}
  for(const b of SBS){const s=S([b.x,b.y]);c.save();c.translate(s[0],s[1]);c.rotate(Math.PI/4);c.fillStyle='#a98bff';c.fillRect(-5,-5,10,10);c.restore();const nm=b.n.replace(' staging base','');if(b.id==='AEX'){c.font='550 10.5px -apple-system,BlinkMacSystemFont,Inter,sans-serif';lab(s,nm,-9-c.measureText(nm).width,4,'#d9ccff')}else lab(s,nm,9,4,'#d9ccff')}
  for(const d of DCS){const s=S([d.x,d.y]);c.fillStyle='rgba(76,157,255,.18)';c.beginPath();c.arc(s[0],s[1],13,0,7);c.fill();c.fillStyle='#4c9dff';c.beginPath();c.roundRect(s[0]-6.5,s[1]-6.5,13,13,3);c.fill();c.fillStyle='#04101f';c.fillRect(s[0]-2.5,s[1]-2.5,5,5);lab(s,d.n,11,4,'#cfe4ff',true)}
  for(const q of offP){c.save();c.translate(q.e[0],q.e[1]);c.rotate(q.a);c.fillStyle='#4c9dff';c.beginPath();c.moveTo(7,0);c.lineTo(-4,-5);c.lineTo(-4,5);c.closePath();c.fill();c.restore();if(q.noTxt)continue;c.fillStyle='rgba(14,21,31,.9)';c.beginPath();c.roundRect(q.px,q.py,q.tw+12,18,9);c.fill();lab([q.px+6,q.py+13],q.txt,0,0,'#cfe4ff',true,true)}
  {const s=S([VEND.x,VEND.y]);c.fillStyle='#ffb547';c.beginPath();c.arc(s[0],s[1],4,0,7);c.fill();if(k>1.6||STATE.extraTrucks.length)lab(s,'Vendor yard',7,4,'#ffd89b')}
  if(coT){const {s,x,isLate}=coT;const pr=(Math.sin(performance.now()/260)+1)/2;c.beginPath();c.arc(s[0],s[1],14+pr*8,0,7);c.strokeStyle=isLate?`rgba(255,93,108,${0.8-pr*0.6})`:`rgba(255,255,255,${0.7-pr*0.55})`;c.lineWidth=2;c.stroke();const ex=expOn(x.o);const lb=isLate?`Late · ETA ${clockLabel(x.arr).split(' ')[1]}, due ${clockLabel(x.o.due).split(' ')[1]}`:ex?`Expedited · ETA ${clockLabel(x.arr).split(' ')[1]}, due ${clockLabel(x.o.due).split(' ')[1]}`:`On the way · due ${clockLabel(x.o.due).split(' ')[1]}`;c.font='700 12.5px -apple-system,BlinkMacSystemFont,Inter,sans-serif';const tw=c.measureText(lb).width;const bx=Math.min(s[0]+18,v.w-tw-24),by=s[1]-34;c.fillStyle=isLate?'rgba(255,93,108,.95)':ex?'rgba(34,170,110,.96)':'rgba(76,157,255,.95)';c.beginPath();c.roundRect(bx,by,tw+16,24,12);c.fill();c.fillStyle='#fff';c.fillText(lb,bx+8,by+16.5)}
  c.restore()}
function mapTap(x,y){let best=null,bd=18;
  for(const s of ALL){const p=mv.toScreen([s.x,s.y]);const d=Math.hypot(p[0]-x,p[1]-y);if(d<bd){bd=d;best={s}}}
  if(!best){bd=22;for(const tr of allTrucks()){if(tr._s&&tr.dep<=now&&tr.arr>now){const d=Math.hypot(tr._s[0]-x,tr._s[1]-y);if(d<bd){bd=d;best={tr}}}}}
  if(!best)return;if(best.tr){selTruck=best.tr;openTruck(best.tr)}else openSite(best.s)}
$('#mlegend').innerHTML=`<button class="lgkey" aria-label="Show map key">Key</button>`+`<span><i class="sq" style="background:#4c9dff"></i>Warehouse</span><span><i class="dm" style="background:#a98bff"></i>Staging base</span><span><i style="border:2px solid #2fd08a;width:9px;height:9px"></i>Distribution point</span><span><i style="border:1.5px solid #ff5d6c;width:10px;height:10px;background:none"></i>Running late</span><span><i style="width:0;height:0;border-radius:0;border-left:8px solid #4c9dff;border-top:5px solid transparent;border-bottom:5px solid transparent;background:none"></i>Warehouse off screen</span>`+'<br class="lgbr">'+COM.map(c=>`<span><i style="background:${c.col}"></i>${c.n.replace(' kits','s')}</span>`).join('');

/* ---------------- time controls ---------------- */
const tl=$('#tl');
function clockLabel(t){const base=Date.UTC(2027,8,15,2);const d=new Date(base+t*3600e3);const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][d.getUTCDay()];return `${wd} ${String(d.getUTCHours()).padStart(2,'0')}:${String(Math.floor(d.getUTCMinutes()/10)*10).padStart(2,'0')}`}
function hLabel(t){const h=Math.round(t);return h<0?`Landfall in ${-h} h`:h===0?'Landfall':`${h} h after landfall`}
function setPlay(p){playing=p;if(p)declared=true;$('#play').innerHTML=icon(p?'pause':'play');$('#play').setAttribute('aria-label',p?'Pause':'Play')}
$('#play').onclick=()=>{if(now>=T1-0.1){now=-47;K.toast('Restarting the exercise from the declaration','sync')}setPlay(!playing)};
addEventListener('keydown',e=>{if(e.key==='Escape'&&K.sheet.isOpen())K.sheet.close()});
$('#speed').onclick=()=>{speed=speed===1?3:speed===3?6:1;$('#speed').textContent=speed+'×'};
tl.addEventListener('input',()=>{now=+tl.value;dirty=true});
tl.addEventListener('pointerdown',()=>{wasPlaying=playing;setPlay(false)});tl.addEventListener('pointerup',()=>{if(wasPlaying)setPlay(true)});let wasPlaying=false;

/* ---------------- panels ---------------- */
let dirty=true,lastPanel=0,curTab='live',declared=false;
function evtCard(t){let h;
  if(!declared&&t<-48)h=`<div class="ic">${icon('storm')}</div><div class="grow"><b>Hurricane Tobin · ${CAT(t)}</b><span>Forecast landfall in ${Math.round(-t)} h</span></div><button class="btn sm pri evbtn" data-go="declare">${icon('zap')}Declare</button>`;
  else if(t<0)h=`<div class="ic">${icon('storm')}</div><div><b>Hurricane Tobin · ${CAT(t)}</b><span>${hLabel(t)} near Houma, LA · pre-staging supplies</span></div>`;
  else if(t<8)h=`<div class="ic">${icon('storm')}</div><div><b>Landfall · ${CAT(t)}</b><span>Points of distribution open when winds drop below 40 mph</span></div>`;
  else h=`<div class="ic ok">${icon('truck')}</div><div><b>Response day ${Math.floor(t/24)+1}</b><span>7 points of distribution open · ${int(kp.moving)} trucks on the road</span></div>`;
  $('#evt').innerHTML=h}
let kp=null;
function renderKPIs(){const h=HIST.filter(x=>x.t<=now);const ser=k=>h.map(x=>x[k]).concat([kp[k]]);
  const tiles=[
   {l:'Trucks on the road',ic:'truck',v:int(kp.moving),s:kp.late?`<span style="color:var(--bad)">${kp.late} running late</span>`:'all on schedule',sp:K.spark(ser('moving'),'#4c9dff')},
   {l:'On-time delivery',ic:'clock',v:(kp.done?Math.round(kp.ontime*100)+'<small>%</small>':'–'),s:kp.done?`${int(kp.done)} order${kp.done===1?'':'s'} signed for`:'no deliveries signed yet',sp:K.spark(ser('ontime'),'#2fd08a',{min:0.6,max:1})},
   {l:'Meals delivered',ic:'meal',v:fmt(Math.max(0,kp.meals)),s:`${fmt(Math.max(0,kp.water))} L water, at distribution points`,sp:K.spark(ser('meals'),'#ffb547')},
   {l:'Open orders',ic:'list',v:int(kp.open),s:kp.attn?`<span style="color:var(--warn)">${kp.attn} need attention</span>`:'none need attention',sp:K.spark(ser('open'),'#a98bff')},
   {l:'Users on this storm',ic:'users',v:int(kp.users),s:'FEMA-wide ~846 a day · sized for 1,000',sp:K.spark(ser('users'),'#7cc4ff',{max:1000})},
   {l:'Transactions, last 24 h',ic:'sync',v:fmt(kp.tx),s:'this storm only · sized for 10,000',sp:K.spark(ser('tx'),'#4fc3ff',{max:10000})}];
  $('#kpis').innerHTML=tiles.map(x=>`<div class="kpi"><div class="l">${icon(x.ic)}${x.l}</div><div class="v">${x.v}</div><div class="s">${x.s}</div>${x.sp}</div>`).join('')}
function allAlerts(){return ALERTS.concat(STATE.extraAlerts).filter(a=>a.t<=now&&!(a.poAuto&&STATE.asn[a.poAuto])).sort((a,b)=>b.t-a.t)}
const waitingAt=st=>ORD.filter(o=>(!st||o.to.st===st)&&STATE_NAME[o.to.st]&&(ordStatus(o,now)||{}).k==='arrived');
const _hc={};function setH(sel,h){if(_hc[sel]===h)return;_hc[sel]=h;$(sel).innerHTML=h}
function renderFeeds(){const al=allAlerts();const att=[];
  const w=waitingAt();if(w.length){const by=['LA','MS','AL'].map(st=>[st,w.filter(o=>o.to.st===st).length]).filter(x=>x[1]);
    att.push({kind:'acc',msg:`${w.length} delivered order${w.length>1?'s':''} waiting for a state signature (${by.map(x=>x[0]+' '+x[1]).join(' · ')}).`,w:'Proof of delivery',act:`<button class="btn sm pri" data-go="sign">${icon('pen')}Sign now</button>`})}
  {const ds=STATE.disc.filter(d=>d.t<=now).slice(-6).reverse();if(ds.length)att.push({kind:'warn',grp:1,msg:`<b>${ds.length} deliver${ds.length>1?'ies':'y'} with damage or shortages</b>`,w:'Reconciliation open with the carrier and supplier',lines:ds.map(d=>`<button class="ln" data-oid="${d.oid}"><span class="grow"><b>${d.oid}</b><span>${d.txt}</span></span>${icon('chev')}</button>`).join('')})}
  const lateL=[],other=[];
  for(const a of al){if(!a.attn)continue;if(a.until!=null&&now>a.until)continue;
    if(a.po){const p=POS.find(x=>x.id===a.po);if(p&&asnOf(p))continue}
    if(a.oid&&!a.keep){const o=ORD.find(x=>x.id===a.oid);if(o&&!needsAttn(o,ordStatus(o,now)))continue}
    const o=a.oid&&(ORD.find(x=>x.id===a.oid)||STATE.extraOrders&&STATE.extraOrders.find(x=>x.id===a.oid));
    if(o&&a.kind==='bad'&&!a.keep){if(!lateL.some(x=>x.o===o))lateL.push({o,a});continue}
    other.push({kind:a.kind,msg:a.msg,w:clockLabel(a.t),act:a.oid?`<button class="btn sm" data-oid="${a.oid}">View order</button>`:a.po?`<button class="btn sm" data-go="vendor">Open vendor portal</button>`:''})}
  const discs=att.filter(x=>x.kind==='warn'&&x.disc);
  if(lateL.length){const ln=lateL.slice(0,4).map(({o})=>{const m=Math.max(0,o.lastArr-o.due);return `<button class="ln" data-oid="${o.id}"><span class="ic c${o.c}">${icon(COM[o.c].ic,'c'+o.c)}</span><span class="grow"><b>${o.to.n.replace(' POD','').replace(' staging base',' base')}</b><span>${COM[o.c].n} · ETA ${hm(o.lastArr)}</span></span><span class="lt">+${durTxt(m)}</span>${icon('chev')}</button>`}).join('');
    att.push({kind:'bad',grp:1,msg:`<b>${lateL.length} order${lateL.length>1?'s':''} running late</b>`,w:'States notified automatically',lines:ln+(lateL.length>4?`<button class="ln more" data-go="late">and ${lateL.length-4} more</button>`:'')})}
  for(const x of other){if(att.length>=6)break;att.push(x)}
  att.sort((a,b)=>(b.kind==='acc')-(a.kind==='acc'));
  $('#attnN').textContent=kp.attn?`${kp.attn} order${kp.attn>1?'s':''}`:'';
  setH('#attn',att.length?att.map(a=>`<div class="it ${a.kind}${a.grp?' grp':''}"><div class="bar"></div><div class="grow"><div class="m">${a.msg}</div><div class="w">${a.w}</div>${a.lines?`<div class="lns">${a.lines}</div>`:''}${a.act?`<div class="acts">${a.act}</div>`:''}</div></div>`).join(''):`<div class="empty">${icon('check')} Nothing needs attention right now.</div>`);
  setH('#act',al.slice(0,7).map(a=>`<div class="it ${a.kind}"><div class="bar"></div><div class="grow"><div class="m">${a.msg}</div><div class="w">${clockLabel(a.t)}</div></div></div>`).join('')||'<div class="empty">Nothing yet. Declare the emergency to start the response.</div>');
  const d=$('#dotOrders');d.hidden=!kp.attn;d.textContent=kp.attn;const dp=$('#dotPortal');dp.hidden=!w.length;dp.textContent=w.length}
setH('#tryit',[['sign','pen','Sign for a delivery'],['request','plus','Request supplies'],['late','alert','Open a late order'],['why','split','Why this warehouse?'],['vendor','box','Vendor ship notice'],['how','info','How it decides']].map(x=>`<button class="chip" data-go="${x[0]}">${icon(x[1])}${x[2]}</button>`).join(''));
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){tryIt(g.dataset.go);return}const o=e.target.closest('[data-oid]');if(o){e.preventDefault();openOrder(ORD.find(x=>x.id===o.dataset.oid)||null)}});
function declare(){$('#intro').classList.add('off');if(declared){return}declared=true;if(now<-48.3)now=-48.3;setPlay(true);
  setTimeout(()=>K.toast(`Declared. The "Pre-landfall staging" template releases ${ORD.filter(o=>o.created<-45).length} orders over the next 3 hours`,'zap'),900)}
function tryIt(k){
  if(k==='declare'){declare();return}
  declared=true;
  if(k==='sign'){if(K.sheet.isOpen())K.sheet.close();const st=portMode.length===2?portMode:'LA';let w=waitingAt(st);
    if(!w.length){const nx=ORD.filter(o=>o.to.st===st&&STATE.signed[o.id]==null&&o.lastArr>now).sort((a,b)=>a.lastArr-b.lastArr)[0];if(nx){now=nx.lastArr+0.2;dirty=true;w=[nx]}}
    go('portal');portSeg(st);setTimeout(()=>{if(w.length)openReceive(w[0])},250)}
  else if(k==='request'){if(now<-47){now=-40;dirty=true}go('portal');portSeg(portMode.length===2?portMode:'LA');setTimeout(()=>openRequest(),250)}
  else if(k==='late'){let o=ORD.find(o=>{const s=ordStatus(o,now);return s&&s.late&&o.kind==='pod'});if(!o){o=ORD.filter(o=>o.late&&o.kind==='pod').sort((a,b)=>a.lateAt-b.lateAt)[0];if(now<o.lateAt||now>o.lastArr){now=o.lateAt+1;dirty=true}}openOrder(o)}
  else if(k==='why'){let o=ORD.find(o=>o.created<=now&&(o.split||(o.kind!=='pod'&&o.cands[0]&&o.cands[0].id!==o.pick)))||ORD.find(o=>o.split);openOrder(o,true)}
  else if(k==='vendor'){if(K.sheet.isOpen())K.sheet.close();const due=()=>POS.find(p=>p.t<=now&&!asnOf(p)&&!STATE.asn[p.id]);let p=due();if(!p){const nx=POS.filter(p=>p.t>now&&!STATE.asn[p.id]).sort((a,b)=>a.t-b.t)[0]||POS.filter(p=>!STATE.asn[p.id]).sort((a,b)=>a.t-b.t)[0];if(nx){now=nx.t+0.3;dirty=true;p=nx}}go('portal');portSeg('vendor');if(p)setTimeout(()=>openASN(p),250)}
  else if(k==='templates')openTemplates()
  else if(k==='how')openHow()}

/* ---------------- order sheet ---------------- */
function routeLine(o){const fr=o.src.map(s=>s.d.n.replace(' staging base','')).join(' + ');return `${fr} ${icon('chev')} ${o.to.n}`}
function etaText(o,s){if(!s)return'';if(s.k==='pod')return`Signed ${clockLabel(podTime(o))}${openDisc(o)?' · discrepancy':''}`;if(s.k==='arrived')return`Arrived ${clockLabel(o.lastArr)} · waiting for signature`;return`${s.late?'Late · ':''}ETA ${clockLabel(o.lastArr)} · due ${clockLabel(o.due)}`}
function statusPill(o,s){if(s.k==='pod'&&openDisc(o))return{p:'warn',l:'Discrepancy'};return s}
function orderRow(o){const s=ordStatus(o,now),sp=statusPill(o,s);return `<div class="li ${s.late?'late':''}" data-oid="${o.id}"><div class="ic c${o.c}">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><div class="row sb"><span class="t">${fmtQ(o.c,o.qty)}</span><span class="pill ${sp.p}">${sp.l}</span></div><div class="route ellip">${routeLine(o)}</div><div class="eta">${o.id} · ${etaText(o,s)}</div><div class="prog ${s.k==='pod'?'ok':s.late?'bad':''}"><i style="width:${Math.round(s.f*100)}%"></i></div></div></div>`}
const expOn=o=>{const e=STATE.exp[o.id];return !!(e&&now>=e.t)};
function expedite(o){if(expOn(o))return;const prev=STATE.exp[o.id];if(prev){for(const x of o.trucks)if(x.arr0!=null){x.arr=x.arr0;x.dur=x.arr-x.dep}finishOrder(o);o.lateAt=prev.lateAt0}
  const lateAt0=o.lateAt;const was=o.lastArr;let changed=0;for(const x of o.trucks){x.arr0=x.arr;if(x.arr<=now){x.arrE=x.arr;continue}const st=Math.max(now,x.dep),rem=x.arr-st,cut=Math.min(rem*0.3,2);x.arrE=x.arr-cut;changed++}
  STATE.exp[o.id]={t:now,lateAt0,on:false};applyExp();
  STATE.extraAlerts.push({t:now,kind:'ok',msg:`${o.id}: expedite accepted by carrier. New ETA ${clockLabel(o.lastArr)} (${Math.round((was-o.lastArr)*60)} min sooner)${o.lastArr>o.due?', still after the due time':', now on time'}; ${STATE_NAME[o.to.st]||o.to.st} notified.`});buildHist();dirty=true}
function applyExp(){for(const id in STATE.exp){const e=STATE.exp[id],on=now>=e.t;if(on===e.on)continue;e.on=on;const o=ORD.find(x=>x.id===id)||STATE.extraOrders&&STATE.extraOrders.find(x=>x.id===id);if(!o)continue;
  for(const x of o.trucks){if(x.arr0==null)continue;x.arr=on?x.arrE:x.arr0;x.dur=x.arr-x.dep}finishOrder(o);o.autoPod=o.lastArr+(o.to.id==='NOLA'?3:1.4);o.lateAt=on&&o.lastArr<=o.due?null:e.lateAt0;
  if(on&&o.lastArr<=o.due)o.late=false;dirty=true}}
function openOrder(o,scrollWhy){if(!o)return;declared=true;if(o.created>now){now=o.created+3;dirty=true}
  const render=()=>{const s=ordStatus(o,now)||{k:'new',l:'Planned',p:'acc',f:0};{const tp=document.querySelector('.sh-title .pill');if(tp&&K.sheet.isOpen()&&tp.closest('.sh-title').querySelector('.t').textContent===o.id){const q=statusPill(o,s);tp.className='pill '+q.p;tp.textContent=q.l}}const n=o.trucks.length,dep=o.trucks.filter(x=>x.dep<=now).length,arr=o.trucks.filter(x=>x.arr<=now).length;const pt=podTime(o);const pi=STATE.podInfo[o.id];
    const step=(done,nowS,tt,ts)=>`<div class="step ${done?'done':nowS?'now':''}"><div class="k">${done?icon('check'):''}</div><div><div class="tt">${tt}</div><div class="ts">${ts}</div></div></div>`;
    const carriers=[...new Set(o.trucks.map(t=>t.carrier))];
    const steps=[step(true,false,'Requested',`${o.mission?`WebEOC mission ${o.mission} · `:''}template "${o.tmpl}" · ${clockLabel(o.created)}${o.by?` · entered by ${o.by}`:''}`),
      step(now>=o.created+0.3,now<o.created+0.3,`Sourced from ${o.src.map(x=>x.d.n).join(' + ')}`,o.why),
      step(dep>0,dep===0&&now>=o.created+0.3,'Tendered, loaded and dispatched',`Tendered to ${carriers.length} carrier${carriers.length>1?'s':''} (${carriers.join(', ')}) · ${dep?`${dep} of ${n} trucks departed`:`first truck departs ${clockLabel(o.firstDep)}`}`),
      step(arr===n,dep>0&&arr<n,'In transit',arr===n?`All ${n} arrived`:`${arr} of ${n} arrived · ETA ${clockLabel(o.lastArr)}${s.late?' · <span style="color:var(--bad)">late</span>':''}${expOn(o)?' · expedited':''}`),
      step(pt!=null&&pt<=now,arr===n&&!(pt!=null&&pt<=now),'Proof of delivery signed',pt!=null&&pt<=now?`${pi?.by||'Site lead'} · ${clockLabel(pt)}${pi?.txt?` · <span style="color:var(--warn)">${pi.txt}</span>`:''}`:'Signed by the receiving site in the state portal')];
    const kit=o.c===3?`<div class="card" style="margin-top:12px"><div class="row">${icon('layers','c3')}<div class="grow"><b>Ships as one kit line</b><div class="small mut">Each kit: 60 kW generator, fuel bladder, cable set, light tower, install packet</div></div></div></div>`:'';
    const cand=o.cands.length?`<div class="card" style="margin-top:12px" id="why"><div class="hd"><h3>Why this ${o.src.every(x=>x.d.type==='sb')?'staging base':o.src.every(x=>x.d.type==='dc')?'warehouse':'source'}</h3><span class="pill ${o.split||o.noOnTime?'warn':'ok'}">${o.split?'Split':o.noOnTime?'Best possible, late':'Best fit'}</span></div><div class="cand"><span class="hdr">${o.cands.every(x=>SITE[x.id]&&SITE[x.id].type==='sb')?'Staging base':o.cands.every(x=>SITE[x.id]&&SITE[x.id].type==='dc')?'Center':'Source'}</span><span class="hdr">Distance</span><span class="hdr">Free stock then</span>${o.cands.map(x=>{const win=o.src.some(s=>s.d.id===x.id);return `<span class="${win?'win':''}">${win?'✓ ':''}${x.n}</span><span class="num">${x.mi} mi</span><span class="num mut" style="${x.av!=null&&x.av<o.qty?'color:var(--warn)':''}">${x.av==null?Math.round(x.h*10)/10+' h':fmtQ(o.c,x.av).replace(/ (liters of water|meals|cots|generator kits)/,'')}</span>`}).join('')}</div><p class="small ink2" style="margin:10px 0 0">${o.why}</p><button class="btn ghost sm" data-go="how" style="margin-top:6px;padding-left:0">How ReliefChain picks a source</button></div>`:'';
    const trucks=o.trucks.map(x=>{const st=truckState(x);return `<div class="li" data-trk="${x.id}"><div class="grow"><div class="t" style="font-size:13px">${x.id} <span class="mut" style="font-weight:500">· ${x.carrier}</span></div><div class="sub">${fmtQ(x.c,x.q)} · ${st==='Arrived'?'arrived '+clockLabel(x.arr):'ETA '+clockLabel(x.arr)}${x.delay>2?' · rerouted':''}</div></div><span class="pill ${st==='Arrived'?'ok':st==='Late'?'bad':st==='Rolling'?'acc':''}">${st}</span></div>`}).join('');
    const canExp=(s.k==='moving'||s.k==='loading');
    K.sheet.body(`<div class="row" style="margin-bottom:12px"><div class="ic c${o.c}" style="width:44px;height:44px;border-radius:12px;display:grid;place-items:center">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><div style="font-size:18px;font-weight:700">${fmtQ(o.c,o.qty)}</div><div class="small ink2">to ${o.to.n}, ${STATE_NAME[o.to.st]||o.to.st}</div></div></div>
      <div class="card"><div class="row sb small"><span>${arr} of ${n} truck${n>1?"s":""} delivered</span><span class="mut">due ${clockLabel(o.due)}</span></div><div class="prog ${s.k==='pod'?'ok':s.late?'bad':''}"><i style="width:${Math.round(arr/n*100)}%"></i></div></div>
      <div class="card" style="margin-top:12px"><div class="steps">${steps.join('')}</div></div>${kit}${cand}
      <div class="sec"><h3>Trucks</h3><span class="tiny mut">GPS from carrier feed</span></div><div class="list">${trucks}</div>
      <div class="sec"><h3>Audit trail</h3><span class="tiny mut">every step, with its source system</span></div><div class="list feed">${audit(o).map(a=>`<div class="it"><div class="grow"><div class="m" style="font-size:12.5px">${a[2]}</div><div class="w">${clockLabel(a[0])} · ${a[1]}</div></div></div>`).join('')}</div>
      <div class="row" style="margin-top:14px;gap:8px">${canExp?`<button class="btn grow" data-act="exp" ${expOn(o)?'disabled':''}>${icon('zap')}${expOn(o)?'Expedited':'Expedite'}</button>`:''}<button class="btn grow" data-act="map">${icon('pin')}Show on map</button></div>`)};
  const s0=ordStatus(o,now)||{p:'acc',l:'Planned'},sp0=statusPill(o,s0);
  const sh=K.sheet.open(`<div class="sh-title"><div class="row"><span class="t">${o.id}</span><span class="pill ${sp0.p}">${sp0.l}</span></div><div class="s">${o.tmpl} · ${STATE_NAME[o.to.st]||''}</div></div>`,'');
  render();openSheetRender=render;
  sh.onclick=e=>{const a=e.target.closest('[data-act]');if(a){if(a.dataset.act==='exp'){expedite(o);render();K.toast('Carrier accepted the expedite. New ETA sent to the state.','zap')}else{K.sheet.close();(go('live'),topMap());const pts=[o.to,...o.src.map(x=>x.d)];const xs=pts.map(p=>p.x),ys=pts.map(p=>p.y);mv.fit([Math.min(...xs)-30,Math.min(...ys)-30,Math.max(...xs)+30,Math.max(...ys)+30]);selTruck=o.trucks.find(x=>x.dep<=now&&x.arr>now)||null}return}
    const tr=e.target.closest('[data-trk]');if(tr){openTruck(o.trucks.find(x=>x.id===tr.dataset.trk))}};
  if(scrollWhy)setTimeout(()=>{const w=$('#why',sh);w&&w.scrollIntoView({behavior:'smooth',block:'center'})},350)}
function audit(o){const ev=[[o.created,o.mission?'WebEOC':'ReliefChain',o.by?`Request entered by ${o.by}`:`Resource request ${o.mission||''} received and matched to "${o.tmpl}"`],[o.created+0.2,'ReliefChain',`Sourced from ${o.src.map(x=>x.d.n).join(' + ')}`]];
  const car=[...new Set(o.trucks.map(t=>t.carrier))];ev.push([o.created+0.5,'EDI 204 / 990',`Load tendered to ${car.join(', ')}; accepted`]);
  for(const t of o.trucks){if(t.dep<=now)ev.push([t.dep,'Carrier GPS',`${t.id} departed ${t.from.n}`]);if(t.arr<=now)ev.push([t.arr,'Carrier GPS',`${t.id} arrived at ${t.to.n} (geofence)`])}
  const pt=podTime(o);if(pt!=null&&pt<=now){const pi=STATE.podInfo[o.id];ev.push([pt,'State portal',`Proof of delivery signed by ${pi?.by||'site lead'}${pi?.txt?' · '+pi.txt:''}`]);ev.push([pt+0.1,'Financial system','Receipt posted against the obligation']);ev.push([pt+0.2,'Parallel run',openDisc(o)?'Held for review: count differs from bill of lading':'Matched the current system record'])}
  if(o.lateAt!=null&&o.lateAt<=now)ev.push([o.lateAt,'ReliefChain','Projected late; carrier and state notified']);if(expOn(o))ev.push([STATE.exp[o.id].t,'User','Expedite requested; carrier accepted']);
  return ev.filter(e=>e[0]<=now).sort((a,b)=>b[0]-a[0]).slice(0,14)}
let openSheetRender=null;
function truckState(x){return x.arr<=now?'Arrived':x.dep<=now?(x.o.lateAt!=null&&now>=x.o.lateAt&&x.arr>x.o.due?'Late':'Rolling'):'Loading'}
function hash(s){let h=7;for(const ch of s)h=(h*31+ch.charCodeAt(0))>>>0;return h}
function panToTruck(x){if(mv.w>=700||curTab!=='live')return;const f=K.clamp((now-x.dep)/x.dur,0,1),pt=bez(x,f),a=mv.toScreen(pt),o=mv.toScreen([0,0]),kx=mv.toScreen([1,0])[0]-o[0],ky=mv.toScreen([0,1])[1]-o[1];const r=mv.cv.getBoundingClientRect();const ty=(Math.max(r.top,0)+innerHeight*0.42)/2-r.top;const b=mv.box;if(!b||!kx||!ky)return;const dx=(a[0]-mv.w/2)/kx,dy=(a[1]-ty)/ky;mv.fit([b[0]+dx,b[1]+dy,b[2]+dx,b[3]+dy])}
function openTruck(x){const o=x.o;
  const render=()=>{const st0=truckState(x),st=st0==='Late'?'Rolling':st0;const f=K.clamp((now-x.dep)/x.dur,0,1);const pos=bez(x,f);const ll=unproj(pos);const kmTot=km(x.from,x.to),left=kmTot*(1-f);
    const spd=st==='Rolling'?Math.round(48+(hash(x.id+Math.floor(now*6))%180)/10):0;const ping=st==='Rolling'?5+(hash(x.id+Math.floor(now*40))%50):null;
    K.sheet.body(`<div class="card"><div class="row sb"><div><div class="small mut">From</div><b>${x.from.n}</b></div>${icon('truck','c'+x.c)}<div style="text-align:right"><div class="small mut">To</div><b>${x.to.n}</b></div></div><div class="prog" style="margin-top:12px"><i style="width:${Math.round(f*100)}%;background:${COM[x.c].col}"></i></div><div class="row sb small mut" style="margin-top:6px"><span>Departed ${clockLabel(x.dep)}</span><span>ETA ${clockLabel(x.arr)}</span></div></div>
   <dl class="kv card stack" style="margin-top:12px"><dt>Load</dt><dd>${fmtQ(x.c,x.q)}</dd>${o.kind==='vendor'?`<dt>Purchase order</dt><dd>${o.id}</dd>`:`<dt>Order</dt><dd><a href="#" data-oid="${o.id}" style="color:var(--acc2)">${o.id}</a> · due ${clockLabel(o.due)}</dd>`}
   <dt>Position</dt><dd class="mono">${st==='Rolling'?ll[1].toFixed(3)+'°N '+Math.abs(ll[0]).toFixed(3)+'°W'+(feedDown(x,now)?' <span class="mut">(estimated)</span>':''):st==='Arrived'?'At destination':'At origin dock'}</dd>
   <dt>Speed</dt><dd>${st==='Rolling'?(feedDown(x,now)?'last known '+spd+' mph':spd+' mph'):'-'}</dd><dt>Remaining</dt><dd>${st==='Rolling'?mi(left)+' mi':'-'}</dd><dt>Last GPS ping</dt><dd>${feedDown(x,now)?`<span style="color:var(--warn)">${Math.round((now-Math.max(FEED_OUT.t0,x.dep))*60)} min ago · carrier feed down, position estimated from route and last speed</span>`:ping!=null?ping+' seconds ago · carrier API':'-'}</dd>
   <dt>Route</dt><dd>${x.delay>2?'Rerouted around closure (+'+Math.round(x.delay)+' h)':'Planned route'}</dd><dt>Seal</dt><dd class="mono">SL${hash(x.id)%99991}</dd></dl><details class="card howeta"><summary>${icon('info')}How the ETA is worked out${icon('chev')}</summary><p class="small ink2">Miles left on the route ÷ average speed over the last 30 min, plus known closures. Checked against the due time on every ping; a miss raises an alert to FEMA and the state.</p></details>`)};
  document.body.classList.add('halfsheet');panToTruck(x);const sh=K.sheet.open(`<div class="sh-title"><div class="row"><span class="t">${x.id}</span><span class="pill acc">${truckState(x)}</span></div><div class="s">${x.carrier} · sample carrier</div></div>`,'',{onclose:()=>{selTruck=null;document.body.classList.remove('halfsheet')}});
  render();openSheetRender=render}
function unproj(p){let lo=-90,la=31;for(let i=0;i<30;i++){const q=P(lo,la),e=P(lo+0.01,la),n=P(lo,la+0.01);const a=(e[0]-q[0])/0.01,b=(n[0]-q[0])/0.01,c=(e[1]-q[1])/0.01,d=(n[1]-q[1])/0.01,dx=p[0]-q[0],dy=p[1]-q[1],det=a*d-b*c;lo+=(d*dx-b*dy)/det;la+=(-c*dx+a*dy)/det}return[lo,la]}
function openSite(s){openSheetRender=null;let body='';
  if(s.type==='dc'){const v=invAt(s.id,now);body=`<div class="card">${COM.map((c,i)=>invRow(i,v,inv0[s.id][i])).join('')}</div>`}
  else if(s.type==='vendor'){body=`<div class="list">${POS.filter(p=>p.t<=now).map(poRow).join('')||'<div class="empty">No purchase orders yet.</div>'}</div>`}
  else{const ins=ORD.filter(o=>o.to.id===s.id&&o.created<=now);const out=ORD.filter(o=>o.src.some(x=>x.d.id===s.id)&&o.created<=now);
    body=`<div class="sec"><h3>Inbound orders</h3><span class="tiny mut">${ins.length}</span></div><div class="list">${ins.slice(-8).reverse().map(orderRow).join('')||'<div class="empty">None yet</div>'}</div>`+(out.length?`<div class="sec"><h3>Outbound</h3><span class="tiny mut">${out.length}</span></div><div class="list">${out.slice(-5).reverse().map(orderRow).join('')}</div>`:'')}
  K.sheet.open(`<div class="sh-title"><div class="t">${s.n}</div><div class="s">${{dc:'Distribution center',sb:'State staging base',pod:'Point of distribution',vendor:'Contract vendor'}[s.type]} · ${s.st}</div></div>`,body)}
function stgRange(){const r=c=>{const v=SBS.map(b=>ORD.filter(o=>o.tmpl==='Pre-landfall staging'&&o.to===b&&o.c===c).reduce((a,o)=>a+o.qty,0)/(c===3?2:COM[c].unit));return Math.min(...v)===Math.max(...v)?Math.round(v[0])+'':Math.round(Math.min(...v))+'-'+Math.round(Math.max(...v))};return `Per staging base: meals ${r(0)} truckloads, water ${r(1)}, cots ${r(2)}, generator kits ${r(3)} (2 kits a truck)`}
function openHow(){openSheetRender=null;const Q=[
 ['Where is each truck?','Each carrier sends GPS positions through its API every 60 seconds (5 sample carriers here). Tap any truck for its last ping, speed and miles left. If a carrier feed stops, as Ridgeline Transport does at '+clockLabel(FEED_OUT.t0)+' in this exercise, its trucks show as dashed rings at positions estimated from the route and last speed, and the System tab flags the feed.'],
 ['How does it know a load will be late?','ETA = miles left on the route ÷ average speed over the last 30 minutes, plus known road closures. Every ping compares that ETA with the time the state needs it. A projected miss raises an alert to FEMA and the state while the truck is still moving, so there is time to expedite or re-source.'],
 ['How does it pick a warehouse?','1. List every distribution center and staging base with the item. 2. Count only free stock: on hand, minus loads already promised to other orders for the rest of the plan, minus a 20% reserve at each distribution center. 3. Take the nearest source that can fill the whole order. 4. Reserve balancing: if that nearest distribution center is below 55% of its normal stock and another is above 70%, can fill it and still arrive by the due time, the fuller center ships, so no center is drained. 5. If nothing can arrive by the due time, ship from the best source and tell the state the expected arrival when the order is placed. 6. If no single source has enough, split across the nearest sources and tell the state what is left unfilled. Every order shows this table under "Why this warehouse".'],
 ['How does it know what is in each warehouse?','Warehouse receipts and shipments (EDI 940/945), vendor ship notices (EDI 856) and signed proofs of delivery update stock the moment they happen. Short or damaged loads come off the receiving site\'s stock and open a reconciliation.'],
 ['When does it reorder?','When a distribution center falls below 38% of normal stock, a purchase order goes to the contract vendor, sized back to 75%. Staging bases are refilled every 8 hours based on their stock and the last 12 hours of loads they sent out.'],
 ['What if a connected system goes down?','Messages queue and retry, and staff can key in an order or receipt by hand. The System tab shows the health of each feed. During the parallel run the current system stays the system of record.']];
 K.sheet.open(`<div class="sh-title"><div class="t">How ReliefChain decides</div><div class="s">The rules behind what you see in this exercise</div></div>`,`<div class="list">${Q.map(q=>`<div class="li" style="align-items:flex-start"><div class="grow"><div class="t">${q[0]}</div><div class="sub" style="margin-top:4px;line-height:1.5">${q[1]}</div></div></div>`).join('')}</div>`)}
function openTemplates(){openSheetRender=null;const T=[
  ['Pre-landfall staging','Released at a declaration, in waves until 10 h before landfall',stgRange(),36*0+ORD.filter(o=>o.tmpl==='Pre-landfall staging'&&o.created<=now).length],
  ['Point of distribution daily','Every 6 h once a site opens','Per site: meals 1-2 truckloads, water 1-3; cots and generator kits for the first days',ORD.filter(o=>o.tmpl==='Point of distribution daily'&&o.created<=now).length],
  ['Burn-rate replenishment','Every 8 h, sized from each base’s stock and the last 12 h of loads it sent out','Meals and water (and cots and generator kits in the first two days) from distribution centers to staging bases',ORD.filter(o=>o.tmpl==='Burn-rate replenishment'&&o.created<=now).length],
  ['Critical facilities power','On state request','Generator kits for hospitals, water plants and shelters',ORD.filter(o=>o.tmpl==='Critical facilities power'&&o.created<=now).length]];
  K.sheet.open(`<div class="sh-title"><div class="t">Order templates</div><div class="s">Pre-approved with the states, so a declaration turns into orders in seconds</div></div>`,
  `<div class="list">${T.map(t=>`<div class="li" style="cursor:default"><div class="ic">${icon('file')}</div><div class="grow"><div class="t">${t[0]}</div><div class="sub">${t[1]}</div><div class="sub" style="color:var(--ink2)">${t[2]}</div></div><div class="r"><b class="num">${t[3]}</b><div class="tiny mut">${t[3]===1?'order':'orders'} so far</div></div></div>`).join('')}</div>`)}

/* ---------------- orders view ---------------- */
let ordFilter='all',ordQ='',ordLimit=40,ordSort={k:'t',d:-1};
K.seg($('#ordSeg'),v=>{ordFilter=v;ordLimit=40;renderOrders()});
$('#q').addEventListener('input',e=>{ordQ=e.target.value.toLowerCase();ordLimit=40;renderOrders()});
const wide=()=>innerWidth>=900;
function ordRows(){const vis=ORD.filter(o=>o.created<=now).map(o=>({o,s:ordStatus(o,now)}));
  const f=vis.filter(({o,s})=>(ordFilter==='all'||(ordFilter==='attn'&&needsAttn(o,s))||(ordFilter==='moving'&&(s.k==='moving'||s.k==='loading'))||(ordFilter==='done'&&s.k==='pod'))&&(!ordQ||(o.id+' '+o.to.n+' '+(STATE_NAME[o.to.st]||'')+' '+o.to.st+' '+COM[o.c].n+' '+o.tmpl+' '+(o.mission||'')+' '+o.src.map(x=>x.d.n).join(' ')).toLowerCase().includes(ordQ)));
  return{vis,f}}
function renderOrders(){const {vis,f}=ordRows();
  const key={t:x=>x.o.created,id:x=>x.o.id,c:x=>x.o.c,q:x=>x.o.c*1e9+x.o.qty,to:x=>x.o.to.n,st:x=>x.o.to.st,s:x=>(x.s.late?0:x.s.k==='arrived'?1:x.s.k==='moving'||x.s.k==='loading'?2:3),eta:x=>x.s.k==='pod'?podTime(x.o):x.o.lastArr};
  if(wide())f.sort((a,b)=>{const A=key[ordSort.k](a),B=key[ordSort.k](b);return(A>B?1:A<B?-1:0)*ordSort.d});
  else f.sort((a,b)=>{const r=x=>needsAttn(x.o,x.s)?0:x.s.k==='moving'||x.s.k==='loading'?1:2;return r(a)-r(b)||b.o.created-a.o.created});
  const qv=vis.filter(({o})=>!ordQ||(o.id+' '+o.to.n+' '+(STATE_NAME[o.to.st]||'')+' '+o.to.st+' '+COM[o.c].n+' '+o.tmpl+' '+(o.mission||'')+' '+o.src.map(x=>x.d.n).join(' ')).toLowerCase().includes(ordQ));const cnt={all:qv.length,attn:qv.filter(x=>needsAttn(x.o,x.s)).length,moving:qv.filter(x=>x.s.k==='moving'||x.s.k==='loading').length,done:qv.filter(x=>x.s.k==='pod').length};
  $$('#ordSeg button').forEach(b=>{b.innerHTML=b.textContent.replace(/\d+$/,'').trim()+`<span class="c">${cnt[b.dataset.v]}</span>`});
  $('#ordSub').innerHTML=`<span>${vis.length} orders since the declaration · ${clockLabel(now)} </span><span class="ordbtns"><button class="btn ghost sm" data-go="templates">${icon('file')}Templates</button><button class="btn ghost sm dk-only" id="csv">${icon('file')}Export CSV</button></span>`;
  const more=f.length>ordLimit?`<button class="btn blk" id="more" style="border-radius:0;border:0;border-top:1px solid var(--line)">Show ${Math.min(40,f.length-ordLimit)} more of ${f.length-ordLimit}</button>`:'';
  const shown=f.slice(0,ordLimit);
  if(wide()){const H=[['id','Order'],['c','Commodity'],['q','Quantity'],['to','To'],['st','State'],['s','Status'],['eta','ETA / signed']];
    $('#ordList').innerHTML=`<table class="otab"><thead><tr>${H.map(h=>`<th data-sort="${h[0]}">${h[1]}${ordSort.k===h[0]?(ordSort.d>0?' ↑':' ↓'):''}</th>`).join('')}<th>From</th></tr></thead><tbody>${shown.length?'':'<tr><td colspan="8" class="empty">No orders match.</td></tr>'}${shown.map(({o,s})=>{const sp=statusPill(o,s);return `<tr data-oid="${o.id}" class="${s.late?'late':''}"><td class="mono">${o.id}</td><td><span class="c${o.c}">${icon(COM[o.c].ic,'c'+o.c)}</span> ${COM[o.c].n}</td><td class="num">${o.c===3?int(o.qty):fmt(o.qty)}</td><td>${o.to.n}</td><td>${o.to.st}</td><td><span class="pill ${sp.p}">${sp.l}</span></td><td class="num">${s.k==='pod'?clockLabel(podTime(o)):clockLabel(o.lastArr)}</td><td class="mut">${o.src.map(x=>x.d.n.replace(' staging base','').replace(' DC','')).join(' + ')}</td></tr>`}).join('')}</tbody></table>${more}`}
  else $('#ordList').innerHTML=(shown.map(x=>orderRow(x.o)).join('')||'<div class="empty">No orders match.</div>')+more;
  const m=$('#more');if(m)m.onclick=()=>{ordLimit+=40;renderOrders()};
  $('#csv').onclick=()=>{const rows=[['order','commodity','quantity','to','state','status','created','eta','due','source','mission']].concat(f.map(({o,s})=>[o.id,COM[o.c].n,o.qty,o.to.n,o.to.st,statusPill(o,s).l,clockLabel(o.created),clockLabel(o.lastArr),clockLabel(o.due),o.src.map(x=>x.d.n).join(' + '),o.mission||'']));
    const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([rows.map(r=>r.map(v=>'"'+String(v).replace(/"/g,'""')+'"').join(',')).join('\n')],{type:'text/csv'}));a.download='reliefchain-orders-sample.csv';document.body.appendChild(a);a.click();a.remove();K.toast(`Exported ${f.length} orders`,'file')}}
$('#ordList').addEventListener('click',e=>{const th=e.target.closest('th[data-sort]');if(th){const k=th.dataset.sort;ordSort=ordSort.k===k?{k,d:-ordSort.d}:{k,d:k==='t'?-1:1};renderOrders()}});

/* ---------------- inventory view ---------------- */
let curDC=null;
function invRow(i,v,cap){const on=Math.max(0,v.on[i]),al=v.al[i],tr=v.tr[i],tot=Math.max(cap,on+tr);const avail=Math.max(0,on-al);const low=on<cap*0.38;const rs=low&&curDC&&POS.some(p=>p.dc===curDC&&p.c===i&&p.t<=now&&poState(p).l!=='Received');
  return `<div class="crow"><div class="row sb"><span>${icon(COM[i].ic,'c'+i)} ${COM[i].n}</span><span><b>${i===3?int(on):fmt(on)}</b> <span class="mut">on hand</span>${low?(rs?' <span class="pill acc">Restocking</span>':' <span class="pill warn">Low</span>'):''}</span></div><div class="sbar"><i style="width:${avail/tot*100}%;background:${COM[i].col}"></i><i style="width:${Math.min(al,on)/tot*100}%;background:${COM[i].col}66"></i><i style="width:${tr/tot*100}%;background:repeating-linear-gradient(45deg,${COM[i].col}55 0 3px,transparent 3px 6px)"></i></div><div class="row sb tiny mut" style="margin-top:4px"><span>${i===3?int(avail):fmt(avail)} free</span><span>${i===3?int(al):fmt(al)} allocated</span><span>${i===3?int(tr):fmt(tr)} on trucks</span></div></div>`}
function poState(p){const a=asnOf(p);if(!a)return{p:'warn',l:'Awaiting ship notice'};const arr=p.trucksLive().filter(x=>x.arr<=now).length,n=p.trucksLive().length;if(arr>=n)return{p:'ok',l:'Received'};if(p.trucksLive().some(x=>x.dep<=now))return{p:'acc',l:`${arr} of ${n} truck${n>1?"s":""} in`};return{p:'acc',l:'Ship notice in'}}
POS.forEach(p=>p.trucksLive=()=>p.user||p.trucks);
function poRow(p){const ps=poState(p),a=asnOf(p);return `<div class="li" style="cursor:default"><div class="ic c${p.c}">${icon(COM[p.c].ic,'c'+p.c)}</div><div class="grow"><div class="t"><span class="nw">${p.id}</span> · ${COM[p.c].n}</div><div class="sub">${fmtQ(p.c,p.loads*COM[p.c].unit)} · ${p.loads} truckload${p.loads>1?'s':''} to ${SITE[p.dc].n}</div>${a?`<div class="eta" style="color:var(--ok)">Ship notice in · first arrival ${clockLabel(a.first)}${a.auto?'':' · sent by you'}</div>`:`<div class="eta mut">Issued ${clockLabel(p.t)}</div>`}${a?`<span class="pill ${ps.p} ph-only" style="margin-top:6px">${ps.l}</span>`:''}</div>${a?`<span class="pill ${ps.p} dk-only">${ps.l}</span>`:`<button class="btn sm pri" data-asn="${p.id}">Ship notice</button>`}</div>`}
let invOpen=false;document.addEventListener('toggle',e=>{if(e.target.classList&&e.target.classList.contains('replen'))invOpen=e.target.open},true);
function renderInv(){
  const po=POS.filter(p=>p.t<=now).slice().reverse();
  const openPO=po.filter(p=>poState(p).l!=='Received').length;$('#invTop').innerHTML=po.length?`<details class="replen" ${invOpen?'open':''}><summary><span class="ic">${icon('bolt')}</span><span class="grow"><b>${openPO?`${openPO} restock order${openPO>1?'s':''} in progress`:'All restock orders received'}</b><span>Sent to vendors automatically below 38% of normal stock</span></span>${icon('chev')}</summary><div class="list" style="margin-top:8px">${po.slice(0,4).map(p=>{const ps=poState(p);return `<div class="li" style="cursor:default"><div class="ic c${p.c}">${icon(COM[p.c].ic,'c'+p.c)}</div><div class="grow"><div class="t">${SITE[p.dc].n}: ${COM[p.c].n.toLowerCase()} below reorder point</div><div class="sub">${p.id} · ${p.loads} truckload${p.loads>1?'s':''} from ${p.vendor} · ${clockLabel(p.t)}</div><span class="pill ${ps.p} ph-only" style="margin-top:6px">${ps.l}</span></div><span class="pill ${ps.p} dk-only">${ps.l}</span></div>`}).join('')}</div></details>`:`<div class="card" style="margin-bottom:12px"><div class="row">${icon('check','c3')}<div class="grow small">All centers are above their reorder points. Replenishment orders go to contract vendors automatically when one drops below.</div></div></div>`;
  $('#invDCs').innerHTML=DCS.map(d=>{const v=invAt(d.id,now);const burn=allTrucks().filter(x=>x.from.id===d.id&&x.c===0&&x.dep>now-24&&x.dep<=now).reduce((a,x)=>a+x.q,0);const dos=burn?v.on[0]/burn:null;const low=v.on[0]<inv0[d.id][0]*0.38;
    const pill=dos!=null?`<span class="pill ${dos<2?'warn':'ok'}">${dos.toFixed(1)} days of meals</span>`:low?'<span class="pill warn">Meals low</span>':'<span class="pill">No meals shipped in 24 h</span>';
    return `<div class="card dc"><div class="row sb"><div><h3>${d.n}</h3><div class="tiny mut">${d.st} · ${(n=>n+(n===1?' order':' orders'))(ORD.filter(o=>o.src.some(s=>s.d.id===d.id)&&o.created<=now).length)} filled</div></div>${pill}</div>${(curDC=d.id,COM.map((c,i)=>invRow(i,v,inv0[d.id][i])).join(''))}</div>`}).join('');curDC=null;
  $('#invSBs').innerHTML=SBS.map(b=>{const v=sbAt(b.id,now);return `<div class="li"><div class="ic">${icon('box')}</div><div class="grow"><div class="t">${b.n}</div><div class="sub" style="margin-top:4px;display:flex;flex-wrap:wrap;gap:4px 14px">${COM.map((c,i)=>`<span><span style="color:${c.col}">●</span> ${c.n} <b class="num">${i===3?int(Math.max(0,v.on[i])):fmt(Math.max(0,v.on[i]))}</b>${v.inb[i]>0?` <span class="mut">+${i===3?int(v.inb[i]):fmt(v.inb[i])} on trucks</span>`:''}</span>`).join('')}</div></div></div>`}).join('');
  const kits=DCS.reduce((a,d)=>{const v=invAt(d.id,now);return a+Math.max(0,v.on[3]-v.al[3])},0);
  $('#kits').innerHTML=`<div class="card"><div class="row"><div class="ic c3" style="width:38px;height:38px;border-radius:10px;display:grid;place-items:center">${icon('bolt','c3')}</div><div class="grow"><b>Generator kit, 60 kW</b><div class="small mut">Stored and ordered as one item. One order line ships all 5 parts together.</div></div><div style="text-align:right"><div class="big" style="font-size:22px">${int(kits)}</div><div class="tiny mut">free at the centers</div></div></div><div class="toggle" style="margin-top:12px"><span class="tg">Generator</span><span class="tg">Fuel bladder</span><span class="tg">Cable set</span><span class="tg">Light tower</span><span class="tg">Install packet</span></div></div>
  <div class="legend" style="margin:12px 2px"><span><b style="background:#8aa"></b>Free</span><span><b style="background:#8aa6"></b>Allocated to an order</span><span><b style="background:repeating-linear-gradient(45deg,#8aa8 0 2px,transparent 2px 4px)"></b>On trucks</span></div>`}

/* ---------------- portals ---------------- */
let portMode='LA';
function portSeg(v){portMode=v;$$('#portSeg button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));renderPortal()}
K.seg($('#portSeg'),v=>{portMode=v;renderPortal()});
function renderPortal(){const el=$('#portal');
  if(portMode!=='vendor'){const st=portMode;const la=ORD.filter(o=>o.to.st===st&&o.created<=now).map(o=>({o,s:ordStatus(o,now)}));
    const wait=la.filter(x=>x.s.k==='arrived'),way=la.filter(x=>x.s.k==='moving'||x.s.k==='loading').sort((a,b)=>a.o.lastArr-b.o.lastArr),got=la.filter(x=>x.s.k==='pod').sort((a,b)=>podTime(b.o)-podTime(a.o));
    const row=(x,btn)=>`<div class="li" data-oid="${x.o.id}"><div class="ic c${x.o.c}">${icon(COM[x.o.c].ic,'c'+x.o.c)}</div><div class="grow"><div class="t">${fmtQ(x.o.c,x.o.qty)}</div><div class="sub">${x.o.to.n} · ${x.o.trucks.length} truck${x.o.trucks.length>1?'s':''} · <span class="nw">${x.o.mission}</span></div><div class="eta" ${x.s.late?'style="color:var(--bad)"':''}>${etaText(x.o,x.s)}</div></div>${btn?`<button class="btn sm pri" data-recv="${x.o.id}">Receive</button>`:''}</div>`;
    el.innerHTML=`<div class="card" style="margin-bottom:12px"><div class="row"><div class="ic" style="width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--accbg);color:var(--acc2)">${icon('users')}</div><div class="grow"><b>${STATE_NAME[st]} state logistics</b><div class="small mut">Sample sign-in · sees only ${STATE_NAME[st]}</div></div><button class="btn sm pri" data-go="request">${icon('plus')}Request</button></div></div>
    <div class="portgrid"><div><div class="sec"><h3>Waiting for your signature</h3><span class="tiny mut">${wait.length}</span></div><div class="list">${wait.map(x=>row(x,1)).join('')||`<div class="empty">No loads waiting. Next arrival ${way[0]?clockLabel(way[0].o.lastArr):'not scheduled yet'}.<br><button class="btn sm" style="margin-top:10px" data-go="sign">Skip ahead to the next arrival</button></div>`}</div>
    <div class="sec"><h3>On the way</h3><span class="tiny mut">${way.length}</span></div><div class="list">${way.slice(0,8).map(x=>row(x)).join('')||'<div class="empty">Nothing in transit.</div>'}</div></div>
    <div><div class="sec"><h3>Received</h3><span class="tiny mut">${got.length}</span></div><div class="list">${got.slice(0,8).map(x=>row(x)).join('')||'<div class="empty">No signed deliveries yet.</div>'}</div></div></div>`}
  else{const pos=POS.filter(p=>p.t<=now).slice().reverse();const recv=pos.filter(p=>poState(p).l==='Received').length;
    el.innerHTML=`<div class="card" style="margin-bottom:12px"><div class="row"><div class="ic" style="width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--warnbg);color:var(--warn)">${icon('box')}</div><div class="grow"><b>${VNAME}</b><div class="small mut">Sample vendor sign-in · sees only its own orders</div></div></div></div>
    <div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-bottom:4px">${[['Open orders',pos.length-recv],['Delivered',recv],['Ship notices due',pos.filter(p=>!asnOf(p)).length]].map(x=>`<div class="card" style="padding:12px"><div class="tiny mut">${x[0]}</div><div class="big" style="font-size:22px">${x[1]}</div></div>`).join('')}</div>
    <div class="sec"><h3>Purchase orders</h3><span class="tiny mut">ship notice due within 4 h</span></div><div class="list">${pos.map(poRow).join('')||`<div class="empty">No orders yet. The first one is issued when a center drops below its reorder point (${clockLabel(REORDER_T)}).<br><button class="btn sm" style="margin-top:10px" data-go="vendor">Skip ahead</button></div>`}</div>
    <div class="card" style="margin-top:12px"><div class="small ink2">Carriers post truck GPS through an API; parcel shipments pull tracking from carrier feeds. Ship notices and bills of lading arrive by this portal or EDI 856.</div></div>`}}
$('#portal').addEventListener('click',e=>{const r=e.target.closest('[data-recv]');if(r){e.stopPropagation();openReceive(ORD.find(o=>o.id===r.dataset.recv));return}const a=e.target.closest('[data-asn]');if(a){e.stopPropagation();openASN(POS.find(p=>p.id===a.dataset.asn))}},true);
function openReceive(o){openSheetRender=null;const n=o.trucks.length;let rec=o.qty,dmg=0,cmTouched=false;const step=o.c===3?1:o.c===2?100:o.c===1?1000:1080;const Q=v=>o.c===3?int(v):fmt(v);
  const sh=K.sheet.open(`<div class="sh-title"><div class="t">Receive delivery</div><div class="s">${o.id} · ${o.to.n} · ${o.mission}</div></div>`,
  `<div class="card"><div class="row"><div class="ic c${o.c}" style="width:40px;height:40px;border-radius:10px;display:grid;place-items:center">${icon(COM[o.c].ic,'c'+o.c)}</div><div class="grow"><b>${fmtQ(o.c,o.qty)} expected</b><div class="small mut">${n} truck${n>1?'s':''} · ${[...new Set(o.trucks.map(t=>t.carrier))].join(', ')}</div></div></div></div>
  <div class="card" style="margin-top:12px;padding-top:4px;padding-bottom:4px"><div class="field"><span>Good condition</span><div class="qty"><button data-q="rec" data-d="-1" aria-label="Less">−</button><span id="vRec" class="num"></span><button data-q="rec" data-d="1" aria-label="More">+</button></div></div><div class="field"><span>Damaged</span><div class="qty"><button data-q="dmg" data-d="-1" aria-label="Less">−</button><span id="vDmg" class="num"></span><button data-q="dmg" data-d="1" aria-label="More">+</button></div></div><div class="field"><span id="lShort" class="mut">Short</span><b id="vShort" class="num"></b></div></div>
  <div id="discNote" style="margin-top:12px"></div>
  <div class="row sb small" style="margin:4px 2px 6px"><span class="mut">Sign with your finger</span><button class="btn ghost sm" id="sigAuto">Use sample signature</button></div>
  <canvas class="sig" id="sig"></canvas>
  <div class="toggle" style="margin:12px 0 0"><button class="on" data-tg="seal">Seals intact</button><button class="on" data-tg="cm" id="tgCm">Count matches bill of lading</button><button data-tg="ph" id="tgPh">Photos attached</button></div>
  <button class="btn ok blk" id="sigGo" style="margin-top:12px" disabled>${icon('pen')}Sign for ${n} load${n>1?'s':''}</button>
  <p class="tiny mut" style="text-align:center;margin:8px 0 0">Signing closes the order, updates inventory and sends the receipt to the state's records.</p>`);
  const upd=()=>{const sh_=Math.max(0,o.qty-rec-dmg);$('#vRec').textContent=Q(rec);$('#vDmg').textContent=Q(dmg);$('#vShort').textContent=Q(sh_);$('#vShort').style.color=sh_?'var(--warn)':'';
    if(!cmTouched)$('#tgCm').classList.toggle('on',sh_===0);
    $('#discNote').innerHTML=(sh_||dmg)?`<div class="card" style="margin-bottom:12px;border-color:rgba(255,181,71,.4);padding:10px 12px"><div class="row small">${icon('alert')}<span>${[sh_?Q(sh_)+' short':'',dmg?Q(dmg)+' damaged':''].filter(Boolean).join(', ')}. Signing opens a discrepancy for reconciliation; only ${Q(rec)} counts as delivered.</span></div></div>`:''};upd();
  sh.addEventListener('click',e=>{const q=e.target.closest('[data-q]');if(q){const d=+q.dataset.d*step;if(q.dataset.q==='rec')rec=K.clamp(rec+d,0,o.qty-dmg);else{dmg=K.clamp(dmg+d,0,o.qty);if(rec+dmg>o.qty)rec=o.qty-dmg}upd()}const tg=e.target.closest('[data-tg]');if(tg){tg.classList.toggle('on');if(tg.dataset.tg==='cm')cmTouched=true}});
  const pad=K.sigpad($('#sig'));const go_=$('#sigGo');const gate=()=>{if(!$('#tgPh'))return;const needPh=dmg>0&&!$('#tgPh').classList.contains('on');go_.disabled=pad.len<40||needPh;go_.innerHTML=needPh?`${icon('alert')}Attach photos of the damage first`:pad.len<40?`${icon('pen')}Sign above to enable`:`${icon('pen')}Sign for ${n} load${n>1?'s':''}`};$('#sig').addEventListener('sig',gate);$('#sigAuto').onclick=()=>pad.auto();sh.addEventListener('click',()=>setTimeout(gate,0));gate();
  go_.onclick=()=>{const short=o.qty-rec-dmg;const sealBad=!sh.querySelector('[data-tg=seal]').classList.contains('on');const bolBad=!short&&!$('#tgCm').classList.contains('on');const txt=[short?fmtQ(o.c,short)+' short':'',dmg?fmtQ(o.c,dmg)+' damaged':'',sealBad?'seal broken on arrival':'',bolBad?'count does not match bill of lading':''].filter(Boolean).join(', ');const flag=!!txt;
    STATE.signed[o.id]=now;STATE.podInfo[o.id]={by:`${STATE_NAME[o.to.st]} site lead (you)`,txt,rec};
    if(flag)STATE.disc.push({oid:o.id,c:o.c,short,dmg,t:now,txt,src:o.src[0].d.n,to:o.to.id,toType:o.to.type});
    STATE.extraAlerts.push({t:now,kind:flag?'warn':'ok',msg:`POD signed for ${o.id} at ${o.to.n}${flag?`: ${txt}. Discrepancy opened for reconciliation.`:'. Count matched.'}`});buildHist();dirty=true;
    K.sheet.body(`<div class="okmark">${icon('check')}</div><h2 style="text-align:center;margin:0 0 4px;font-size:20px">Delivery received</h2><p class="small mut" style="text-align:center;margin:0 0 16px">Receipt POD-${o.id.slice(4)} · ${clockLabel(now)}</p>
    <dl class="kv card"><dt>Order</dt><dd>${o.id} ${flag?'closed with discrepancy':'closed'}</dd><dt>Received</dt><dd>${fmtQ(o.c,rec)}</dd>${flag?`<dt>Issue</dt><dd style="color:var(--warn)">${txt}</dd>`:''}${dmg?`<dt>Damaged</dt><dd style="color:var(--warn)">${fmtQ(o.c,dmg)}</dd>`:''}${short?`<dt>Short</dt><dd style="color:var(--warn)">${fmtQ(o.c,short)}</dd>`:''}<dt>Signed by</dt><dd>${STATE_NAME[o.to.st]} site lead</dd><dt>Sent to</dt><dd>State records, FEMA logistics, carrier</dd></dl>
    ${flag?`<div class="card" style="margin-top:12px;border-color:rgba(255,181,71,.35)"><div class="row">${icon('alert')}<div class="small">Discrepancy opened. The carrier and ${o.src[0].d.n} are asked to confirm counts; it shows in Needs attention until reconciled.</div></div></div>`:''}
    <button class="btn blk" style="margin-top:14px" data-close2>Done</button>`);
    K.sheet.el.querySelector('[data-close2]').onclick=()=>K.sheet.close()}}
function openRequest(){openSheetRender=null;const st=portMode.length===2?portMode:'LA';const sites=[...PODS,...SBS].filter(s=>s.st===st);let si=0,c=1,loads=2,pri='Urgent';
  const sh=K.sheet.open(`<div class="sh-title"><div class="t">Request supplies</div><div class="s">${STATE_NAME[st]} · goes to FEMA logistics as a resource request</div></div>`,
  `<div class="card"><div class="small mut" style="margin-bottom:6px">Deliver to</div><div class="toggle" id="rqSite">${sites.map((s,i)=>`<button data-i="${i}" class="${i===0?'on':''}">${s.n.replace(' staging base',' staging')}</button>`).join('')}</div>
   <div class="small mut" style="margin:14px 0 6px">What</div><div class="toggle" id="rqC">${COM.map((x,i)=>`<button data-i="${i}" class="${i===1?'on':''}">${x.n}</button>`).join('')}</div>
   <div class="field" style="margin-top:10px"><span>Truckloads</span><div class="qty"><button data-l="-1" aria-label="Fewer">−</button><span id="rqL" class="num"></span><button data-l="1" aria-label="More">+</button></div></div>
   <div class="field"><span>Quantity</span><b id="rqQ" class="num"></b></div>
   <div class="small mut" style="margin:10px 0 6px">Priority</div><div class="toggle" id="rqP"><button>Routine</button><button class="on">Urgent</button><button>Life safety</button></div></div>
   <button class="btn pri blk" id="rqGo" style="margin-top:14px">${icon('zap')}Submit request</button><p class="tiny mut" style="text-align:center;margin:8px 0 0">ReliefChain picks the source, books trucks and shows the ETA right away.</p>`);
  const qty=()=>c===3?loads*2:loads*COM[c].unit;const upd=()=>{$('#rqL').textContent=loads;$('#rqQ').textContent=fmtQ(c,qty())};upd();
  sh.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const g=b.parentElement.id;if(g==='rqSite'||g==='rqC'||g==='rqP'){$$('button',b.parentElement).forEach(x=>x.classList.toggle('on',x===b));if(g==='rqSite')si=+b.dataset.i;if(g==='rqC')c=+b.dataset.i;if(g==='rqP')pri=b.textContent;upd()}if(b.dataset.l){loads=K.clamp(loads+ +b.dataset.l,1,12);upd()}});
  $('#rqGo').onclick=()=>{const to=sites[si];const o=newOrder('req',to,c,qty(),now,pri==='Life safety'?8:pri==='Urgent'?14:24,'State request');o.by=`${STATE_NAME[st]} state logistics (you) · ${pri.toLowerCase()}`;
    // live sourcing from free stock right now
    const sbOK=true;const U0=c===3?2:COM[c].unit,flo=v=>Math.max(0,Math.floor(v/U0)*U0);
    const dcFree=d=>{let m=Infinity;for(let tt=now;tt<=T1+0.01;tt+=1){const v=invAt(d.id,tt);m=Math.min(m,v.on[c]-v.al[c])}return flo(m-inv0[d.id][c]*0.2)};
    const sbFree=b=>{let m=Infinity;for(let tt=now;tt<=T1+0.01;tt+=1)m=Math.min(m,sbAt(b.id,tt).on[c]);return flo(m)};
    const cands=DCS.map(d=>({d,km:km(d,to),h:driveH(d,to),av:dcFree(d)})).concat(sbOK?SBS.filter(b=>b!==to).map(b=>({d:b,km:km(b,to),h:driveH(b,to),av:sbFree(b),sb:true})):[]).sort((a,b)=>a.km-b.km);
    o.cands=cands.map(x=>({id:x.d.id,n:x.d.n,mi:mi(x.km),h:x.h,av:x.av}));const U=c===3?2:COM[c].unit;const one=cands.find(x=>x.av>=o.qty);
    if(one){o.src=[{d:one.d,q:o.qty}];o.pick=one.d.id;o.why=one===cands[0]?`Closest source with enough free stock right now: ${one.d.n}, ${mi(one.km)} mi, about ${Math.round(one.h*10)/10} h by road.`:`${cands[0].d.n} is closer but has ${cands[0].av?'only '+fmtQ(c,cands[0].av):'none'} free beyond what it has committed${cands[0].sb?'':' and its reserve'}. ${one.d.n} can fill it in one shipment (${mi(one.km)} mi).`}
    else{let left=o.qty;for(const x of cands){if(left<=0)break;const q=Math.min(left,Math.floor(x.av/U)*U);if(q<=0)continue;o.src.push({d:x.d,q});left-=q}
      if(left>0){o.short=left;o.qty-=left}
      if(!o.src.length){K.toast('No free '+COM[c].n.toLowerCase()+' anywhere right now. Vendor restock is on the way.','alert');ORD.pop();return}
      o.split=o.src.length>1;o.pick=o.src.map(x=>x.d.id).join(' + ');o.why=(o.src.length>1?`No single source had ${fmtQ(c,o.qty+(o.short||0))}. Split across ${o.src.map(x=>x.d.n+' ('+fmtQ(c,x.q)+')').join(' and ')}.`:`Only ${o.src[0].d.n} had free stock: ${fmtQ(c,o.src[0].q)}.`)+(o.short?(()=>{const po=POS.filter(p=>p.c===c&&p.trucks.length&&Math.max(...p.trucks.map(x=>x.arr))>now).sort((a,b)=>a.closedAt-b.closedAt)[0];return ` The other ${fmtQ(c,o.short)} could not be filled now; ${STATE_NAME[st]} is told to resubmit${po?` once ${po.id} restocks ${SITE[po.dc].n} (${clockLabel(po.closedAt)})`:' after the next vendor restock'}.`})():'')}
    const held=to.type==='pod'&&now<7;const t0=held?7.5:now+(pri==='Life safety'?0.6:1.2);if(held)o.why+=' Dispatch is held until winds at the coast drop below 40 mph.';if(held)o.due=Math.max(o.due,t0+Math.max(...o.src.map(x=>driveH(x.d,to)))+3);
    let k=0;for(const sr of o.src){const n=Math.ceil(sr.q/COM[c].unit);for(let j=0;j<n;j++,k++){const dep=t0+j*0.3,dur=driveH(sr.d,to);const tr={id:'TRK-'+(9000+STATE.extraTrucks.length),o,from:sr.d,to,c,q:Math.min(COM[c].unit,sr.q-j*COM[c].unit),dep,dur,arr:dep+dur,delay:0,carrier:CARR[k%5],bend:0.1};STATE.extraTrucks.push(tr);o.trucks.push(tr)}}
    finishOrder(o);o.autoPod=null;refreshTrucks();if(o.lastArr>o.due){o.lateAt=now;o.late=true;o.noOnTime=true;STATE.extraAlerts.push({t:now+0.01,kind:'bad',msg:`${o.id}: fastest delivery (${clockLabel(o.lastArr)}) misses the ${pri.toLowerCase()} due time (${clockLabel(o.due)}). State notified; expedite or a closer source may help.`,oid:o.id,attn:true,until:o.lastArr})}
    if(o.short)STATE.extraAlerts.push({t:now+0.02,kind:'warn',msg:`${o.id}: ${fmtQ(c,o.short)} of ${STATE_NAME[st]}'s request could not be filled from free stock. State notified to resubmit after vendor restock.`,oid:o.id,attn:true,keep:true,until:now+24});STATE.extraAlerts.push({t:now,kind:'acc',msg:`${o.id}: ${STATE_NAME[st]} requested ${fmtQ(c,o.qty)} for ${to.n} (${pri.toLowerCase()}). Sourced from ${o.src.map(x=>x.d.n).join(" + ")}; ETA ${clockLabel(o.lastArr)}.`,oid:o.id});buildHist();dirty=true;
    openOrder(o)}}
function openASN(p){openSheetRender=null;let nT=p.loads,bol=false,fShown=0;const leg=driveH(VEND,SITE[p.dc]);
  const sh=K.sheet.open(`<div class="sh-title"><div class="t">Advance ship notice</div><div class="s">${p.id} · ${VNAME} → ${SITE[p.dc].n}</div></div>`,
  `<div class="card"><div class="field"><span>Trucks</span><div class="qty"><button data-n="-1" aria-label="Fewer">−</button><span id="aN" class="num"></span><button data-n="1" aria-label="More">+</button></div></div><div class="field"><span>${COM[p.c].n} on this notice</span><b id="aQ" class="num"></b></div><div class="field"><span>First arrival</span><b id="aF" class="num"></b></div></div>
   <div id="aWarn"></div>
   <div class="card" style="margin-top:12px"><div class="row">${icon('file')}<div class="grow small" id="bol">Bill of lading <span style="color:var(--warn)">required</span></div><button class="btn sm" id="bolBtn">Attach</button></div></div>
   <button class="btn pri blk" id="asnGo" style="margin-top:14px" disabled>Send ship notice</button><p class="tiny mut" style="text-align:center;margin:8px 0 0">Trucks appear on the map as soon as they depart.</p>`);
  const upd=()=>{$('#aN').textContent=nT;$('#aQ').textContent=fmtQ(p.c,nT*COM[p.c].unit);$('#aF').textContent=clockLabel((fShown=now+0.6+leg));const d=nT-p.loads;
    $('#aWarn').innerHTML=d?`<div class="card" style="margin-top:12px;border-color:rgba(255,181,71,.4);padding:10px 12px"><div class="row small">${icon('alert')}<span>${d<0?`Short-ships the order by ${-d} truckload${d<-1?'s':''}. The balance is reissued to the vendor as a new purchase order.`:`Over the order by ${d} truckload${d>1?'s':''}. Needs approval from the contracting officer before it ships.`}</span></div></div>`:'';
    $('#asnGo').disabled=!bol||d>0;$('#asnGo').textContent=d>0?'Over the order: needs approval first':!bol?'Attach the bill of lading to send':'Send ship notice'};upd();
  sh.addEventListener('click',e=>{const b=e.target.closest('[data-n]');if(b){nT=K.clamp(nT+ +b.dataset.n,1,p.loads+6);upd()}});
  $('#bolBtn').onclick=()=>{bol=true;$('#bol').innerHTML=`<b>BOL-${p.id.slice(3)}.pdf</b> <span class="mut">· 214 KB</span>`;$('#bolBtn').textContent='Replace';upd()};
  $('#asnGo').onclick=()=>{p.trucks.forEach(x=>x.cancel=true);const o=p.o;const user=[];
    const d0=Math.max(now+0.6,fShown-leg);for(let k=0;k<nT;k++){const dep=d0+k*0.25;const tr={id:'VND-'+(800+k),o,from:VEND,to:SITE[p.dc],c:p.c,q:COM[p.c].unit,dep,dur:leg,arr:dep+leg,delay:0,carrier:VNAME+' fleet',bend:0.12,vendor:true};STATE.extraTrucks.push(tr);user.push(tr)}
    p.user=user;if(nT<p.loads){const rest=p.loads-nT,qU=p.c===3?2:COM[p.c].unit;const np={id:'PO-'+(poSeq++),t:now,dc:p.dc,c:p.c,loads:rest,vendor:VNAME,autoAsn:now+4,trucks:[],follow:p.id};const o2={id:np.id,kind:'vendor',to:SITE[p.dc],c:p.c,qty:rest*qU,created:now,due:now+30,trucks:[],src:[{d:VEND,q:rest*qU}]};np.o=o2;
      for(let k=0;k<rest;k++){const dep=np.autoAsn+1+k*0.3;const tr={id:'VND-'+(900+k),o:o2,from:VEND,to:SITE[p.dc],c:p.c,q:qU,dep,dur:leg,arr:dep+leg,delay:0,carrier:VNAME+' fleet',bend:-0.1,vendor:true};STATE.extraTrucks.push(tr);o2.trucks.push(tr);np.trucks.push(tr)}
      np.trucksLive=()=>np.user||np.trucks;POS.push(np);STATE.extraAlerts.push({t:now+0.01,kind:'warn',msg:`${p.id} short-shipped by ${rest} truckload${rest>1?'s':''}. Balance reissued as ${np.id}; ship notice due by ${clockLabel(np.autoAsn)}.`,po:np.id,attn:true,until:np.autoAsn})}
    refreshTrucks();
    STATE.asn[p.id]={id:'ASN-'+(5000+(+p.id.slice(3))%1000),n:nT,first:user[0].arr,t:now};
    STATE.extraAlerts.push({t:now,kind:'ok',msg:`Ship notice ${STATE.asn[p.id].id} received for ${p.id}: ${nT} truck${nT>1?'s':''} to ${SITE[p.dc].n}, first arrival ${clockLabel(user[0].arr)}.`});buildHist();dirty=true;
    K.sheet.body(`<div class="okmark">${icon('check')}</div><h2 style="text-align:center;margin:0 0 4px;font-size:20px">Ship notice sent</h2><p class="small mut" style="text-align:center;margin:0 0 16px">${STATE.asn[p.id].id} · ${nT} truck${nT>1?'s':''} · first arrival ${clockLabel(user[0].arr)}</p><button class="btn pri blk" id="seeMap">${icon('pin')}Watch the trucks on the map</button>`);
    $('#seeMap').onclick=()=>{K.sheet.close();(go('live'),topMap());const d=SITE[p.dc];mv.fit([Math.min(VEND.x,d.x)-40,Math.min(VEND.y,d.y)-50,Math.max(VEND.x,d.x)+40,Math.max(VEND.y,d.y)+50]);setPlay(true)}}}

/* ---------------- system view ---------------- */
function renderSys(){const t=now;const k=kp;
  const act=allTrucks().filter(x=>x.dep<=t&&x.arr>t).length;
  const rate=(lo,hi)=>Math.round(lo+(hi-lo)*Math.min(1,k.users/640));
  const hist=(fn)=>{const a=[];for(let i=24;i>=0;i--)a.push(fn(t-i));return a};
  const lastPO=POS.filter(p=>p.t<=t).slice(-1)[0];
  const ifs=[
   {ic:'file',n:'WebEOC',d:'State resource requests in, mission status out',m:`${ORD.filter(o=>o.created>t-1&&o.created<=t).length+rate(2,8)} msgs/h`,s:hist(x=>ORD.filter(o=>o.created>x-1&&o.created<=x).length+1)},
   {ic:'pin',n:'Carrier GPS API',d:'Truck positions from 5 carriers, every 60 s',m:(t>=FEED_OUT.t0&&t<FEED_OUT.t1)?`4 of 5 carriers live`:`${int(act)} trucks reporting`,warn:(t>=FEED_OUT.t0&&t<FEED_OUT.t1)?`Ridgeline feed down; positions estimated`:null,s:hist(x=>allTrucks().filter(y=>y.dep<=x&&y.arr>x).length)},
   {ic:'sync',n:'EDI 856 / 940 / 945',d:'Ship notices and warehouse orders with vendors',m:`${Math.round(allTrucks().filter(y=>y.dep>t-3&&y.dep<=t).length/3)} docs/h`,s:hist(x=>allTrucks().filter(y=>y.dep>x-1&&y.dep<=x).length),warn:lastPO&&t>lastPO.t&&t<lastPO.t+2?`2 retries to ${VNAME}, recovered`:''},
   {ic:'shield',n:'DLA GEX',d:'Requisitions to Defense Logistics Agency',m:`${rate(0,6)} msgs/h`,s:hist(x=>(hash('dla'+Math.floor(x))%5)*(x>-46?1:0))},
   {ic:'box',n:'Sunflower',d:'Accountable property: generators, kits',m:`synced ${1+(((Math.floor(t*6)%14)+14)%14)} min ago`,s:hist(x=>allTrucks().filter(y=>y.c===3&&y.dep>x-1&&y.dep<=x).length)},
   {ic:'layers',n:'Financial system',d:'Obligations and receipts for reconciliation',m:`${(()=>{const v=(ORD.filter(o=>{const p=podTime(o);return p!=null&&p>t-3&&p<=t}).length+ORD.filter(o=>o.created>t-3&&o.created<=t).length)/3;return v<1&&v>0?'<1':Math.round(v)})()} postings/h`,s:hist(x=>ORD.filter(o=>{const p=podTime(o);return p!=null&&p>x-1&&p<=x}).length)}];
  const rec=ORD.filter(o=>o.created>t-24&&o.created<=t).length+allTrucks().filter(x=>x.arr>t-24&&x.arr<=t).length+ORD.filter(o=>{const p=podTime(o);return p!=null&&p>t-24&&p<=t}).length;
  const held=STATE.disc.filter(d=>d.t>t-24&&d.t<=t).length+ORD.filter(o=>o.lastArr>t-24&&o.lastArr<=t&&o.lastArr-o.due>2).length;const pct=rec?(rec-held)/rec*100:100;
  $('#sys').innerHTML=`
  <div class="sysgrid"><div>
  <div class="sec" style="margin-top:4px"><h3>Interfaces</h3><span class="pill ok live"><span class="d"></span>${ifs.filter(x=>!x.warn).length} of ${ifs.length} healthy</span></div>
  <div class="list ifc">${ifs.map(x=>`<div class="li"><div class="ic" style="color:${x.warn?'var(--warn)':'var(--ok)'}">${icon(x.warn?'alert':x.ic)}</div><div class="grow"><div class="t" style="font-size:13.5px">${x.n}</div><div class="sub">${x.warn||x.d}</div></div><div class="r"><div class="small num">${x.m}</div>${K.spark(x.s,x.warn?'#ffb547':'#2fd08a').replace('class="sp"','class="sp" style="width:84px;height:24px"')}</div></div>`).join('')}</div>
  <div class="sec"><h3>Parallel run vs current system</h3><span class="tiny mut">records from the last 24 h</span></div>
  <div class="card"><div class="row" style="gap:16px"><svg class="ring" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.5" fill="none" stroke="var(--line)" stroke-width="4"/><circle cx="18" cy="18" r="15.5" fill="none" stroke="var(--ok)" stroke-width="4" stroke-dasharray="${Math.min(pct,98.5)*0.974} 100" transform="rotate(-90 18 18)" stroke-linecap="butt"/></svg><div class="grow"><div class="big">${pct.toFixed(held?1:0)}%</div><div class="small ink2">${int(rec)} orders, deliveries and receipts compared · ${int(rec-held)} match${held?` · <span style="color:var(--warn)">${held} held for review</span>`:''}</div></div></div><p class="small mut" style="margin:10px 0 0">Held records are count discrepancies or timing differences; each is reviewed with FEMA. The current system stays the system of record until each region's records match for two event periods in a row.</p></div>
  <div class="sec"><h3>Access and records</h3></div>
  <div class="grid" style="grid-template-columns:1fr 1fr">${[['shield','PIV / CAC sign-in'],['users','Separate views for FEMA, states and vendors'],['file','Full audit trail on every change'],['check','Section 508 accessible']].map(x=>`<div class="card row" style="padding:12px">${icon(x[0])}<span class="small" style="font-weight:600">${x[1]}</span></div>`).join('')}</div>
  </div><div>
  <div class="sec" style="margin-top:22px"><h3>Load against FEMA's targets</h3></div>
  <div class="card"><div class="row sb small"><span>Concurrent users on this storm</span><b class="num">${int(k.users)}</b></div><div class="gauge" style="margin:10px 0 24px"><i style="width:${k.users/1000*100}%"></i><div class="mk" style="left:20%"><span>200</span></div><div class="mk" style="left:40%"><span>400</span></div><div class="mk" style="left:99.5%"><span style="transform:translateX(-100%)">1,000</span></div></div><div class="gkey">FEMA threshold 200 · objective 400 · load-tested to 1,000</div>
  <div class="row sb small"><span>Transactions in this storm, 24 h <span class="mut">(orders, dispatches, receipts, ship notices)</span></span><b class="num">${int(k.tx)}</b></div><div class="gauge" style="margin:10px 0 24px"><i style="width:${Math.min(100,k.tx/10000*100)}%;background:linear-gradient(90deg,#2fd08a,#7cf2c0)"></i><div class="mk" style="left:50%"><span>5,000</span></div><div class="mk" style="left:99.5%"><span style="transform:translateX(-100%)">10,000</span></div></div><div class="gkey">FEMA threshold 5,000 · objective 10,000</div>
  <p class="small mut" style="margin:0">This exercise is one storm served by three centers. At its peak it reaches about 370 users, above the 200 threshold and under the 400 objective; across all of FEMA logistics, about 846 people sign in on a normal day (FEMA's estimate). The system is load-tested before go-live at 1,000 concurrent users and above 10,000 transactions a day, and app servers add capacity automatically as users sign in.</p></div>
  <div class="sec"><h3>Audit log</h3></div>
  <div class="list feed">${allAlerts().slice(0,3).map(a=>{const u=/you|by you|\(you\)/.test(a.msg)||STATE.extraAlerts.includes(a);return `<div class="it ${a.kind}"><div class="bar"></div><div class="grow"><div class="m">${a.msg}</div><div class="w">${clockLabel(a.t)} · ${u?'User action':'System'}</div></div></div>`}).join('')}</div>
  </div></div>
  <p class="tiny mut" style="margin:14px 2px">Sample data. Interface names show the kinds of systems this console connects to; there are no live connections. Targets are from FEMA's RFI Amendment 0001 answers. The real network has more distribution centers than the three in this exercise.</p>`}

/* ---------------- routing + loop ---------------- */
function topMap(){window.scrollTo(0,0);document.querySelectorAll('.view,.main,main,.wrap,#v-live').forEach(e=>{e.scrollTop=0})}
const go=K.tabs(id=>{curTab=id;dirty=true;if(id==='live')setTimeout(()=>mv.resize(),0)});
function renderPanels(){applyExp();kp=kpis(now);evtCard(now);
  tl.value=now;tl.style.setProperty('--p',((now-T0)/(T1-T0)*100)+'%');$('#clock').textContent=clockLabel(now);$('#hlabel').textContent=hLabel(now);
  if(curTab==='live'){renderKPIs();renderFeeds()}else{renderFeeds()}
  if(curTab==='orders')renderOrders();if(curTab==='inv')renderInv();if(curTab==='portal')renderPortal();if(curTab==='sys')renderSys();
  if(openSheetRender&&K.sheet.isOpen())openSheetRender()}
function loop(ts){const dt=Math.min(0.1,(ts-lastTs)/1000||0);lastTs=ts;storyTick(ts);
  if(playing){now=Math.min(T1,now+dt*speed*0.9);if(now>=T1)setPlay(false);dirty=true}
  applyExp();if(curTab==='live'||mv.target)mv.frame();
  if(dirty&&ts-lastPanel>(playing?350:60)){lastPanel=ts;dirty=false;renderPanels()}
  requestAnimationFrame(loop)}
buildHist();setPlay(false);
const params=new URLSearchParams(location.search);
if(params.has('t')){now=+params.get('t');if(now>-48)declared=true}
$('#intro').classList.add('off');if(!params.has('nointro')&&!params.has('t'))setTimeout(startStory,500);
$('#start').onclick=()=>declare();
$('#intro').addEventListener('click',e=>{if(e.target.id==='intro')$('#intro').classList.add('off')});
if(params.has('play'))setPlay(true);
renderPanels();requestAnimationFrame(loop);

/* ---------------- story opening: plays by itself, one idea per shot ---------------- */
const boxLL=(a,b)=>{const p=P(...a),q=P(...b);return[Math.min(p[0],q[0]),Math.min(p[1],q[1]),Math.max(p[0],q[0]),Math.max(p[1],q[1])]};
let story=null;
function pickHero(){const c=[];
  for(const o of ORD){if(o.kind!=='pod'||o.lateAt==null||o.lateAt<9||o.lateAt>24||o.noOnTime)continue;
    const lt=o.trucks.slice().sort((a,b)=>b.arr-a.arr)[0];if(lt.arr<o.due+0.6||lt.dep>o.lateAt-0.2)continue;
    const tf=o.lateAt+1.2;let ok=true;for(const x of o.trucks){if(x.arr<=tf)continue;const st=Math.max(tf,x.dep),cut=Math.min((x.arr-st)*.3,2);if(x.arr-cut>o.due-0.15)ok=false}
    if(ok)c.push({o,lt,tf,sc:(o.to.id==='NOLA'?0:4)+(o.c===1?0:1)})}
  return c.sort((a,b)=>a.sc-b.sc||a.o.lateAt-b.o.lateAt)[0]||null}
function storyShots(){
  const H=pickHero();
  const sh=[
   {t0:-48.4,t1:-48.4,d:5,box:boxLL([-99,23.2],[-80.5,37.5]),cap:'Hurricane Tobin is two days from the Gulf Coast.',sub:'Louisiana, Mississippi and Alabama will need food, water and power.'},
   {t0:-48.4,t1:-44,d:5.5,box:boxLL([-99,23.2],[-80.5,37.5]),cap:'FEMA declares an emergency.',sub:'ReliefChain turns saved plans into supply orders in seconds.',go:()=>{declared=true}},
   {t0:-44,t1:-22,d:6,box:boxLL([-98.5,29.2],[-83.6,34.6]),cap:'Hundreds of trucks head for bases near the coast.',sub:'Each moving dot is one truck, tracked live by GPS.'},
   {t0:-22,t1:3,d:5.5,box:boxLL([-93.6,27.6],[-86.6,32.6]),cap:'Landfall near Houma, Louisiana.',sub:'Trucks wait at the bases until the winds drop.'}];
  if(H){const {o,lt,tf}=H,a=lt.from,b=lt.to,box=boxLL([Math.min(a.lon,b.lon)-0.9,Math.min(a.lat,b.lat)-0.7],[Math.max(a.lon,b.lon)+0.9,Math.max(a.lat,b.lat)+0.7]);
    const what=`${int(lt.q)} ${COM[o.c].u==='L'?'liters of water':COM[o.c].u}`,where=o.to.n.replace(' POD',' distribution point'),fromN=a.n.replace(' staging base','').replace(' DC','');
    const t0=lt.dep+0.03;
    const late0=lt.arr-o.due;story_hero={o,lt,snap:o.trucks.map(x=>[x,x.arr,x.dur,x.arr0,x.arrE]),lateAt:o.lateAt,late:o.late,autoPod:o.autoPod,lastArr:o.lastArr,nAl:null};
    sh.push({t0,t1:o.lateAt-0.05,d:6,box,cap:`Follow one truck: ${what} for the ${where}.`,sub:`It left ${fromN} at ${hm(lt.dep)}. People are waiting for it by ${hm(o.due)}.`,go:()=>{selTruck=lt;focusO=o}});
    sh.push({t0:o.lateAt-0.05,t1:tf-0.05,d:6.5,box,cap:`It falls behind. It will arrive ${durTxt(late0)} late.`,sub:'ReliefChain sees it on GPS and warns FEMA and the state while the truck is still on the road.',go:()=>{selTruck=lt;focusO=o}});
    sh.push({t0:tf,t1:tf+1.4,d:6.5,box,cap:'FEMA taps Expedite. The carrier says yes.',sub:'',go:()=>{selTruck=lt;focusO=o;now=tf;story_hero.nAl=STATE.extraAlerts.length;expedite(o);const n=o.lastArr;story.shots[story.i].sub=`New arrival ${hm(n)}, before the ${hm(o.due)} deadline. The state is told automatically.`;K.toast&&K.toast(`Carrier accepted · new ETA ${hm(n)}`)}});
    sh.push({t0:0,t1:0,d:7.5,box:boxLL([b.lon-0.9,b.lat-0.55],[b.lon+0.9,b.lat+0.55]),top:true,cap:'It arrives on time. The site signs for it on a phone.',sub:'Short or damaged loads are recorded on the spot.',go:()=>{selTruck=null;focusO=null;const sh0=story.shots[story.i];sh0.t0=sh0.t1=now=o.lastArr+0.15;dirty=true;openReceive(o);setTimeout(()=>{if(K.sheet.el)K.sheet.el.scrollTo({top:1e4,behavior:'smooth'})},700);setTimeout(()=>{const q=$('#sigAuto');q&&q.click()},2200)},end:()=>{if(K.sheet.isOpen())K.sheet.close()}})}
  sh.push({t0:31,t1:96,d:6.5,box:boxLL([-99,23.2],[-80.5,37.5]),cap:'',sub:'',fin:true});
  return sh}
let story_hero=null,focusO=null;
function undoHero(){const h=story_hero;if(!h)return;story_hero=null;delete STATE.exp[h.o.id];for(const [x,arr,dur,a0,aE] of h.snap){x.arr=arr;x.dur=dur;if(a0==null)delete x.arr0;else x.arr0=a0;if(aE==null)delete x.arrE;else x.arrE=aE}
  h.o.lateAt=h.lateAt;h.o.late=h.late;h.o.autoPod=h.autoPod;h.o.lastArr=h.lastArr;if(h.nAl!=null)STATE.extraAlerts.length=h.nAl;buildHist();dirty=true}
function finStats(){const k=kpis(96);const n=ORD.filter(o=>o.kind!=='vendor').reduce((a,o)=>a+o.trucks.length,0);return{n,on:Math.round(k.ontime*100)}}
function startStory(){if(K.sheet.isOpen())K.sheet.close();undoHero();go('live');const fs0=finStats();story={shots:storyShots(),i:-1,st:0,fs:fs0};document.body.classList.add('story');$('#intro').classList.add('off');setPlay(false);playing=false;
  mv._pad=mv.opt.pad;setTimeout(()=>{mv.resize();mv.opt.pad=mv.w<700?[64,18,190,18]:[60,40,150,40];nextShot()},60)}
function nextShot(){const S0=story.shots[story.i];if(S0&&S0.end)S0.end();story.i++;const sh=story.shots[story.i];if(!sh){endStory(true);return}story.st=performance.now();now=sh.t0;dirty=true;mv.fit(sh.box);sh.go&&sh.go();
  const fs=sh.fin?story.fs:null;
  $('#stCap').innerHTML=sh.fin?`Four days later: ${int(fs.n)} truckloads delivered, ${fs.on}% on time, every one signed for.`:sh.cap;$('#stSub').textContent=sh.fin?'Every number here is sample data from a fictional storm.':sh.sub;
  $('#stDots').innerHTML=story.shots.map((x,j)=>`<i class="${j<story.i?'done':j===story.i?'on':''}"><b style="animation-duration:${x.d}s"></b></i>`).join('');
  const c=$('#stCard');c.classList.toggle('top',!!sh.top);c.classList.remove('in');void c.offsetWidth;c.classList.add('in')}
function storyTick(ts){if(!story)return;const sh=story.shots[story.i];if(!sh)return;const f=Math.min(1,(ts-story.st)/(sh.d*1000));if(sh.t1!==sh.t0){now=sh.t0+(sh.t1-sh.t0)*K.ease(Math.min(1,f*1.08));dirty=true}if(f>=1)nextShot()}
function endStory(done){if(!story)return;const sh=story.shots[story.i];if(sh&&sh.end)sh.end();story=null;focusO=null;undoHero();document.body.classList.remove('story');mv.opt.pad=mv._pad||mv.opt.pad;selTruck=null;
  setTimeout(()=>{mv.resize();mv.fit(defaultBox())},60);now=30;declared=true;dirty=true;$('#end').classList.add('on')}
$('#stSkip').onclick=()=>endStory(false);
$('#endGo').onclick=()=>{$('#end').classList.remove('on')};
$('#endAgain').onclick=()=>{$('#end').classList.remove('on');startStory()};
$('#end').addEventListener('click',e=>{if(e.target.id==='end')$('#end').classList.remove('on')});
$('#mlegend').addEventListener('click',e=>{if(e.target.closest('.lgkey'))$('#mlegend').classList.toggle('open');else $('#mlegend').classList.remove('open')});
window.RC={startStory,endStory,get story(){return story},get now(){return now},set now(v){now=v;dirty=true},go,tryIt,openOrder:id=>openOrder(ORD.find(o=>o.id===id)),ORD,setPlay,mv,renderPanels};
})();

