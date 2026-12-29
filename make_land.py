"""Rebuilds src/land.json (smooth landmass around the wards). Needs shapely. Only run it if the wards or areas change."""
import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
import build as B
P=lambda lon,lat:((lon-73.85)*2800,-(lat-18.555)*2953)
gs=[]
for f in ['pune','pcmc']:
    for x in json.load(open(f'src/wards/{f}.geojson'))['features']:
        from shapely.ops import transform
        gs.append(transform(lambda a,b,z=None:([(i-73.85)*2800 for i in a],[-(j-18.555)*2953 for j in b]),shape(x['geometry'])).buffer(0))
gs+=[Point(*P(b,a)).buffer(42) for n,(a,b) in B.A.items() if n not in B.ISLANDS]
g=unary_union(gs).buffer(48).buffer(-34)
g=max(g.geoms,key=lambda q:q.area) if g.geom_type=='MultiPolygon' else g
c=[[round(x),round(y)] for x,y in g.simplify(1.5).exterior.coords]
json.dump(c,open('src/land.json','w'),separators=(',',':'));print(len(c),g.bounds)
