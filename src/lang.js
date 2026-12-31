/* اللغات: الأسماء والوصف ونصوص السجل. العربي هو الأصل، والإنجليزي ترجمته */
let LANG='ar';const ARN={g:{},n:{},l:LANDS.map(l=>l[2])};for(const k in GROUPS)ARN.g[k]=GROUPS[k].n;for(const k in NAMES)ARN.n[k]=NAMES[k].n;
const ENG={qatif:'Riyadh',safwa:'Hail',tarout:'Eastern',kuwaikib:'Qassim',awamiya:'Makkah',toubi:'Jeddah',sihat:'Madinah',qudaih:'Asir',jish:'Taif',umm:'Tabuk',khuwail:'Jazan',awjam:'Al Baha'};
const ENN={debt:'Pay Up!',vip:'VIP Client!',eid:'Gifts for Me!',again:'Connections!',change:'Keep the Change? No!',dbl:'Double the Good!',cheque:'Blank Cheque',burn:'Drain It!',zakat:'Pay Your Zakat',rev:'Get Them First!',iron:'Not a Chance',no:'In Your Dreams!',norent:'Enough Talk!',only:'All I Have Is Lint',silent:'Pay & Hush!',awake:'Wide Awake!',pass:'Take It for Me!',stop:'Sort Yourself Out!',take:'Swipe!',seize:'Confiscated',auction:'Auction',swap:'Trade You',buy:"Sharks' Market",steal2:'Sorry Not Sorry!',half:'Got Any Land?',shield:'Hands Off!',b_fun:'Theme Park',b_mall:'Mall',b_sea:'Hotel',b_fort:'Skyscraper',set:"You're Done!",lock:'Out of Reach!',pick:'Take Your Pick!',sleep:'Nap Time!',one:'One Is Enough!',draw2:'Two More',magic:'Abracadabra!',party:'Go Wild!',copy:'Copy Paste',mix:'Mix-Up!',renew:'Fresh Hand!',hold:'Easy Now!',trade:'Hand Over',grab:'In Plain Sight!',peek:'Show Your Hand',nodraw:'Show Your Skill',back:'At Your Service!',getj:'Joker, Please',_rentany:'Pick & Choose',_joker:'Joker'};
const ENL=[['Dawadmi'],['Diriyah'],['Janadriyah'],['Sudair'],['Al Ghazalah'],['Ash Shinan'],['Jubail'],['Dammam'],['Khobar'],['Unaizah'],['Riyadh Al Khabra'],['Buraidah'],['Muzdalifah'],['Arafat'],['Ajyad'],['Durrat Al Arus'],['Old Jeddah'],['Yanbu'],['AlUla'],['Mahd Al Dhahab'],['Abha'],['Al Namas'],['Khamis Mushait'],['Al Hada'],['Hawazin'],['Al Shafa'],['Tayma'],['NEOM'],['Arish'],['Farasan Islands'],['Sabya'],['Fayfa'],['Al Mandaq'],['Baljurashi'],['Al Uyaynah','Shubra'],['Al Thumamah','Baqaa'],['Al Ahsa','Ar Rass'],['Khafji','Al Bukayriyah'],['Rabigh','Al Bahar'],['Al Qunfudhah','Shaqra'],['Bisha','Quba'],['Sarat Abidah','Badr'],['Thaqif','Umluj'],['Al Makhwah','Baish']];
const M=n=>LANG==='en'?n+'M':n===0?'0':n===1?'مليون':n===2?'مليونين':n+(n<=10?' ملايين':' مليون');
const GK=Object.keys(GROUPS),nq=k=>LANG==='en'?`“${NAMES[k].n}”`:'«'+NAMES[k].n+'»';
const DESCS={ar:()=>({
 debt:'لاعب تختاره يدفع لك 5 ملايين.',vip:'في هالدور حط فلوس في بنكك وما تنحسب عليك حركات.',eid:'كل لاعب يدفع لك مليونين.',
 again:'ابدأ دور جديد: اسحب بطاقتين والعب 3 حركات.',change:'دفعت أكثر من المطلوب؟ اطلب الزايد.',dbl:'العبها مع بطاقة إيجار ويصير الإيجار دبل.',
 cheque:'تسدد عنك أي مبلغ مطلوب، مهما كان.',burn:'اختر لاعب، وكل بنكه يروح لكومة اللعب.',zakat:'كل لاعب يعطي مليون لأقل واحد في البنك.',
 rev:'طلب منك فلوس؟ هو اللي يدفعها لك.',iron:'أقوى كرت: ترفض أي حركة، وما فيه كرت يوقفها.',no:`ترفض أي حركة ضدك أو ضد غيرك، إلا ${nq('iron')}.`,
 norent:'ترفض أي طلب إيجار. ما تنفع مع طلبات الفلوس الثانية.',only:'ادفع اللي في بنكك بس، وأراضيك ما تنلمس.',silent:`مع طلب فلوس: ما أحد يرفض إلا بـ${nq('iron')}.`,
 awake:'أحد نوّمك؟ اصحى والعب دورك.',pass:'حوّل الطلب للاعب ثاني يقدر ينفذه، غير اللي طلبه.',stop:'وقّف بطاقة لعبها خصمك لمصلحته، حتى لو مو دورك.',
 take:'خذ أرض من لاعب، من مجموعة ناقصة بس.',seize:'أرض من مجموعة ناقصة عند لاعب ترجع لكومة السحب.',auction:'اعرض أرض من عندك، وبعد دورتين تروح لأعلى سعر.',
 swap:'بدّل أرضك بأرض لاعب ثاني، من مجموعات ناقصة.',buy:'اشتر أرض من لاعب بقيمتها، من مجموعة ناقصة.',steal2:`خذ أي أرض، حتى من مجموعة مكتملة، إلا المقفلة بـ${nq('lock')}.`,
 half:'كل لاعب يعطيك أرض يختارها هو، من مجموعاته الناقصة.',shield:'حطها قدام أراضيك: ما أحد ياخذ منها لمدة دورتين.',
 b_fun:'ابنها على مجموعة مكتملة، والإيجار يزيد 5 ملايين.',b_fort:'ابنها على مجموعة مكتملة، والإيجار يزيد 5 ملايين.',b_mall:'ابنه على مجموعة مكتملة، والإيجار يزيد 3 ملايين.',b_sea:'ابنه على مجموعة مكتملة، والإيجار يزيد 3 ملايين.',
 set:'خذ مجموعة مكتملة كاملة من أي لاعب.',lock:'حطها على مجموعة مكتملة وما أحد ياخذ منها شي.',pick:'شوف كومة اللعب كلها وخذ منها أي بطاقة ليدك.',
 sleep:'لاعب تختاره يروح عليه دوره الجاي.',one:'لاعب تختاره يلعب حركة وحدة بس في دوره الجاي.',draw2:'اسحب بطاقتين زيادة.',
 magic:`تصير أي بطاقة تبيها، إلا ${nq('set')} و${nq('iron')}.`,party:'عندك 3 حركات زيادة في دورك.',copy:'كرر آخر أمر في كومة اللعب. تنحسب حركتين.',
 mix:'اسحب بطاقتين من يد لاعبين، اخلطها ورجّع لكل واحد بطاقتين.',renew:'رجّع كل يدك تحت الكومة واسحب نفس العدد.',hold:'لاعب خلصت يده وبيسحب 5؟ يسحب بطاقتين بس.',
 trade:'بدّل يدك كلها مع لاعب، ولو العدد مختلف.',grab:'اسحب بطاقة من يد لاعب بدون ما تشوفها.',peek:'لاعب تختاره يوريك أوراقه، لك وحدك.',
 nodraw:'لاعب تختاره يلعب دوره الجاي بدون سحب. وإذا يده فاضية يروح دوره.',back:'رجّع بطاقة من بنكك ليدك، وترجع تشتغل.',getj:`خذ الجوكر من أي لاعب، حتى من مجموعة مكتملة غير مقفلة.`,
 _joker:'يحل محل أرض وحدة في أي مجموعة. قيمته صفر.',_rentany:'لاعب تختاره يدفع لك إيجار أي مجموعة عندك.',_rent:'كل اللاعبين يدفعون لك إيجار وحدة من المنطقتين.'}),
en:()=>({
 debt:'One player you pick pays you 5M.',vip:"This turn, banking money doesn't use up your plays.",eid:'Every player pays you 2M.',
 again:'Start a new turn: draw 2 cards and get 3 plays.',change:'Paid too much? Get the extra back.',dbl:'Play it with a rent card to double the rent.',
 cheque:'Covers any amount you owe, however big.',burn:"One player's whole bank goes to the discard pile.",zakat:'Every player gives 1M to whoever has the least in the bank.',
 rev:'Asked for money? They pay you instead.',iron:'The strongest card: refuses any move and nothing can stop it.',no:`Refuses any move against you or someone else, except ${nq('iron')}.`,
 norent:"Refuses any rent. Doesn't work on other payments.",only:'Pay only what is in your bank. Your lands stay safe.',silent:`With a money card: only ${nq('iron')} can refuse it.`,
 awake:'Put to sleep? Wake up and play your turn.',pass:'Hand the request to another player who can do it.',stop:'Stops a card a rival plays for their own benefit, even off your turn.',
 take:'Take a land from a player, unfinished sets only.',seize:"A land from a player's unfinished set goes back to the draw pile.",auction:'Put one of your lands up. After 2 rounds it goes to the top bid.',
 swap:"Swap your land for another player's, unfinished sets only.",buy:'Buy a land at its value, unfinished sets only.',steal2:`Take any land, even from a full set, unless ${nq('lock')} is on it.`,
 half:'Every player gives you a land they choose from their unfinished sets.',shield:'Put it by your lands: nobody can take any for 2 rounds.',
 b_fun:'Build on a full set. Rent goes up by 5M.',b_fort:'Build on a full set. Rent goes up by 5M.',b_mall:'Build on a full set. Rent goes up by 3M.',b_sea:'Build on a full set. Rent goes up by 3M.',
 set:'Take a whole full set from any player.',lock:'Put it on a full set and nobody can take from it.',pick:'Look through the discard pile and take any card.',
 sleep:'One player you pick skips their next turn.',one:'One player you pick gets only 1 play next turn.',draw2:'Draw 2 extra cards.',
 magic:`Becomes any card you want, except ${nq('set')} and ${nq('iron')}.`,party:'Get 3 extra plays this turn.',copy:'Repeat the last action in the pile. Costs 2 plays.',
 mix:'Take 2 cards from each of two hands, mix them and deal 2 back to each.',renew:'Put your hand under the deck and draw the same number.',hold:'Someone ran out and is drawing 5? They draw only 2.',
 trade:'Swap your whole hand with a player, even if the counts differ.',grab:"Take a card from a player's hand without looking.",peek:'One player shows you their hand. Only you see it.',
 nodraw:'One player plays their next turn without drawing. If their hand is empty, they skip.',back:'Move a card from your bank to your hand to use it again.',getj:'Take a Joker from any player, even from a full set that is not locked.',
 _joker:'Stands in for one land in any set. Worth zero.',_rentany:'One player you pick pays you rent on any of your sets.',_rent:'Every player pays you rent on one of these two regions.'})};
