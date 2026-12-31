# يحول ملف علي إلى بيانات اللعبة
import json,sys,os
PACK=os.environ.get('PACK','orig');OG={}
from openpyxl import load_workbook
w=load_workbook('/mnt/user-data/uploads/f4b8e521-Saudi-Deal-Cards.xlsx',data_only=True)
KEY={"طلع الدافيات":"debt","عميل مميز!":"vip","جاك يا مهنّا ما تمنّى!":"eid","واسطة!":"again","جب الفكة":"change","زيادة الخير خيرين!":"dbl","شيك مفتوح":"cheque","أشفطط!":"burn","طلع زكاتك":"zakat","تغد بهم قبل يتعشون فيك!":"rev","تبطي عظم":"iron","بالمشمش!":"no","لا يكثر!":"norent","انفخ يا شريم قال ما من برطم":"only","ادفع وانت ساكت!":"silent","مصحصح!":"awake","خذها عني!":"pass","دبر نفسك!":"stop","ازرف!":"take","تمت المصادرة":"seize","مزاد":"auction","عطني أعطيك":"swap","سوق الهوامير":"buy","معلييش!":"steal2","مهناش أرض منا ولا منا؟":"half","عدم تعرض!":"shield","ملاهي":"b_fun","مجمع":"b_mall","فندق":"b_sea","ناطحة سحاب":"b_fort","رحت فيها!":"set","لا يحوشك!":"lock","تنقى لك!":"pick","غفوة!":"sleep","وحدة تكفيك!":"one","حبتين":"draw2","أبراكدبرا!":"magic","فرفش!":"party","نسخ لصق":"copy","شربك!":"mix","جددها!":"renew","على هونك!":"hold","سلم واستلم":"trade","عيني عينك!":"grab","اكشف المستور":"peek","ورينا شطارتك":"nodraw","شبيك لبيك!":"back","هات الجوكر":"getj"}
RG={"الرياض":"qatif","حائل":"safwa","الشرقية":"tarout","القصيم":"kuwaikib","مكة":"awamiya","جدة":"toubi","المدينة":"sihat","عسير":"qudaih","الطائف":"jish","تبوك":"umm","جازان":"khuwail","الباحة":"awjam"}
COL={"qatif":"#1f8f66","safwa":"#2b49c4","tarout":"#d13b43","kuwaikib":"#f2c92e","awamiya":"#5f9e2c","toubi":"#8f6fd0","sihat":"#d24a86","qudaih":"#dc6426","jish":"#2f86d8","umm":"#9c6026","khuwail":"#3a3f47","awjam":"#7f8a90"}
G={}
for r in w['المناطق'].iter_rows(min_row=5,max_row=16,values_only=True):
    g=RG[r[0]];G[g]=dict(n=(r[0] if PACK=='orig' else r[1]).strip(),c=COL[g],r=[x for x in r[3:7] if x is not None])
    if g=="kuwaikib":G[g]['ink']='#2a2000'
N={};Q=[];lands=[]
for r in w['البطاقات'].iter_rows(min_row=5,values_only=True):
    if not r[1]:continue
    t,o,v,q,nm=r[1],r[2].strip(),r[3],r[4],(str(r[6]) if r[6] else '').strip()
    if PACK=='orig':nm=o
    if o in KEY:N[KEY[o]]=dict(n=nm,v=v or 0,q=q,t={"مستحقات":"due","رفض":"ref","عقار":"est","مبنى":"bld","حركية":"mov","جوكر":"jok"}[t]);continue
    if o=='الجوكر':N['_joker']=dict(n=nm,q=q);continue
    if o=='طب وتخير':N['_rentany']=dict(n=nm,v=v,q=q);continue
    if t=='إيجار':Q.append(['rent',v,q,[RG[x.strip()] for x in o.split('/')]]);continue
    if t=='فلوس':Q.append(['money',v,q]);continue
    raise Exception(o)
for r in w['الأراضي'].iter_rows(min_row=5,values_only=True):
    if not r[0]:continue
    lands.append([r[2],[RG[r[5]]]+([RG[r[9]]] if r[9] else []),[r[k].strip() for k in((4,8) if PACK=='orig' else (7,11)) if r[k]]])
assert set(KEY.values())<=set(N)
open('data.js' if PACK=='orig' else 'data-qatifi.js','w').write('/* مولّد من ملف علي: الأسماء والقيم والأعداد */\nconst PACK="'+PACK+'";\nconst GROUPS='+json.dumps(G,ensure_ascii=False)+';\nconst NAMES='+json.dumps(N,ensure_ascii=False)+';\nconst LANDS='+json.dumps(lands,ensure_ascii=False)+';\nconst REST='+json.dumps(Q)+';\n')
print(len(lands),sum(x[2] for x in Q)+sum(x['q'] for x in N.values())+len(lands));print({k:v['n'] for k,v in N.items()})
