const ink=g=>GROUPS[g].ink||'#fff';
/* لون مميز لكل نوع أكشن: [الاسم، اللون، لون الكتابة فوقه] */
const TY={due:['مستحقات','#ff8a1f','#2a1200'],ref:['رفض','#ff3347','#fff'],est:['عقار','#17c37b','#04261a'],bld:['مبنى','#4b84ff','#fff'],mov:['حركية','#ffd02b','#2a2000'],jok:['جوكر','#b660ff','#fff'],rent:['إيجار','#14c8c4','#032625']};
const rentRow=g=>`<div class="rr">${GROUPS[g].r.map((r,i,a)=>`<span class="${i===a.length-1?'top':''}"><i>${i===a.length-1?t('كاملة'):i+1}</i><b>${r}</b></span>`).join('')}</div>`;
const lg=n=>n.length>19?' class="xx"':n.length>13?' class="xs"':n.length>9?' class="lg"':'';
const pic=(k,x='')=>`<div class="art a-${k}" ${x}></div>`;
function cardHTML(id,cls='',g){const c=CARDS[id];let b='',col='#10262b',ti='#fff',ac='';const val=c.v?`<em class="val">${c.v}</em>`:'';
 const face=(s,art,n,d)=>`${art}<div class="hd"><small>${s}</small></div>${val}<h4${lg(n)}>${n}</h4><div class="ft">${d}</div>`;
 if(c.k==='land'&&c.gs.length===1){const G=GROUPS[c.gs[0]];col=G.c;ti=ink(c.gs[0]);b=face(G.n,pic(c.gs[0]),c.n,`<p>${t('الإيجار بالمليون')}</p>${rentRow(c.gs[0])}`)}
 else if(c.k==='land'){col=GROUPS[g||c.gs[0]].c;b=`<div class="two">${c.gs.map((x,i)=>`<section style="background-color:${GROUPS[x].c};color:${ink(x)}" class="${g&&g!==x?'dim':''}">${pic(x)}<h4${lg(c.ns[i])}><small>${GROUPS[x].n}</small>${c.ns[i]}</h4>${rentRow(x)}</section>`).join('')}</div>${val}`}
 else if(c.k==='joker'){col=g?GROUPS[g].c:TY.jok[1];ac=g?'':' act';b=face(t('أي مجموعة'),pic('joker'),c.n,`<p>${DESC._joker}</p>`)}
 else if(c.k==='money'){col='#1c5b45';b=`${pic('m'+c.v)}<b class="big">${c.v}</b><h4>${M(c.v)}</h4>`}
 else if(c.k==='rent'){[,col,ti]=TY.rent;ac=' act';b=`<div class="art half2">${c.gs.map(x=>`<i class="a-${x}"></i>`).join('')}<b class="a-key"></b></div><div class="hd"><small>${t('إيجار')}</small></div>${val}<div class="pr">${c.gs.map(x=>`<span style="background:${GROUPS[x].c};color:${ink(x)}">${GROUPS[x].n}</span>`).join('')}</div><div class="ft"><p>${DESC._rent}</p></div>`}
 else if(c.k==='rentany'){[,col,ti]=TY.rent;ac=' act';b=face(t('إيجار'),pic('rentany'),c.n,`<p>${DESC._rentany}</p>`)}
 else{[,col,ti]=TY[c.ty];ac=' act';b=face(t(TY[c.ty][0]),pic(c.a),c.n,`<p>${DESC[c.a]}</p>`)}
 return`<div class="card k-${c.k}${ac} ${cls}" style="--c:${col};--t:${ti}">${b}</div>`}
const backHTML=(cls='')=>`<div class="card back ${cls}"><svg viewBox="0 0 57 82" preserveAspectRatio="none" aria-hidden="true"><rect width="57" height="82" style="fill:var(--bk1,#0b4f55)"/>${[...Array(9)].map((_,r)=>[...Array(6)].map((_,i)=>`<path d="M${i*11.4} ${r*10.25-5}l5.700 5.125-5.700 5.125-5.700-5.125z" style="fill:${(r+i)%2?'#fff':'var(--bk2,#e2483a)'}" opacity="${(r+i)%2?.08:.6}"/>`).join('')).join('')}<rect x="7" y="22" width="43" height="38" rx="4" style="fill:var(--bk3,#ffc928)"/></svg><b>${LANG==='en'?'QATIFI<br>DEAL':'قطيفي<br>ديل'}</b></div>`;
