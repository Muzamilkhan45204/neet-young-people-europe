import json, urllib.request, urllib.parse, csv, itertools, pathlib
base="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/edat_lfse_20"
params=[("format","JSON"),("lang","EN"),("unit","PC"),("training","NO_FE_NO_NFE")]
for s in ["T","M","F"]: params.append(("sex",s))
for a in ["Y15-29","Y15-19","Y20-24","Y25-29"]: params.append(("age",a))
for w in ["NEMP","UNE","INAC"]: params.append(("wstatus",w))
for y in range(2015,2026): params.append(("time",str(y)))
url=base+"?"+urllib.parse.urlencode(params)
print(url)
req=urllib.request.Request(url, headers={'Accept':'application/json'})
with urllib.request.urlopen(req, timeout=60) as r:
    data=json.load(r)
path=pathlib.Path.home()/"workspace/data-visualization-neet/data/raw/edat_lfse_20_2015_2025.json"
path.write_text(json.dumps(data))
# parse JSON-stat
ids=data['id']; sizes=data['size']
cats=[]
for dim in ids:
    cat=data['dimension'][dim]['category']
    inv={v:k for k,v in cat['index'].items()}
    labels=cat.get('label',{})
    cats.append([(inv[i], labels.get(inv[i],inv[i])) for i in range(sizes[ids.index(dim)])])
rows=[]
# strides: last dim fastest
strides=[]
acc=1
for s in reversed(sizes):
    strides.append(acc); acc*=s
strides=list(reversed(strides))
for idx_str,val in data.get('value',{}).items():
    idx=int(idx_str); row={}
    for dim,size,stride,catlist in zip(ids,sizes,strides,cats):
        pos=(idx//stride)%size
        row[dim]=catlist[pos][0]; row[dim+"_label"]=catlist[pos][1]
    row['value']=val
    row['status']=data.get('status',{}).get(idx_str,'')
    rows.append(row)
out=pathlib.Path.home()/"workspace/data-visualization-neet/data/clean/neet_2015_2025.csv"
fields=ids+[d+"_label" for d in ids]+['value','status']
with out.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
print('rows',len(rows),'updated',data.get('updated'))
# summaries
def get(geo,time,sex='T',age='Y15-29',wstatus='NEMP'):
    for r in rows:
        if r['geo']==geo and r['time']==str(time) and r['sex']==sex and r['age']==age and r['wstatus']==wstatus:
            return r['value']
    return None
eu27=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','EL','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE']
rank=sorted([(get(g,2025),g) for g in eu27 if get(g,2025) is not None], reverse=True)
print('2025 ranking high->low',rank)
print('EU27_2020 2015,2025',get('EU27_2020',2015),get('EU27_2020',2025))
print('IT trend',[(y,get('IT',y)) for y in range(2015,2026)])
print('IT age 2025',[(a,get('IT',2025,age=a)) for a in ["Y15-19","Y20-24","Y25-29"]])
print('EU age 2025',[(a,get('EU27_2020',2025,age=a)) for a in ["Y15-19","Y20-24","Y25-29"]])
print('IT sex 2025 M F',get('IT',2025,sex='M'),get('IT',2025,sex='F'))
print('EU sex 2025 M F',get('EU27_2020',2025,sex='M'),get('EU27_2020',2025,sex='F'))
print('IT split 2025 NEMP UNE INAC',get('IT',2025),get('IT',2025,wstatus='UNE'),get('IT',2025,wstatus='INAC'))
print('missing 2025 EU27', [g for g in eu27 if get(g,2025) is None])
print('status counts', {s:sum(1 for r in rows if r['status']==s) for s in set(r['status'] for r in rows)})
