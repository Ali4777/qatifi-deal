const fs=require('fs');fs.writeFileSync('/tmp/e'+process.pid+'.js',fs.readFileSync('data.js','utf8')+fs.readFileSync('engine.js','utf8'));const {E,AI}=require('/tmp/e'+process.pid+'.js');
const [a,b,n,N,runs]=process.argv.slice(2).map(Number);AI.runs=runs||0;let w=0,t=0,c=0,mx=0;
for(let k=0;k<N;k++){const me=k%n,s=E.create(Array.from({length:n},(_,i)=>({name:''+i})),{need:3});let j=0;while(s.win==null&&j++<4000){const p=E.waiting(s)[0],t0=Date.now(),x=AI.move(s,p,p===me?a:b);if(p===me){const d=Date.now()-t0;t+=d;c++;mx=Math.max(mx,d)}if(E.act(s,p,x))throw Error(JSON.stringify(x))}if(s.win===me)w++}
console.log(`level ${a} vs ${n-1}x level ${b}: wins ${(w/N*100).toFixed(0)}% (fair ${(100/n).toFixed(0)}%) avg ${(t/c).toFixed(0)}ms max ${mx}ms`)
