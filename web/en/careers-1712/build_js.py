import json,hashlib,glob,os
for f in glob.glob('*.js'):
  if not f.startswith('yt_'): os.remove(f)
NJ=json.load(open('JB_final.json'))
J='/tmp/js/'; out={}
def save(old,s):
  h=hashlib.sha256(s.encode()).hexdigest()[:10]; new=old.split('.')[0]+'.'+h+'.js'
  open(new,'w',encoding='utf-8').write(s); out['/js/'+old]='/js/'+new
def rep(s,a,b,f):
  assert s.count(a)==1,(f,a,s.count(a)); return s.replace(a,b)
s=open(J+'app2.dc80ece4b5.js',encoding='utf-8').read()
i=s.find('JB=[')+3; _,end=json.JSONDecoder().raw_decode(s[i:])
s=s[:i]+json.dumps(NJ,ensure_ascii=False,separators=(',',':'))+s[i+end:]; save('app2.dc80ece4b5.js',s)
P={'app0.1704a3fede.js':[("T(\"Ngành nghề\",\"Careers\")+' <small>23</small></button>'","T(\"Ngành nghề\",\"Careers\")+' <small>'+JB.length+'</small></button>'"),
   ("ngành, mỗi ngành khoảng 50 từ vựng và 50 mẫu câu giao tiếp có IPA.","ngành, mỗi ngành có từ vựng và mẫu câu giao tiếp thật kèm IPA.")],
 'data2.7dedf2e781.js':[('T("Từ vựng 23 ngành","Words for 23 careers")','T("Từ vựng "+JBN()+" ngành","Words for "+JBN()+" careers")'),
   ('T(JBN()+" ngành, mỗi ngành 50 từ và 50 mẫu câu có IPA, nghĩa, đọc dễ.",JBN()+" careers, 50 words and 50 lines each with IPA, meaning and easy sound.")','T(JBN()+" ngành, mỗi ngành có từ vựng và mẫu câu thật kèm IPA, nghĩa, đọc dễ.",JBN()+" careers, each with real words and lines, IPA, meaning and easy sound.")')],
 'ff67.01a7d7638b.js':[('T("Mẫu câu giao tiếp theo 23 ngành","Phrases for 23 careers")','T("Mẫu câu giao tiếp theo "+JB.length+" ngành","Phrases for "+JB.length+" careers")')],
 'app3.d0efac9643.js':[('"Chọn 1 trong 22 ngành"','"Chọn ngành của bạn"')],
 'data3.b2856362ab.js':[('["office","asst","cs","sales","store","biz","nego"]','["office","sales","biz","nego"]'),('["front","hotel","travel","chef","deliv"]','["front","travel","chef","deliv"]'),('["music","photo","mua","beauty","psy"]','["music","photo","beauty","psy"]')]}
for f,reps in P.items():
  s=open(J+f,encoding='utf-8').read()
  for a,b in reps: s=rep(s,a,b,f)
  save(f,s)
json.dump(out,open('map.json','w'),indent=1); print(out)