const DESC={};
/* عناوين الواجهة: t('عربي') ترجع الترجمة، و{0} مكان الرقم أو الاسم */
const t=(s,...a)=>{let x=s;if(LANG==='en'){x=UIEN[s];if(x==null){x=s;if(typeof window!=='undefined'&&window.QD_FAST&&/[ء-ي]/.test(s))(window.QD_MISS=window.QD_MISS||new Set()).add(s)}}return a.length?String(x).replace(/\{(\d)\}/g,(_,i)=>a[i]):x};
function names(){const en=LANG==='en';for(const k in GROUPS)GROUPS[k].n=en&&PACK==='orig'?ENG[k]:ARN.g[k];for(const k in NAMES)NAMES[k].n=en?ENN[k]:ARN.n[k];Object.assign(DESC,DESCS[LANG]())}
names();
/* نصوص السجل. A: أسماء اللاعبين p,q,u وبطاقة c ومجموعة g ورقم n */
const LOGT={ar:{
 drop:A=>`انسحب من ${A.p} ${A.n} زيادة عن السبع`,unshield:A=>`خلصت حماية ${A.p}`,aucNo:A=>`ما أحد زايد على ${A.c}، ورجعت لـ${A.p}`,aucWin:A=>`${A.p} ${A.x('كسب','كسبت')} ${nq('auction')}: ${A.c} بـ${M(A.n)}`,
 skip:A=>`${A.p} ${A.x('راح عليه دوره','راح عليها دورها')}`,one:A=>`${A.p} ${A.x('عنده','عندها')} حركة وحدة بس`,nd0:A=>`${A.p} ${A.x('ممنوع من السحب ويده فاضية، راح دوره','ممنوعة من السحب ويدها فاضية، راح دورها')}`,nd:A=>`دور ${A.p}، بدون سحب`,
 turn:A=>`دور ${A.p}، ${A.x('سحب','سحبت')} ${A.n}`,turn5:A=>`دور ${A.p}، ${A.x('يده فاضية وسحب','يدها فاضية وسحبت')} ${A.n}`,only2:A=>`${A.p} ${A.x('سحب','سحبت')} ${A.n} بس`,
 bid:A=>`${A.p} ${A.x('زايد','زايدت')} بـ${M(A.n)} على ${A.c}`,move:A=>`${A.p} ${A.x('نقل','نقلت')} ${A.c} إلى ${A.g}`,bank:A=>`${A.p} ${A.x('حط','حطت')} ${M(A.n)} في البنك`,land:A=>`${A.p} ${A.x('نزّل','نزّلت')} ${A.c} في ${A.g}`,
 play:A=>`${A.p} ${A.x('لعب','لعبت')} ${A.h==='copy'?nq('copy')+A.x(' وكرر ',' وكررت '):A.h==='magic'?nq('magic')+' كـ':''}«${A.k}»${A.q?(A.on?`: مليون لـ${A.q}`:` على ${A.q}`):''}${A.u?` و${A.u}`:''}${A.n?`: إيجار ${A.g} ${M(A.n)}`:A.set?`: مجموعة ${A.g}`:A.g?` على ${A.g}`:''}${A.c?`: ${A.c}`:''}${A.d?' مع '+nq('dbl'):''}${A.s?' مع '+nq('silent'):''}`,
 pick:A=>`${A.p} ${A.x('خذ','خذت')} من الكومة ${A.c}`,re:A=>`${A.p}: «${A.k}»${A.q?` دفاع عن ${A.q}`:''}${A.u?` لـ${A.u}`:''}`,cheque:A=>`${A.p}: ${nq('cheque')}، وتسدد المبلغ`,chg0:A=>`${A.p}: ${nq('change')}! ${A.q} ${A.y('ما عنده فكة وتنازل','ما عندها فكة وتنازلت')} عن المبلغ`,chg:A=>`${A.q} ${A.y('رجّع','رجّعت')} الباقي ${M(A.n)}`,
 aucBack:A=>`${A.p} ${A.x('ما عجبه السعر ورجّع','ما عجبها السعر ورجّعت')} ${A.c}`,gave:A=>`${A.p} ${A.x('عطى','عطت')} ${A.q} ${A.c}`,paid:A=>`${A.p} ${A.x('دفع','دفعت')} ${M(A.n)} لـ ${A.q}`,broke:A=>`${A.p} ${A.x('ما عنده شي يدفعه','ما عندها شي تدفعه')}`,
 again:A=>`${A.p} ${A.x('بدأ دور جديد وسحب','بدأت دور جديد وسحبت')} ${A.n}`,burned:A=>`بنك ${A.p} راح لكومة اللعب`,took:A=>`${A.p} ${A.x('خذ','خذت')} ${A.c}`,bought:A=>`${A.p} ${A.x('اشترى','اشترت')} ${A.c} بـ${M(A.n)}`,tookset:A=>`${A.p} ${A.x('خذ','خذت')} مجموعة ${A.g} كاملة!`,
 win:A=>`${A.p} ${A.x('كمّل','كمّلت')} ${A.n} مجموعات ${A.x('وفاز','وفازت')}!`,off:A=>`${A.p} ${A.x('انقطع','انقطعت')}، والكمبيوتر يلعب ${A.x('مكانه','مكانها')}`},
en:{
 drop:A=>`${A.p} dropped ${A.n} over the limit of 7`,unshield:A=>`${A.p}'s protection ended`,aucNo:A=>`No bids on ${A.c}. It goes back to ${A.p}`,aucWin:A=>`${A.p} won the auction: ${A.c} for ${M(A.n)}`,
 skip:A=>`${A.p} missed a turn`,one:A=>`${A.p} has only 1 play`,nd0:A=>`${A.p} can't draw and has no cards, so the turn is skipped`,nd:A=>`${A.p}'s turn, no drawing`,
 turn:A=>`${A.p}'s turn, drew ${A.n}`,turn5:A=>`${A.p}'s turn, empty hand, drew ${A.n}`,only2:A=>`${A.p} drew only ${A.n}`,
 bid:A=>`${A.p} bid ${M(A.n)} on ${A.c}`,move:A=>`${A.p} moved ${A.c} to ${A.g}`,bank:A=>`${A.p} banked ${M(A.n)}`,land:A=>`${A.p} placed ${A.c} in ${A.g}`,
 play:A=>`${A.p} played ${A.h==='copy'?nq('copy')+' to repeat ':A.h==='magic'?nq('magic')+' as ':''}“${A.k}”${A.q?(A.on?`: 1M each to ${A.q}`:` on ${A.q}`):''}${A.u?` and ${A.u}`:''}${A.n?`: ${A.g} rent ${M(A.n)}`:A.set?`: the ${A.g} set`:A.g?` on ${A.g}`:''}${A.c?`: ${A.c}`:''}${A.d?' with '+nq('dbl'):''}${A.s?' with '+nq('silent'):''}`,
 pick:A=>`${A.p} took ${A.c} from the pile`,re:A=>`${A.p}: “${A.k}”${A.q?` to defend ${A.q}`:''}${A.u?` to ${A.u}`:''}`,cheque:A=>`${A.p}: ${nq('cheque')} covers it`,chg0:A=>`${A.p}: ${nq('change')} ${A.q} has no change and drops the charge`,chg:A=>`${A.q} gave back ${M(A.n)} in change`,
 aucBack:A=>`${A.p} turned down the price and kept ${A.c}`,gave:A=>`${A.p} gave ${A.q} ${A.c}`,paid:A=>`${A.p} paid ${A.q} ${M(A.n)}`,broke:A=>`${A.p} has nothing to pay with`,
 again:A=>`${A.p} started a new turn and drew ${A.n}`,burned:A=>`${A.p}'s bank went to the discard pile`,took:A=>`${A.p} took ${A.c}`,bought:A=>`${A.p} bought ${A.c} for ${M(A.n)}`,tookset:A=>`${A.p} took the whole ${A.g} set!`,
 win:A=>`${A.p} completed ${A.n} sets and wins!`,off:A=>`${A.p} disconnected. The computer is playing for them`}};
/* سطر السجل بلغة القارئ */
const logText=(v,l)=>{const a=l.a||{},P=i=>v.P[i]?.name??'',f=LOGT[LANG][l.k];if(!f)return'';return f({...a,p:P(a.p),q:a.q!=null?P(a.q):'',u:a.u!=null?P(a.u):'',c:a.c!=null?(a.g&&CARDS[a.c].k==='land'?CARDS[a.c].ns[CARDS[a.c].gs.indexOf(a.g)]:CARDS[a.c].n):'',g:a.g?GROUPS[a.g].n:'',k:a.k?keyName(a.k):'',x:(m,w)=>v.P[a.p]?.f?w:m,y:(m,w)=>v.P[a.q]?.f?w:m})};
const bub=b=>/^-/.test(b)?`${t('دفع')} ${b.slice(1)}`:/^=/.test(b)?M(+b.slice(1)):b==='broke'?t('مفلس!'):keyName(b);
function setLang(l){LANG=l==='en'?'en':'ar';names();cardNames()}
