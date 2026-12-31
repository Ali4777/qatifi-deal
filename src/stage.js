/* خمس طاولات بخلفيات متحركة. الإحداثيات على صورة 1800×1120، والسماء ترسم ورا الصورة والمؤثرات قدامها */
const STG=[['maj','المجلس'],['sea','الكورنيش'],['camp','المخيم'],['farm','المزرعة'],['city','سطح البرج']];
class Stage{
 constructor(el,home){this.el=el;this.home=home;el.innerHTML='<canvas class="sky"></canvas><div class="room"></div><canvas class="fx"></canvas>';this.sky=el.children[0].getContext('2d');this.room=el.children[1];this.fx=el.children[2].getContext('2d');this.P=[];this.t=0;this.k=null;
  this.raf=n=>{this.id=requestAnimationFrame(this.raf);if(n-(this.n||0)<33)return;const d=Math.min(.1,(n-(this.n||n))/1000);this.n=n;this.t+=d;this.paint(d)}}
 set(i){const k=STG[i]?.[0]||'maj';if(this.k===k)return;this.k=k;this.P=[];this.el.dataset.s=k;const r=Stage.rnd(7);this.S=Array.from({length:150},()=>[r()*1800,r()*330,r()*1.6+.5,r()*6.28]);this.size()}
 static rnd(s){return()=>(s=(s*16807)%2147483647)/2147483647}
 size(){const W=this.el.clientWidth,H=this.el.clientHeight;if(!W)return;const nar=W<900&&this.home,s=nar?Math.max(W/1800,H*2.05/1120):Math.max(W/1800,H/1120),x=(W-1800*s)/2,y=nar?-H*.05:0;this.room.style.backgroundSize=`${1800*s}px ${1120*s}px`;this.room.style.backgroundPosition=`${x}px ${y}px`;
  const q=Math.min(1,1000/W)*(W<760?1.3:1);for(const c of[this.sky,this.fx]){c.canvas.width=W*q;c.canvas.height=H*q;c.setTransform(s*q,0,0,s*q,x*q,y*q)}this.paint(0)}
 run(on){const still=!on||Stage.off||matchMedia('(prefers-reduced-motion:reduce)').matches;if(still){cancelAnimationFrame(this.id);this.id=0;if(on)this.size()}else if(!this.id){this.n=0;this.size();this.id=requestAnimationFrame(this.raf)}}
 paint(d){if(!this.k)return;const a=this.sky,b=this.fx;b.save();b.setTransform(1,0,0,1,0,0);b.clearRect(0,0,b.canvas.width,b.canvas.height);b.restore();this[this.k](a,b,this.t,d)}
 grad(c,h,...s){const g=c.createLinearGradient(0,0,0,h);s.forEach(([o,k])=>g.addColorStop(o,k));c.fillStyle=g;c.fillRect(0,0,1800,h)}
 glow(c,x,y,r,k,a=1){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,k);g.addColorStop(1,k.slice(0,7)+'00');c.globalAlpha=a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.globalAlpha=1}
 cloud(c,x,y,s,k,a){const K=Stage.cl=Stage.cl||{};let z=K[k];if(!z){z=K[k]=document.createElement('canvas');z.width=340;z.height=170;const q=z.getContext('2d'),r=Stage.rnd(k.length*31+k.charCodeAt(2));for(let i=0;i<46;i++){const u=r()*2-1,R=(22+r()*26)*(1-Math.abs(u)*.45),X=170+u*112,Y=112-r()*44*(1-u*u)-R*.25,g=q.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,k+'66');g.addColorStop(.55,k+'38');g.addColorStop(1,k+'00');q.fillStyle=g;q.fillRect(X-R,Y-R,2*R,2*R)}}c.globalAlpha=Math.min(1,a*1.25);c.drawImage(z,x-170*s,y-85*s,340*s,170*s);c.globalAlpha=1}
 stars(c,t){for(const[x,y,r,p]of this.S){c.globalAlpha=.35+.6*Math.abs(Math.sin(t*.7+p));c.fillStyle='#fff';c.fillRect(x,y,r*1.7,r*1.7)}c.globalAlpha=1}
 bird(c,x,y,s,t,k){const w=Math.sin(t*7)*9*s;c.strokeStyle=k;c.lineWidth=3*s;c.beginPath();c.moveTo(x-20*s,y-w);c.quadraticCurveTo(x-8*s,y-6*s,x,y);c.quadraticCurveTo(x+8*s,y-6*s,x+20*s,y-w);c.stroke()}
 moon(c,x,y,r){this.glow(c,x,y,r*4,'#dfe8ff',.35);c.fillStyle='#f4f1dc';c.beginPath();c.arc(x,y,r,0,7);c.fill();c.fillStyle='#0c1434';c.beginPath();c.arc(x+r*.45,y-r*.2,r*.85,0,7);c.fill()}
 /* ذرات: x y vx vy عمر لون حجم */
 parts(c,d,add){this.P=this.P.filter(p=>(p.l-=d)>0);for(const p of this.P){p.x+=p.vx*d;p.y+=p.vy*d;c.globalAlpha=Math.min(1,p.l/p.L*1.6)*p.a;c.fillStyle=p.k;c.beginPath();c.arc(p.x,p.y,p.r,0,7);c.fill()}c.globalAlpha=1;add?.()}
 puff(o){this.P.push({vx:0,vy:0,a:1,r:2,k:'#fff',...o,L:o.l})}
 maj(a,b,t,d){for(const[x,y]of[[300,250],[620,250],[1180,250],[1500,250]])this.glow(b,x,y,210,'#ffb45a',.10+.05*Math.sin(t*2.3+x));
  this.parts(b,d,()=>{if(this.P.length<46&&Math.random()<.5)this.puff({x:Math.random()*1800,y:200+Math.random()*600,vx:8-Math.random()*16,vy:-5-Math.random()*12,l:7,r:1.4+Math.random()*2.2,a:.5,k:'#ffe2a8'})})}
 boat(c,x,y,s,dir=1){c.save();c.translate(x,y);c.scale(s*dir,s);c.fillStyle='#4a2614';c.beginPath();c.moveTo(-62,-8);c.quadraticCurveTo(-30,16,30,14);c.quadraticCurveTo(58,8,76,-22);c.quadraticCurveTo(40,-4,-62,-8);c.fill();c.fillRect(2,-104,4,104);c.fillStyle='#fff3dc';c.beginPath();c.moveTo(48,-126);c.quadraticCurveTo(34,-60,-46,-14);c.quadraticCurveTo(-26,-70,48,-126);c.fill();c.fillStyle='#e9cfa5';c.beginPath();c.moveTo(48,-126);c.quadraticCurveTo(34,-60,-46,-14);c.quadraticCurveTo(-2,-52,48,-126);c.fill();c.restore()}
 sea(a,b,t){this.grad(a,284,[0,'#39417f'],[.45,'#b8678a'],[.78,'#f59a6c'],[1,'#ffd694']);this.glow(a,1240,238,330,'#fff0b8',.85);a.fillStyle='#fff3cf';a.beginPath();a.arc(1240,238,44,0,7);a.fill();
  for(const[x,y,s,v]of[[200,90,1.1,7],[900,60,.8,5],[1500,120,1,6],[600,150,.6,4]])this.cloud(a,(x+t*v)%2100-150,y,s,'#ffd9c4',.42);
  const g=a.createLinearGradient(0,284,0,600);g.addColorStop(0,'#f2a57c');g.addColorStop(.25,'#5a7fa0');g.addColorStop(1,'#134c6b');a.fillStyle=g;a.fillRect(0,284,1800,836);
  for(let i=0;i<24;i++){const y=290+i*i*.62,w=26+i*7,o=(t*(10+i*2)*(i%2?1:-1)+i*137)%(w*3.2);a.globalAlpha=.16+.12*Math.sin(t*1.5+i);a.fillStyle=i%3?'#ffe6bf':'#bfe9f5';for(let x=-w*3+o;x<1850;x+=w*3.2){a.beginPath();a.ellipse(x,y+Math.sin(t*1.2+x*.01+i)*3,w,1.4+i*.16,0,0,7);a.fill()}}
  for(let i=0;i<16;i++){a.globalAlpha=.35+.3*Math.sin(t*3+i*2);a.fillStyle='#fff2c4';a.fillRect(1240-(18+i*3)+Math.sin(t*2+i)*8,288+i*14,36+i*6,3)}a.globalAlpha=1;
  const bob=i=>Math.sin(t*1.1+i)*4;this.boat(a,(t*11+300)%2200-200,352+bob(1),.62);this.boat(a,1950-(t*8+500)%2200,322+bob(2),.42,-1);this.boat(a,(t*16+1300)%2300-250,420+bob(3),1);
  for(let i=0;i<5;i++)this.bird(a,(t*(34+i*4)+i*330)%2000-100,120+i*26+Math.sin(t+i)*16,.9-i*.08,t+i,'#fff7ea');
  for(const x of[430,662,1138,1370])this.glow(b,x,268,95,'#ffcf87',.42+.06*Math.sin(t*3+x))}
 fire(c,x,y,t,s=1){this.glow(c,x,y-30*s,190*s,'#ff8a2a',.5+.12*Math.sin(t*11)+.07*Math.sin(t*23));for(const[w,h,k]of[[34,104,'#ff5a1acc'],[25,78,'#ff9a26e6'],[14,48,'#ffe07af2']])for(let j=-1;j<2;j++){const f=h*s*(1+.22*Math.sin(t*(9+j*2)+j*2+w)),q=x+j*w*.55*s,l=Math.sin(t*6+j*3)*9*s;c.fillStyle=k;c.beginPath();c.moveTo(q-w*.5*s,y);c.bezierCurveTo(q-w*.7*s,y-f*.45,q+l*.4,y-f*.6,q+l,y-f*(j?.72:1));c.bezierCurveTo(q+w*.3*s+l*.4,y-f*.6,q+w*.75*s,y-f*.4,q+w*.5*s,y);c.fill()}}
 camp(a,b,t,d){this.grad(a,620,[0,'#050a20'],[.35,'#152457'],[.62,'#3d3f74'],[1,'#5a4a6a']);this.glow(a,900,70,700,'#5f7bd8',.16);this.stars(a,t);this.moon(a,330,92,34);
  const q=t%8;if(q<.9){const x=1500-q*620,y=30+q*170;const g=a.createLinearGradient(x,y,x+170,y-46);g.addColorStop(0,'#fff');g.addColorStop(1,'#ffffff00');a.strokeStyle=g;a.lineWidth=3;a.beginPath();a.moveTo(x,y);a.lineTo(x+170,y-46);a.stroke()}
  for(const x of[355,1443])this.fire(b,x,512,t+x,1);for(const x of[572,788,1012,1205])this.glow(b,x,288,86,'#ffb45a',.4+.12*Math.sin(t*5+x));
  this.parts(b,d,()=>{if(this.P.length<40)for(const x of[355,1443])if(Math.random()<.35)this.puff({x:x+Math.random()*40-20,y:470,vx:Math.random()*30-15,vy:-60-Math.random()*70,l:1.4+Math.random(),r:1.6+Math.random()*1.6,k:'#ffb04a'})})}
 farm(a,b,t,d){this.grad(a,460,[0,'#4f9fe0'],[.6,'#a9d8f5'],[1,'#e9f6f4']);this.glow(a,330,60,420,'#fff7cf',.8);
  for(const[x,y,s,v]of[[100,110,1.3,9],[760,70,1,7],[1250,140,1.5,11],[1650,60,.9,6]])this.cloud(a,(x+t*v)%2200-200,y,s,'#ffffff',.88);
  for(let i=0;i<4;i++)this.bird(a,1900-(t*(40+i*5)+i*420)%2050,90+i*30+Math.sin(t*.8+i)*14,.8,t*.9+i,'#33485c');
  for(let i=0;i<26;i++){b.globalAlpha=Math.max(0,Math.sin(t*2+i*1.9))*.8;b.fillStyle='#fff';b.fillRect((i*71+20)%1800,508+(i%3)*4,20,2.4)}b.globalAlpha=1;
  for(let i=0;i<3;i++){const x=300+i*600+Math.sin(t*.5+i*2)*170,y=600+Math.sin(t*.9+i)*50,w=Math.abs(Math.sin(t*11+i))*11+3;b.fillStyle=['#ffd23f','#ff8fb1','#fff'][i];b.beginPath();b.ellipse(x-w*.6,y,w,9,-.3,0,7);b.ellipse(x+w*.6,y,w,9,.3,0,7);b.fill()}
  this.parts(b,d,()=>{if(this.P.length<34&&Math.random()<.4)this.puff({x:Math.random()*1800,y:640*Math.random()+260,vx:18+Math.random()*16,vy:5-Math.random()*12,l:6,r:1.5+Math.random()*1.8,a:.7,k:'#fffbe0'})})}
 city(a,b,t,d){this.grad(a,520,[0,'#080a26'],[.5,'#2b2360'],[.8,'#7b3d78'],[1,'#d0708a']);this.stars(a,t);this.moon(a,1540,84,36);for(const[x,y,s,v]of[[300,190,1.2,8],[1200,230,1,6]])this.cloud(a,(x+t*v)%2200-200,y,s,'#8a6aa8',.32);
  const px=(t*60)%2600-200;a.fillStyle='#cfd8ff';a.fillRect(px,66,16,3);if(t%1<.2)this.glow(a,px,68,26,'#ff4a4a',1);
  this.parts(a,d,()=>{if(!this.nx||t>this.nx){this.nx=t+2.6+Math.random()*3;const x=250+Math.random()*1300,y=70+Math.random()*110,k=['#ffd45c','#7fe3ff','#ff8fd0','#a6ff9a'][Math.random()*4|0];for(let i=0;i<34;i++){const q=i/34*6.28,v=60+Math.random()*50;this.puff({x,y,vx:Math.cos(q)*v,vy:Math.sin(q)*v+14,l:1.7,r:2.4,k})}}});
  if(t%1.6<.8)this.glow(b,700,34,46,'#ff5a5a',.8);for(let i=0;i<26;i++){const x=40+i*69;this.glow(b,x,176+Math.abs(Math.sin(i*.55))*42,30,'#ffd9a0',.16+.22*Math.abs(Math.sin(t*1.3+i*1.7)))}}
}
