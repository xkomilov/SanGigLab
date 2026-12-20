# yordamchi: spec yozuvchi (faqat JSON saqlaydi; matnlar qo'lda yoziladi)
import json,sys
sys.path.insert(0,'.')
from refs import R
def save(n,title,secs,refs):
    d={"number":n,"title":title,"sections":[{"heading":h,"content":c} for h,c in secs],"references":[R[k] for k in refs]}
    json.dump(d,open('%03d.json'%n,'w',encoding='utf8'),ensure_ascii=False,indent=1)
def add(n,h,c):
    p='%03d.json'%n
    d=json.load(open(p,encoding='utf8')); d['sections'].insert(len(d['sections'])-1,{"heading":h,"content":c}); json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
