const fs=require('fs');fs.writeFileSync('/tmp/e.js',['data.js','uien.js','lang.js','engine.js'].map(f=>fs.readFileSync(f,'utf8')).join('\n'));const {CARDS,E,AI,GK,MAGIC}=require('/tmp/e.js');
console.log('cards',CARDS.length,'lands',CARDS.filter(c=>c.k=='land').length);
function check(s){const P=s.P.flatMap(p=>[...p.hand,...p.bank,...Object.values(p.L).flat(),...Object.values(p.B).flat().map(b=>b.c),...Object.values(p.K),...(p.shc!=null?[p.shc]:[])]);const all=[...s.deck,...s.disc,...s.auc.map(u=>u.c),...P];
 if(all.length!==149||new Set(all).size!==149)throw Error('leak '+all.length+' '+s.log.slice(-4).map(l=>l.k).join('|'));for(const p of s.P)for(const g of [...Object.keys(p.B),...Object.keys(p.K)])if(!E.full(p,g))throw Error('bld '+g)}
const used={};
for(const [n,need,lim,lv] of [[2,6,0],[2,3,1],[3,3,0],[3,4,0],[4,3,0],[4,4,1],[5,3,0],[6,3,0],[6,4,0],[4,3,0,[3,2,1,1]]]){const N=250,T=[],W=Array(n).fill(0);let stuck=0,first=0;
 for(let k=0;k<N;k++){const s=E.create(Array.from({length:n},(_,i)=>({name:'P'+i})),{need,lim});const f=s.cur;let j=0;
  while(s.win==null&&j++<6000){const w=E.waiting(s)[0];if(w==null)throw Error('nobody '+JSON.stringify(s.pend));const a=AI.move(s,w,lv?lv[w]:3),e=E.act(s,w,a);if(e)throw Error(e+' '+JSON.stringify(a)+JSON.stringify(s.pend)+JSON.stringify(s.log.at(-1)));if(a.t=='play'||a.t=='re'){const q=a.as||a.r||CARDS[a.c]?.a||CARDS[a.c]?.k;used[q]=(used[q]||0)+1}if(a.use)used[a.use]=(used[a.use]||0)+1;check(s);if(j%9==0)JSON.stringify(E.view(s,0))}
  if(s.win==null){stuck++;continue}W[s.win]++;if(s.win===f)first++;T.push(s.turn/n)}
 T.sort((a,b)=>a-b);console.log(`players ${n} need ${need} lim ${lim} rounds med ${T[T.length>>1]?.toFixed(1)} p90 ${T[T.length*.9|0]?.toFixed(1)} wins ${W} first ${(first/N*100).toFixed(0)}% stuck ${stuck}`)}
console.log(JSON.stringify(used));console.log('never used',Object.keys(require('/tmp/e.js').NAMES).filter(k=>k[0]!='_'&&!used[k]&&!['dbl','silent','magic','copy'].includes(k)));
const r=n=>Math.floor(Math.random()*n),pk=a=>a[r(a.length)];let bad=0,good=0;
for(let k=0;k<200;k++){const s=E.create([1,2,3,4].map(i=>({name:''+i})),{need:4,lim:r(2)});for(let j=0;j<900&&s.win==null;j++){const me=r(4),p=s.P[me],w=E.waiting(s)[0];
  const a={t:pk(['bank','land','move','play','play','play','end','re','pass','pay','give','auc','bid']),c:pk([...p.hand,r(150)]),g:pk([...GK,'zz']),to:r(5),to2:r(5),as:pk(MAGIC),take:pk([...s.disc,...p.bank,...s.P.flatMap(p=>Object.values(p.L).flat()),1]),give:pk([1,...Object.values(p.L).flat()]),i:r(4),q:s.pend?.id,r:pk(['no','iron','rev','only','pass','stop','hold','norent','awake']),cards:[r(150)],ok:r(2),u:s.auc[0]?.id,amt:r(6)};if(r(3)==0)a.x=r(150);if(r(3)==0)a.sil=r(150);
  const b=JSON.stringify(s),e=E.act(s,me,a);if(e){bad++;if(JSON.stringify(s)!==b)throw Error('mutated '+e+JSON.stringify(a))}else good++;check(s);if(r(6)==0&&s.pend){E.expire(s,r(2));check(s)}if(j%4==0&&s.win==null){const w=E.waiting(s)[0];E.act(s,w,AI.move(s,w,3));check(s)}}}
console.log('fuzz bad',bad,'good',good)
