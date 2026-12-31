h=open('/home/claude/qd/out/web.html').read();a='<meta name="viewport"';assert h.count(a)==1
h=h.replace(a,'<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="قطيفي ديل"><meta property="og:title" content="قطيفي ديل"><meta property="og:description" content="لعبة كروت: ضد الكمبيوتر أو مع أصحابك أونلاين، على 5 طاولات"><meta property="og:type" content="website"><meta property="og:image" content="https://ali4777.github.io/qatifi-deal/cover.jpg">'+a)
open('/home/claude/qatifi-deal/index.html','w').write(h)

import shutil,os
D='/home/claude/qatifi-deal/';shutil.copytree('stages',D+'stages',dirs_exist_ok=True)
for f in os.listdir(D+'stages'):
    if f.endswith('-t.webp'):os.remove(D+'stages/'+f)
shutil.copy('db.rules.json',D+'database.rules.json');os.makedirs(D+'src',exist_ok=True)
for f in os.listdir('.'):
    if f.endswith(('.js','.css','.py','.json')) or f=='page.html':shutil.copy(f,D+'src/'+f)
shutil.copytree('stages',D+'src/stages',dirs_exist_ok=True)
shutil.copytree('av',D+'av',dirs_exist_ok=True);shutil.copy('/home/claude/qd/r3/av.py',D+'src/av.py');shutil.copy('/home/claude/qd/r3/ch3.py',D+'src/ch3.py')
