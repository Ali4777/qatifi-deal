const fs=require('fs'),r=f=>fs.readFileSync(f,'utf8');
const css=f=>{const I=new Function(r(f)+'return IMG')();return Object.entries(I).map(([k,v])=>`.a-${k}{background-image:url(${v})}`).join('\n')};module.exports=css;
const DATA=process.env.PACK==='qatifi'?'data-qatifi.js':'data.js';
/* file: ملف واحد كامل، web: للموقع وصور الطاولات ملفات لحالها، art: للصفحة الخاصة بدون أونلاين */
if(require.main===module){for(const [m,out] of[['file','../out/Qatifi-Deal.html'],['web','../out/web.html'],['art','../out/index.html']]){const on=m!=='art';const js=`const ONLINE=${on};\n`+[on?r('../node_modules/tweetnacl/nacl-fast.min.js'):'',r(DATA),r('uien.js'),r('lang.js'),r('engine.js'),r('chars.js'),r('cards.js'),on?r('net.js'):'',m==='web'?r('fb.min.js'):'',on?r('cloud.js'):'',r('stage.js'),r('ui.js')+r('look.js')+r('play.js')].join('\n').replace(/<\/script/g,'<\\/script');
 fs.writeFileSync(out,r('page.html').replace('/*FONTS*/',()=>r('../fonts.css')).replace('/*CARD*/',()=>r('card.css')).replace('/*UI*/',()=>css('art.js')+r('assets.css')+r(m==='web'?'stages-web.css':'stages-inline.css')+r('ui.css')).replace('/*JS*/',()=>js))}}
