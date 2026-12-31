/* الأونلاين: رسائل مشفرة برمز الغرفة تمر عبر وسيط MQTT عام (بدون حساب) */
const BROKERS=window.QD_BROKERS||['wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt'];
const enc=new TextEncoder(),dec=new TextDecoder();
class Mqtt{ // عميل MQTT 3.1.1 مصغر، QoS 0
 constructor(url,topics,onmsg,onstate){Object.assign(this,{url,topics,onmsg,onstate,up:false,wait:800});this.open()}
 str(s){const b=enc.encode(s);return[b.length>>8,b.length&255,...b]}
 pkt(h,body,extra){let n=body.length+(extra?extra.length:0),l=[];do{let b=n%128;n=n>>7;l.push(n?b|128:b)}while(n);const o=new Uint8Array(1+l.length+body.length+(extra?extra.length:0));o.set([h,...l,...body]);if(extra)o.set(extra,1+l.length+body.length);if(this.ws.readyState===1)this.ws.send(o)}
 open(){if(this.dead)return;let ws;try{ws=this.ws=new WebSocket(this.url,'mqtt')}catch(e){return}ws.binaryType='arraybuffer';let buf=new Uint8Array(0);
  ws.onopen=()=>this.pkt(0x10,[...this.str('MQTT'),4,2,0,30,...this.str('qd'+Math.random().toString(36).slice(2,14))]);
  ws.onmessage=e=>{const d=new Uint8Array(e.data),n=new Uint8Array(buf.length+d.length);n.set(buf);n.set(d,buf.length);buf=n;
   for(;;){let i=1,l=0,m=1,b;do{if(i>=buf.length)return;b=buf[i++];l+=(b&127)*m;m*=128}while(b&128);if(buf.length<i+l)return;const h=buf[0],p=buf.slice(i,i+l);buf=buf.slice(i+l);
    if(h>>4===2&&p[1]===0){this.pkt(0x82,[0,1,...this.topics.flatMap(t=>[...this.str(t),0])])}
    else if(h>>4===9){this.up=true;this.wait=800;clearInterval(this.pg);this.pg=setInterval(()=>this.pkt(0xC0,[]),12000);this.onstate()}
    else if(h>>4===3){const t=p[0]<<8|p[1];this.onmsg(dec.decode(p.slice(2,2+t)),p.slice(2+t+((h>>1&3)?2:0)))}}};
  ws.onclose=()=>{clearInterval(this.pg);this.up=false;this.onstate();if(!this.dead&&this.ws===ws)setTimeout(()=>this.open(),this.wait=Math.min(this.wait*1.7,12000))};ws.onerror=()=>{}}
 pub(t,bytes){if(this.up)this.pkt(0x30,this.str(t),bytes)}
 end(){this.dead=true;clearInterval(this.pg);try{this.ws.close()}catch(e){}}
}
const hex=b=>[...b].map(x=>x.toString(16).padStart(2,'0')).join('');
const rid=()=>hex(nacl.randomBytes(6));
const ABC='ACDEFGHJKMNPQRTUVWXY34679';
const newCode=()=>[...nacl.randomBytes(5)].map(b=>ABC[b%ABC.length]).join('');
const b64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)},un64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
class Room{ // sub: مواضيع الاستماع، cb(رسالة)
 constructor(code,me,host,cb,onstate){const h=nacl.hash(enc.encode('qatifi-deal5|k|'+code));this.key=h.slice(0,32);this.base='qtfdl/'+hex(nacl.hash(enc.encode('qatifi-deal5|t|'+code)).slice(0,10))+'/';this.seen=new Set();this.kp=nacl.box.keyPair();this.pk=b64(this.kp.publicKey);
  const on=(t,b)=>{let m;try{const o=nacl.secretbox.open(b.slice(24),b.slice(0,24),this.key);if(!o)return;m=JSON.parse(dec.decode(o))}catch(e){return}
   if(!m||this.seen.has(m.i))return;this.seen.add(m.i);if(this.seen.size>800)this.seen=new Set([...this.seen].slice(-300));if(m.z){try{const b=un64(m.z),o=nacl.box.open(b.slice(24),b.slice(0,24),un64(m.pk),this.kp.secretKey);if(!o)return;m=JSON.parse(dec.decode(o))}catch(e){return}}cb(m)};
  this.c=BROKERS.map(u=>new Mqtt(u,[this.base+(host?'h':'p/'+me)],on,()=>onstate(this.up)));this.vis=()=>{if(!document.hidden)this.c.forEach(c=>{if(!c.up&&c.ws?.readyState>1)c.wait=800})};document.addEventListener('visibilitychange',this.vis)}
 get up(){return this.c.some(c=>c.up)}
 send(to,m,pk){if(pk){try{const n=nacl.randomBytes(24),c=nacl.box(enc.encode(JSON.stringify(m)),n,un64(pk),this.kp.secretKey),o=new Uint8Array(24+c.length);o.set(n);o.set(c,24);m={z:b64(o),pk:this.pk}}catch(e){return}}const n=nacl.randomBytes(24),b=nacl.secretbox(enc.encode(JSON.stringify({i:rid(),...m})),n,this.key),o=new Uint8Array(24+b.length);o.set(n);o.set(b,24);this.c.forEach(c=>c.pub(this.base+(to==='h'?'h':'p/'+to),o))}
 end(){this.c.forEach(c=>c.end());document.removeEventListener('visibilitychange',this.vis)}
}
