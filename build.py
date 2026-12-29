import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A={'Khau Galli':(18.52,73.85),'Pimpri-Chinchwad':(18.628,73.80),'Lohegaon':(18.598,73.925),'Mundhwa':(18.535,73.938),'Kondhwa':(18.473,73.890),'Ambegaon Budruk':(18.450,73.836),'Ganesh Peth':(18.517,73.863),'Vadgaon Budruk':(18.467,73.824),'Camp':(18.514,73.879),'Dhankawadi':(18.462,73.851),'Fursungi':(18.479,73.968),'FC Road':(18.524,73.840),'Vadgaon Sheri':(18.552,73.925),'Chakan':(18.760,73.863),'Charholi Budruk':(18.652,73.905),'Pune Station':(18.528,73.873),'Koregaon Park':(18.537,73.895),'Hinjawadi':(18.591,73.719),'Talegaon Dabhade':(18.735,73.675),'Katraj':(18.450,73.862),'Kharadi':(18.552,73.947),'Aundh':(18.560,73.807),'Warje':(18.482,73.800),'Alephata':(19.18,74.10),'Erandwane':(18.509,73.831),'Baner':(18.560,73.783),'Bhavani Peth':(18.510,73.869),'Karve Nagar':(18.489,73.818),'Ravet':(18.648,73.745),'Kondhwa Budruk':(18.455,73.892),'Mohammadwadi':(18.470,73.918),'Kothrud':(18.505,73.808),'Sangvi':(18.580,73.818),'Khed':(18.855,73.887),'Sinhagad Road':(18.489,73.837),'Hadapsar':(18.500,73.935),'JM Road':(18.522,73.849),'Shivajinagar':(18.532,73.849),'Wanowrie':(18.493,73.900),'Hingne Khurd':(18.480,73.829),'Uruli Devachi':(18.461,73.957),'Wagholi':(18.580,73.983),'Shirur':(18.827,74.378),'Baramati':(18.152,74.577),'Navi Peth':(18.508,73.846),'Balewadi':(18.576,73.779),'Dimbhe':(19.09,73.74),'Pashan':(18.541,73.787),'Market Yard':(18.488,73.868),'Marunji':(18.613,73.722),'Bavdhan':(18.512,73.778),'Loni (Ambegaon)':(18.93,74.13),'Narhe':(18.452,73.822),'Sahakarnagar':(18.488,73.850),'Bibwewadi':(18.474,73.866),'Viman Nagar':(18.567,73.914),'Kamshet':(18.757,73.556),'Kalyani Nagar':(18.547,73.904),'Somwar Peth':(18.521,73.867),'Yewalewadi':(18.430,73.893),'Mangalwar Peth':(18.524,73.862),'Nigdi':(18.656,73.767),'Akurdi':(18.649,73.777),'Talawade':(18.690,73.790),'Bhosari':(18.625,73.848),'Wakad':(18.599,73.763),'Chikhali':(18.680,73.820),'Pimple Saudagar':(18.599,73.797),'Punawale':(18.633,73.741),'Dapodi':(18.582,73.832),'Tathawade':(18.620,73.750),'Lonavala':(18.750,73.407),'Dudulgaon':(18.669,73.880)}
# Towns outside the city sit on small islands at hand-placed map positions (not to scale)
ISLANDS={'Lonavala':(-600,0),'Kamshet':(-650,-190),'Talegaon Dabhade':(-540,-325),'Chakan':(-60,-590),'Khed':(120,-610),'Dimbhe':(270,-560),'Alephata':(400,-500),'Loni (Ambegaon)':(500,-400),'Shirur':(570,-270),'Baramati':(560,330),'Khau Galli':(-560,300)}
# sources.txt: key|outlet|date|url. The date is the one shown on the article; "action" or "inspection" after it
# means the article date was not available, so that event's date is used and labelled instead.
S={}
for l in open('src/sources.txt'):
    k,o,d,u=l.rstrip('\n').split('|');d,_,w=d.partition(' ');S[k]=[o,d,w,u]
# places.txt: name|area|detail|type|action|reason|source key, plus an optional |update such as "Licence restored on ..."
D=[l.rstrip('\n').split('|') for l in open('src/places.txt')]
for r in D:
    assert len(r) in(7,8) and r[6] in S and r[3] in 'EBGO' and r[4] in 'SRCN' and (not r[1] or r[1] in A),r
keys=[(r[0],r[1]) for r in D];assert len(set(keys))==len(keys),[k for k in keys if keys.count(k)>1]
assert set(S)=={r[6] for r in D},set(S)-{r[6] for r in D}
A={k:v for k,v in A.items() if any(r[1]==k for r in D)}
D.sort(key=lambda r:S[r[6]][1],reverse=True)
def dp(p,t):
    if len(p)<3:return p
    (x,y),(u,v)=p[0],p[-1];dx,dy=u-x,v-y;n=(dx*dx+dy*dy)**.5
    f=lambda q:abs(dy*(q[0]-x)-dx*(q[1]-y))/n if n else ((q[0]-x)**2+(q[1]-y)**2)**.5
    i=max(range(1,len(p)-1),key=lambda i:f(p[i]))
    return dp(p[:i+1],t)[:-1]+dp(p[i:],t) if f(p[i])>t else [p[0],p[-1]]
feats=[]
for f in ['pune','pcmc']:
    for x in json.load(open(f'src/wards/{f}.geojson'))['features']:
        g=x['geometry'];c=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        w=str(x['properties']['wardnum']).split('_')[0]
        name=f"PMC ward {w}, {x['properties']['Name2'].replace(' –',' – ')}" if f=='pune' else f'PCMC ward {w}'
        polys=[]
        for p in c:
            r=[[round(a[0],4),round(a[1],4)] for a in dp([q[:2] for q in p[0]],.0003)]
            if len(r)>3:polys.append([r])
        feats.append({'type':'Feature','properties':{'name':name},'geometry':{'type':'MultiPolygon','coordinates':polys}})
W={'type':'FeatureCollection','features':feats}
if __name__=='__main__':
    L=json.load(open('src/land.json'))
    t=open('src/template.html').read()
    j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    for k,v in dict(N=str(len(D)),D=j(D),S=j(S),A=j(A),W=j(W),I=j(ISLANDS),L=j(L)).items():t=t.replace(f'__{k}__',v)
    open('index.html','w').write(t);print(len(D),len(t),sum(not r[1] for r in D),len(A))
