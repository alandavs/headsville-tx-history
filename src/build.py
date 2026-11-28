# -*- coding: utf-8 -*-
"""Static site generator for the Headsville, Texas local-history site.
Usage: python3 build.py   (images must already be built by tools/build_images.py)"""
import csv, json, os, re, shutil, html, math
from content import *
SRC=os.path.dirname(os.path.abspath(__file__))
R='/workspace/headsville-research/'
OUT=os.path.join(os.path.dirname(SRC),'site')
E=html.escape
INFO=json.load(open(os.path.join(SRC,'image_info.json')))
MAN={r['file']:r for r in csv.DictReader(open(R+'manifest.csv'))}
NEWS=json.load(open(os.path.join(SRC,'data.json')))['NEWSPAPERS']

def img(f): return 'img/full/'+INFO[f]['name']
def th(f): return 'img/thumb/'+INFO[f]['name']
def credit(f):
    m=MAN[f]; return m['credit'], (m['source_page'].split(' ')[0] if m['source_page'].startswith('http') else m['source_url'])
def capfor(f, cap=None):
    m=MAN[f]; c=cap or m['caption']; cr,url=credit(f)
    return f'{E(c)}<span class="src">Source: <a href="{E(url)}" target="_blank" rel="noopener">{E(cr)}</a> · {E(m["rights"])}</span>'
def gitem(f, group, cap=None, cls='', cat='', year=''):
    i=INFO[f]; yr=f'<span class="yr">{E(year)}</span>' if year else ''
    return (f'<figure class="g-item {cls}" data-cat="{E(cat)}"><a class="lb" data-group="{group}" href="{img(f)}">'
            f'<img loading="lazy" src="{th(f)}" width="{i["tw"]}" height="{i["th"]}" alt="{E(cap or MAN[f]["caption"])}"></a>'
            f'<figcaption>{yr}{capfor(f,cap)}</figcaption></figure>')
def fig(f, cap=None, group='inline'):
    i=INFO[f]
    return (f'<figure class="fig"><a class="lb" data-group="{group}" href="{img(f)}"><img loading="lazy" src="{img(f)}" width="{i["w"]}" height="{i["h"]}" alt="{E(cap or MAN[f]["caption"])}"></a>'
            f'<figcaption>{capfor(f,cap)}</figcaption></figure>')
def src(label,url): return f'<span class="cite">[<a href="{E(url)}" target="_blank" rel="noopener">{E(label)}</a>]</span>'

PAGES=[('index.html','Home'),('where.html','Where Was Headsville'),('timeline.html','Timeline'),('people.html','People & Families'),
       ('church.html','Church, Cemeteries & School'),('kilns.html','Kilns & Pottery'),('photos.html','Photos'),('maps.html','Historic Maps'),
       ('newspapers.html','Newspapers & Patents'),('reports.html','Reports & Documents'),('today.html','Today'),('sources.html','Sources')]

def page(fname,title,body,desc,hero=None,extra_head='',extra_js='',body_cls=''):
    SHORT={'People & Families':'People','Church, Cemeteries & School':'Church & Cemeteries','Kilns & Pottery':'Kilns','Historic Maps':'Maps','Newspapers & Patents':'Newspapers','Reports & Documents':'Reports'}
    nav=''.join(f'<li><a href="{f}"{" aria-current=page" if f==fname else ""}>{E(SHORT.get(t,t))}</a></li>' for f,t in PAGES)
    foot_links=''.join(f'<li><a href="{f}">{E(t)}</a></li>' for f,t in PAGES)
    footer='' if body_cls=='map-page' else f'''<footer class="site-footer"><div class="wrap cols">
<div><h4>Headsville, Texas</h4><p>A local-history site about the vanished community of Headsville on the Robertson–Limestone county line near Kosse. Every fact on this site is cited; open the <a href="sources.html">Sources</a> page for the full list. Nothing is invented. Where sources disagree, both versions are shown.</p>
<p class="small" style="color:#a9998a">Archaeological site positions on this site are <b>approximate</b> estimates from published report figures; Texas reports withhold exact site coordinates. Many sites are on private land or inside the Kosse Mine area. Please don’t trespass. Images belong to their credited owners and are shown for research and education with links back to the originals.</p></div>
<div><h4>Pages</h4><ul>{foot_links}</ul></div>
<div><h4>Key sources</h4><p><a href="{U['atkins2011']}">Atkins 2011</a> · <a href="{U['basse2019']}">Basse 2019</a> · <a href="{U['basse2013']}">Basse 2013</a> · <a href="{U['tsha']}">TSHA Handbook</a> · <a href="{U['thc_kimik']}">THC Atlas</a> · <a href="{U['hmdb_eben']}">HMDB</a> · <a href="{U['ca_search']}">Chronicling America</a></p><p class="small" style="color:#a9998a">Compiled November 2026.</p></div>
</div></footer>'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} — Headsville, Texas</title><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)} — Headsville, Texas"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="img/full/hmdb_ebenezer_church_544.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%239c4a1a'/%3E%3Ctext x='32' y='42' font-size='30' text-anchor='middle' fill='white' font-family='Georgia'%3EH%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
{extra_head}<link rel="stylesheet" href="css/site.css"></head><body class="{body_cls}"><a class="skip" href="#main">Skip to content</a>
<header class="site-header"><nav class="nav" aria-label="Main"><a class="brand" href="index.html"><span class="brand-mark">H</span><span>Headsville<small>Robertson &amp; Limestone Co., Texas</small></span></a>
<button class="nav-toggle" aria-expanded="false" aria-label="Menu">☰ Menu</button><ul class="nav-links">{nav}</ul></nav></header>
<main id="main">{body}</main>{footer}<script src="js/site.js"></script>{extra_js}</body></html>'''

def page_hero(title,lede,f):
    return f'<section class="page-hero" style="padding:0"><img src="{img(f)}" alt=""><div class="wrap"><span class="eyebrow">Headsville, Texas</span><h1>{title}</h1><p>{lede}</p></div></section>'

# ---------------------------------------------------------------- data files
def build_data():
    os.makedirs(OUT+'/data',exist_ok=True)
    feats=[]
    CLS={'Headsville Rd':'headsville','Co Rd 477':'cr477','Ebenezer Church Rd':'cr462','Co Rd 462':'cr462','Rd 460 NE':'rd460','Mitchell Rd':'rd460','Milchell Rd':'rd460','State Hwy 7':'sh7','State Hwy 7 E':'sh7'}
    NOTE={'headsville':'Headsville Rd (Limestone County) runs northeast from SH 7 toward Seale and Oletha. In TIGER data this same line also carries the name Co Rd 477, so it continues the old Headsville road on the far side of the mine.',
          'cr477':'CR 477, the old “Headsville Road” (Atkins 2011 calls it “Garrett Jett Rd” on Fig. 1). It runs southwest–northeast through the Headsville GNIS point. Atkins 2011 places the townsite’s gin, drugstore, store and shop “along a bend in the ‘Headsville’ Road.”',
          'cr462':'Ebenezer Church Rd / CR 462: from the Headsville GNIS point north to Ebenezer Church & Cemetery.',
          'rd460':'Rd 460 NE / Mitchell Rd (spelled “Milchell Rd” in some TIGER records), meeting CR 477 just east of the GNIS point.',
          'sh7':'State Highway 7, Kosse–Marquez. The Kimik Kiln marker and King-Williams Cemetery are on it.','other':'Local road (TIGER).'}
    seen=set()
    for fn in ['tiger_local_wide.json','tiger_sec_wide.json']:
        for x in json.load(open(R+'notes/'+fn))['features']:
            n=x['attributes'].get('NAME') or 'Unnamed road'
            for p in x['geometry']['paths']:
                if not any(31.20<c[1]<31.34 and -96.57<c[0]<-96.37 for c in p): continue
                key=(n,round(p[0][0],4),round(p[0][1],4),len(p))
                cls=CLS.get(n,'other')
                coords=[[round(c[0],5),round(c[1],5)] for c in p]
                k2=(tuple(map(tuple,coords)))
                if k2 in seen and cls=='other': continue
                seen.add(k2)
                feats.append({'type':'Feature','properties':{'name':n,'cls':cls,'label':n,'note':NOTE[cls],'src':'US Census TIGERweb (Transportation layers), queried Nov 2026'},'geometry':{'type':'LineString','coordinates':coords}})
    # Dual-named segments: prefer Headsville Rd styling where CR 477 duplicates it
    hr=[f for f in feats if f['properties']['cls']=='headsville']
    hrset={tuple(map(tuple,f['geometry']['coordinates'])) for f in hr}
    feats=[f for f in feats if not (f['properties']['cls']=='cr477' and tuple(map(tuple,f['geometry']['coordinates'])) in hrset)]
    for f in feats:
        if f['properties']['cls']=='cr477' and f['geometry']['coordinates'][0][0]>-96.445:
            f['properties']['cls']='headsville'; f['properties']['name']='Co Rd 477 / Headsville Rd'; f['properties']['note']=NOTE['headsville']
    # historic alignment (now cut by the mine), traced from 1966 USGS Oletha topo (georeferenced) + TIGER CR 477 fragment
    feats.append({'type':'Feature','properties':{'name':'Old CR 477 / Headsville Road — former alignment (closed by mine)','cls':'hist','label':'Old Headsville Rd (1966 alignment)',
        'note':'The 1966 USGS Oletha topo shows the Headsville road continuing northeast from the CR 477 / Rd 460 NE junction, past the Head Cemetery, to SH 7, where Headsville Rd continues. Most of that stretch is now gone inside the Kosse Mine. A short CR 477 segment that survives in TIGER (near 31.2736, -96.4713) lies on this line. <b>Approximate:</b> traced by hand from the georeferenced 1966 topo.',
        'src':'Traced from the 1966 USGS Oletha 7.5′ topo (georeferenced from its GeoPDF), checked against a TIGER CR 477 fragment','labelAt':[31.2705,-96.4775]},
        'geometry':{'type':'LineString','coordinates':[[-96.49110,31.26375],[-96.48415,31.26681],[-96.47074,31.27373],[-96.46459,31.27670]]}})
    # label anchors
    for cls,at in [('headsville',[31.2845,-96.4505]),('cr477',[31.2530,-96.5005]),('cr462',[31.2655,-96.4990]),('rd460',[31.2575,-96.4870]),('sh7',[31.2800,-96.4760])]:
        for f in feats:
            if f['properties']['cls']==cls:
                f['properties']['labelAt']=at; f['properties']['label']={'headsville':'Headsville Rd','cr477':'CR 477 (old Headsville Rd)','cr462':'CR 462 Ebenezer Church Rd','rd460':'Rd 460 NE / Mitchell Rd','sh7':'SH 7'}[cls]; break
    json.dump({'type':'FeatureCollection','features':feats},open(OUT+'/data/roads.geojson','w'),separators=(',',':'))
    out=[]
    for p in PLACES:
        photos=[{'full':img(f),'thumb':th(f),'cap':MAN[f]['caption'],'src':credit(f)[0],'url':credit(f)[1]} for f in p['photos']]
        badge='exact' if p['precision']=='Exact' else 'approx'
        ptxt='Exact — published coordinates' if p['precision']=='Exact' else 'Approximate — estimated by this project'
        ph=''
        if photos:
            ph=f'<img data-i="0" src="{photos[0]["thumb"]}" alt="{E(photos[0]["cap"])}">'
            if len(photos)>1: ph+='<div class="pop-photos">'+''.join(f'<img data-i="{i}" src="{q["thumb"]}" alt="{E(q["cap"])}">' for i,q in enumerate(photos[1:3],1))+'</div>'
        srcs=' · '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a>' for l,u in p['sources'])
        popup=(f'<h4>{E(p["name"])}</h4><span class="badge {badge}">{ptxt}</span>'
               f'<div style="margin-top:6px">{p["desc"]}</div>{ph}'
               f'<div class="pop-src"><b>Access:</b> {E(p["access"])}<br><b>Coords:</b> {p["lat"]:.5f}, {p["lon"]:.5f}{" (±"+str(p.get("radius",250))+" m or more)" if p["precision"]!="Exact" else ""}<br><b>Sources:</b> {srcs}</div>')
        out.append({'id':p['id'],'name':p['name'],'short':p['short'],'kind':p['kind'],'precision':p['precision'],'lat':p['lat'],'lon':p['lon'],
                    'radius':p.get('radius',0),'regional':p.get('regional',False),'popup':popup,'photos':photos})
    json.dump(out,open(OUT+'/data/places.json','w'),ensure_ascii=False,separators=(',',':'))
    return feats

WHERE_PLAIN = ('The road you live off, <b>Headsville Rd</b>, is the northeastern end of the old road that ran through the town. In federal TIGER road data it also carries the name CR 477. It starts at SH 7 and heads northeast toward Seale and Oletha. The town itself was about 2 miles to the southwest, across SH 7 on the Robertson County side, on the same old road (today’s CR 477 southwest of the mine). '
  'The official Headsville point is the CR 477 / CR 462 junction (31.2613, −96.4958). The 1880s–1900s business core — gin and mill, drugstore, stores and the shop at site 41RT413 — sat on a bend of that road roughly half a mile east-northeast of that junction, just past where Rd 460 NE / Mitchell Rd comes in. The original Head Cemetery was another ¾ mile northeast, beside the old road, which used to run straight on to SH 7 and connect with Headsville Rd. The mine has since cut that middle stretch. '
  'The Kimik Kiln (41LT198) was north of SH 7 on Heads Creek, about 1.7 miles north of the town point and roughly a mile and a half northwest of where Headsville Rd leaves SH 7. Its roadside marker is on SH 7 just east of CR 462. The other potteries in the reports were 6–11 miles north-northeast, around Oletha and Pottersville. '
  'Except for the GNIS point, the cemeteries and the markers, these positions are approximate: the archaeology reports deliberately leave out exact site coordinates. Most of these places are on private land or inside Luminant’s Kosse Mine permit area, so they are not open to visitors.')

def where_page():
    legend=('<div class="legend-row"><span class="sw exact"></span> Exact (published coordinates)</div>'
            '<div class="legend-row"><span class="sw approx"></span> Approximate (estimated from report maps), ring = uncertainty</div>'
            '<div class="legend-row"><span class="sw line" style="background:#f2c200"></span> Headsville Rd (Limestone Co.)</div>'
            '<div class="legend-row"><span class="sw line" style="background:#e8590c"></span> CR 477, the old Headsville road</div>'
            '<div class="legend-row"><span class="sw line" style="background:repeating-linear-gradient(90deg,#e8590c 0 6px,transparent 6px 10px)"></span> Old alignment, now closed by the mine (from 1966 topo)</div>'
            '<div class="legend-row"><span class="sw line" style="background:#2f9e44"></span> CR 462 Ebenezer Church Rd</div>'
            '<div class="legend-row"><span class="sw line" style="background:#1971c2"></span> Rd 460 NE / Mitchell Rd</div>'
            '<div class="legend-row"><span class="sw line" style="background:#495057"></span> SH 7</div>'
            '<div class="small" style="margin-top:6px">Colors: <b style="color:#c92a2a">town</b> · <b style="color:#2b8a3e">cemetery</b> · <b style="color:#1d6fd6">marker</b> · <b style="color:#d9480f">archaeological site</b> · <b style="color:#7b3fa0">kiln / clay pit</b></div>')
    body=f'''<div class="map-shell"><div id="map" role="application" aria-label="Map of Headsville sites"></div>
<button class="panel-open" style="display:none">☰ Map guide</button>
<aside class="map-panel"><header><div><h1>Where was Headsville?</h1><p>Robertson–Limestone county line, about 8 mi southeast of Kosse</p></div><button class="panel-close" aria-label="Hide panel">✕</button></header>
<div class="pbody">
<div class="pill-nav" style="margin:4px 0 8px"><button id="btn-local">Townsite</button><button id="btn-topo">1966 topo</button><button id="btn-region">All kilns</button></div>
<h3>Historic map overlay</h3>
<label><input type="checkbox" data-layer="topo"> 1966 USGS topo (Oletha + Kosse East)</label>
<input type="range" id="topo-op" min="0" max="100" value="0" aria-label="Topo overlay opacity"> <span class="small">Opacity <span id="topo-op-v">0%</span></span>
<p class="small">Georeferenced from the USGS GeoPDFs (Polyconic/NAD27 → WGS84), so it lines up with the roads to within a few meters. It covers north of 31.25° N only; the quads to the south were not downloaded.</p>
<h3>Layers</h3>
<label><input type="checkbox" data-layer="roads" checked> Modern roads (TIGER)</label>
<label><input type="checkbox" data-layer="histroad" checked> Old Headsville road alignment (1966)</label>
<label><input type="checkbox" data-layer="exact" checked> Exact points (GNIS, cemeteries, markers)</label>
<label><input type="checkbox" data-layer="approx" checked> Approximate archaeological sites</label>
<label><input type="checkbox" data-layer="zones" checked> Commercial-core zone (approx.)</label>
<label><input type="checkbox" data-layer="kilns" checked> Regional kilns &amp; clay pit (6–11 mi N)</label>
<h3>Legend</h3>{legend}
<div class="callout warn" style="font-size:.82rem;margin-top:12px"><p><b>Private &amp; mine land.</b> Most archaeological sites, plus the original Head and Adams cemetery sites, are on private property or inside Luminant’s Kosse Mine permit area. Look from public roads only.</p></div>
<div class="callout" style="font-size:.82rem"><p><b>Why “approximate”?</b> Texas archaeology reports deliberately leave out exact site coordinates (UTMs) to protect sites. The orange positions were estimated by fitting the report figures (Atkins 2011 Figs. 1–2, Basse 2019 Fig. 1.1) to modern road intersections. Expect errors of roughly 100–400 m.</p></div>
<h3>Places (tap to zoom)</h3><ul class="place-list" id="place-list"></ul>
<h3>In plain words</h3><p class="small" style="color:var(--ink-2)">{WHERE_PLAIN}</p>
<p class="small">Roads: <a href="{U['tiger']}" target="_blank" rel="noopener">US Census TIGERweb</a> (OpenStreetMap’s Overpass service could not be reached from the build machine). <a href="kilns.html">Kilns page</a> · <a href="maps.html">Map gallery</a></p>
</div></aside></div>'''
    return page('where.html','Where Was Headsville',body,'Interactive map of the Headsville, Texas townsite, kilns, cemeteries, markers and Headsville Rd / CR 477.',
                extra_head='<link rel="stylesheet" href="vendor/leaflet/leaflet.css">',extra_js='<script src="vendor/leaflet/leaflet.js"></script><script src="js/map.js"></script>',body_cls='map-page')

def home():
    cards=[('where.html','Where Was Headsville','Full-screen map: townsite, kilns, cemeteries, markers, Headsville Rd and CR 477, with a 1966 topo overlay.','maps/crop_oletha_1966a_headsville.png'),
           ('timeline.html','Timeline','1835 to 2016: settlement, post office, gin and mill, decline, and the mine.','maps/crop_tslac_soil_map_robertson_1907_headsville.jpg'),
           ('people.html','People & Families','James Alfred Head, the Adams, Seale, Wilson and Hunt families, postmasters and inventors.','images/basse2019_fig7-5_james_richard_head_family_c1879.jpg'),
           ('church.html','Church, Cemeteries & School','Ebenezer Church, the moved Head and Adams cemeteries, King-Williams, and Headsville #65.','images/hmdb_ebenezer_church_544.jpg'),
           ('kilns.html','Kilns & Pottery','Lee Kimik’s kiln on Heads Creek and the stoneware industry around Oletha and Pottersville.','images/hmdb_kimik_kiln_marker_1.jpg'),
           ('photos.html','Photo Gallery',f'{sum(1 for m in MAN.values() if m["type"]=="photo")} photos of markers, headstones, families and artifacts.','images/basse2019_fig4-9_mary_catherine_scott_hunt_children_c1893.jpg'),
           ('maps.html','Historic Maps',f'{sum(1 for m in MAN.values() if m["type"] in ("map","aerial"))} maps and aerials, 1889–2022, zoomable.','maps/crop_loc_glo_robertson_1889_jarrett_young_survey.jpg'),
           ('newspapers.html','Newspapers & Patents','Chronicling America pages from 1881–1901 and three Headsville patents.','articles/patents/metapth171128_p2.jpg'),
           ('reports.html','Reports & Documents','The Atkins and Basse archaeology reports, almanacs and gazetteers, with links to the originals.','maps/atkins2011_fig75_site_41RT413_plan_map.jpg'),
           ('today.html','Today','What is left: the mine, the moved cemeteries, the markers, and the names on maps.','maps/aerial_usgs_headsville_region_kosse_mine.jpg')]
    cg=''.join(f'<a class="card" href="{h}"><img class="thumb" loading="lazy" src="{th(f)}" alt=""><div class="body"><h3>{E(t)}</h3><p class="small" style="color:var(--ink-2);margin:0">{E(d)}</p></div></a>' for h,t,d,f in cards)
    hero_f='images/hmdb_ebenezer_church_544.jpg'; cr,url=credit(hero_f)
    body=f'''<section class="hero" style="padding:0"><img class="hero-bg" src="{img(hero_f)}" alt="Ebenezer Baptist Church, which served the Head’s Prairie and Headsville communities">
<div class="wrap"><span class="eyebrow">Robertson &amp; Limestone counties, Texas · c.1850–1910</span><h1>Headsville: the town that lived along an old road</h1>
<p class="lede">A cotton-gin and crossroads community on the county line about 8 miles southeast of Kosse. It had a post office from 1871 to 1905, a gin and mill, stores, a drugstore, a school, and a stoneware kiln just up the creek. Today the Ebenezer church and cemetery, the roadside markers and the name on <b>Headsville Rd</b> are most of what remains.</p>
<div class="btns"><a class="btn" href="where.html">🗺 Where was Headsville?</a><a class="btn ghost" href="timeline.html">Timeline</a><a class="btn ghost" href="photos.html">Photos</a></div></div>
<div class="hero-credit">Ebenezer Baptist Church · photo: <a href="{E(url)}">{E(cr)}</a></div></section>
<section class="section-pad"><div class="wrap">
<div class="grid g4">
<div class="stat"><b>1871–1905</b><span>Headsville post office {src('Wheat; TSHA',U['tsha'])}</span></div>
<div class="stat"><b>30 → 75</b><span>Population, 1885 and 1915 {src('TSHA',U['tsha'])}</span></div>
<div class="stat"><b>54 pupils</b><span>One-teacher school, 1904 {src('TSHA',U['tsha'])}</span></div>
<div class="stat"><b>114–122</b><span>Burials moved from Head Cemetery, 2012–13 {src('Basse 2013; Find a Grave',U['basse2013'])}</span></div>
</div></div></section>
<section class="alt section-pad"><div class="wrap grid g2" style="align-items:center">
<div><span class="eyebrow">Start here</span><h2 style="margin-top:0">Where was the original town?</h2>
<p>{WHERE_PLAIN}</p>
<p><a class="btn" href="where.html">Open the interactive map →</a></p></div>
<div>{fig('maps/crop_oletha_1966a_headsville.png','1966 USGS Oletha topographic map: “Headsville” at the CR 477 / CR 462 junction, Ebenezer Church & Cemetery, and Head Cemetery beside the old road running northeast to SH 7.')}</div>
</div></section>
<section class="section-pad"><div class="wrap narrow">
<span class="eyebrow">The short story</span><h2 style="margin-top:0">A community named for a Texas Ranger, or maybe not</h2>
<p>James Alfred Head (1797–1872), a Texas Ranger in Silas Parker’s company, a member of the Republic of Texas Sixth Congress and chief justice of Brazos County, settled at Head’s Prairie around 1851–53 and “died at Headsville” in 1872 {src('TSHA',U['tsha_head'])} {src('THC marker #18002',U['thc_head'])}. The archaeologists who studied the townsite are more careful: “the origin of the community’s name cannot be verified and remains something of a mystery” {src('Atkins 2011',U['atkins2011'])}. Basse (2019), citing Harris (2012), notes that the name “Headsville” first appears around 1880 as the “Headsville Precinct” {src('Basse 2019',U['basse2019'])}.</p>
<p>At its peak the town “could claim a gin (41RT416), a drugstore (41RT415), another store (41RT364–possibly a general store), and a blacksmith shop (41RT413). All were clustered along a bend in the ‘Headsville’ Road, just east of its intersection with the old ‘Thornton Road’” {src('Atkins 2011, p. 20',U['atkins2011'])}. Kosse had the railroad, so most residents shopped there. “By the second decade of the twentieth century, all of the commercial establishments were abandoned” {src('Atkins 2011',U['atkins2011'])}.</p>
<blockquote>“Headsville was better defined and perhaps had a greater sense of identity, which may explain why the name Headsville has survived even though virtually all physical remains have disappeared.”<footer>Atkins 2011, NRHP testing report for the Kosse Mine</footer></blockquote>
</div></section>
<section class="alt section-pad"><div class="wrap"><h2 style="margin-top:0">Explore</h2><div class="grid g3">{cg}</div></div></section>'''
    return page('index.html','Home',body,'Local history of Headsville, Texas: where the townsite and kilns were, timeline, families, cemeteries, maps, photos and sources.')

def timeline():
    out=[];era=None;side=0
    for e,d,t,s,u,f in TIMELINE:
        if e!=era: out.append(f'<div class="tl-era"><span>{E(e)}</span></div>'); era=e
        im=f'<a class="lb" data-group="tl" href="{img(f)}"><img loading="lazy" src="{th(f)}" alt="{E(MAN[f]["caption"])}"></a><template class="cap">{capfor(f)}</template>' if f else ''
        out.append(f'<div class="tl-item {"left" if side%2==0 else "right"}"><div class="tl-card"><div class="tl-date">{E(d)}</div><div>{E(t)}</div><div class="small">{src(s,u)}</div>{im}</div></div>'); side+=1
    body=page_hero('Timeline','From Head’s Prairie in the 1830s to the Kosse Mine relocations of 2012–13.','maps/crop_tslac_soil_map_robertson_1907_headsville.jpg')+f'<section><div class="wrap"><div class="timeline">{"".join(out)}</div><p class="small">Dates as given by the cited sources. Where sources disagree, see <a href="sources.html#disagree">Where sources disagree</a>.</p></div></section>'
    return page('timeline.html','Timeline',body,'Illustrated timeline of Headsville, Texas, 1835–2016.')

def people():
    pm=''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a,b,c in POSTMASTERS)
    fam=['basse2019_fig7-5_james_richard_head_family_c1879.jpg','basse2019_fig7-6_james_richard_head_family_c1885.jpg','basse2019_fig4-9_mary_catherine_scott_hunt_children_c1893.jpg','basse2019_fig4-6_rufus_b_hunt_headsville_1882.jpg','basse2013_fig03_nancy_ophelia_head_irwin.jpg','basse2019_fig3-1_james_alfred_head_c1860.jpg']
    gal=''.join(gitem('images/'+f,'people') for f in fam)
    chips=lambda xs:'<div class="chips">'+''.join(f'<span class="chip">{E(x)}</span>' for x in xs)+'</div>'
    body=page_hero('People &amp; Families','A web of related families around James Alfred Head and the Adams, Seale, Bullard, King, Wilson and Irwin households.','images/basse2019_fig7-5_james_richard_head_family_c1879.jpg')+f'''
<section><div class="wrap">
<div class="card"><div class="body person"><a class="lb" data-group="jah" href="{img('images/basse2013_fig01_james_alfred_head_portrait_c1860.jpg')}"><img src="{th('images/basse2013_fig01_james_alfred_head_portrait_c1860.jpg')}" alt="James Alfred Head, c.1860"></a><template class="cap">{capfor('images/basse2013_fig01_james_alfred_head_portrait_c1860.jpg')}</template>
<div><h2 style="margin-top:0">James Alfred Head (1797–1872)</h2>
<p>Born in Georgia in 1797. He came to Texas in 1835 and enlisted at San Felipe de Austin in Silas Parker’s ranging company. He served in the Sixth Congress of the Republic of Texas (1841–42) and as chief justice of Brazos County (1848–51). “By 1852 Head farmed 17,800 acres in Robertson and Limestone counties. He died at Headsville in 1872.” He and his wife Elizabeth had 13 children {src('THC marker #18002',U['thc_head'])} {src('TSHA',U['tsha_head'])}.</p>
<p>He settled at Head’s Prairie around 1851–53 and divided land among the Bullard, King, Wilson, Irwin and Seale families {src('Basse 2019',U['basse2019'])}. He was buried in the Head Cemetery and reinterred at Ebenezer Cemetery on 16 Aug 2013 {src('WikiTree',U['wikitree'])} {src('Find a Grave',U['fag_jah'])}.</p>
<p class="small">The sources disagree on his wife’s maiden name: Seale (marker, Basse, marriage record) or Fields (TSHA). See <a href="sources.html#disagree">disagreements</a>.</p></div></div></div>
<h2>The Head children</h2><p>Rachel King, Nancy Ophelia Irwin, Ephphatha King, Elizabeth Hudson, Mary Hudson, Ezra Eli, Thomas Seale, Lydia Rogers, Lucinda Wilson, James Richard and Edmund Henderson {src('WikiTree',U['wikitree'])}.</p>
<div class="grid g2">
<div class="card"><div class="body"><h3>Allied families</h3>{chips(['Seale','Bullard','King','Wilson','Irwin','Hudson','Adams','Clark'])}<p>Joseph Ross Adams’s family arrived before 1857, when Mary Francis Adams married Ezra Eli Head {src('Basse 2019',U['basse2019'])}. Joseph R. Adams and Rueben O’Neal “owned most of the land that eventually comprised Headsville” {src('Atkins 2011',U['atkins2011'])}.</p></div></div>
<div class="card"><div class="body"><h3>Business owners</h3>{chips(['S.M. & N.A. Holmes','W.S. Bryan','R.A. St John','T.J. Groce','J.P. Truett','W.A. Breed','J.D. Faircloth','J.P. Dubose','Walter Harper','William Box & Son'])}<p>These names appear in the deed chain for the gin, mill and store lots at 41RT413 {src('Atkins 2011',U['atkins2011'])}.</p></div></div>
<div class="card"><div class="body"><h3>Others in the record</h3><p>Rufus B. Hunt (1853–1901), manager of the Alliance store at Kosse (photographed at Headsville, 1882), and Mary Catherine Scott Hunt; Capt. J.H. Woods of the Head’s Prairie Guards; Isaac P. Stem; Bardin King, lay minister; Lee Kimik, potter; the Wilson family of potters; Ethel Wilson Sparks, who wrote a memoir in 1955 {src('Basse 2019',U['basse2019'])} {src('newspapers','newspapers.html')} {src('markers',U['thc_kimik'])}.</p></div></div>
<div class="card"><div class="body"><h3>Inventors “of Headsville, Texas”</h3><p>Hiram H. Carter (planter, 1880); John I. Greer, Wiley M. Harper &amp; John Greer (cotton chopper, 1885); William B. Brown (plow foot, 1891) {src('Portal to Texas History',U['pat1885'])}. <a href="newspapers.html#patents">See the patent drawings →</a></p></div></div>
</div>
<blockquote>“Through the weekdays they would get up at 3 or 4 o’clock in the morning. Uncle Jim always would get up at 3 o’clock and build a big roaring fire in the fireplace…”<footer>Ethel Wilson Sparks, 1955, remembering visits to relatives at Headsville (quoted in Basse 2019, p. 34–35)</footer></blockquote>
<h2>Postmasters of Headsville</h2><div class="table-wrap"><table><thead><tr><th>Postmaster</th><th>Appointed</th><th>Note</th></tr></thead><tbody>{pm}</tbody></table></div>
<p class="small">Source: Wheat postmaster list via {src('TXGenWeb',U['gen_pm'])}; {src('TSHA',U['tsha'])}; {src('Texas Almanac 1872',U['alm1872'])}.</p>
<h2>Family photographs</h2><div class="gallery big">{gal}</div>
</div></section>'''
    return page('people.html','People & Families',body,'James Alfred Head, postmasters, businessmen, inventors and families of Headsville, Texas.')

def church():
    eb=['images/hmdb_ebenezer_church_544.jpg','images/hmdb_ebenezer_church_545.jpg','images/hmdb_ebenezer_church_547.jpg','images/basse2019_fig3-2_ebenezer_church_cemetery_2016.jpg','images/basse2013_fig02_ebenezer_cemetery_grounds.jpg','images/findagrave_ebenezer_CEM47046118_125327392785.jpg']
    hc=['images/basse2013_fig06_head_cemetery_interment_map.jpg','maps/basse2019_fig3-4_head_cemetery_interment_map.jpg','images/basse2013_fig09_james_alfred_head_headstone.jpg','images/basse2013_fig07_brick_crypt_101.jpg','images/basse2013_fig16_silicified_wood_grave_marker.jpg','images/basse2013_fig19_historic_iris_grave_jol.jpg']
    kw=['images/hmdb_king_williams_cemetery_839.jpg','images/hmdb_king_williams_cemetery_840.jpg','images/findagrave_king_williams_CEM2298157_1627912644.jpg']
    G=lambda xs,g:'<div class="gallery">'+''.join(gitem(f,g) for f in xs)+'</div>'
    body=page_hero('Church, Cemeteries &amp; School','Ebenezer Church still stands. The Head and Adams cemeteries were moved there in 2012–13.','images/hmdb_ebenezer_church_545.jpg')+f'''
<section><div class="wrap">
<div class="toc"><a href="#ebenezer">Ebenezer Church &amp; Cemetery</a><a href="#head">Head Cemetery</a><a href="#adams">Adams Cemetery</a><a href="#kw">King-Williams</a><a href="#school">School</a></div>
<h2 id="ebenezer">Ebenezer Baptist Church &amp; Cemetery (“Headsville Cemetery”) <span class="badge exact">Exact location</span></h2>
<p>“The Ebenezer Baptist Church was organized in 1865 to serve the Head’s Prairie and Headsville communities. Delegates to the Trinity Baptist Association meeting that year were J. R. Bullard, William Samuel Clark, and Thomas Seale Head, with the Rev. J. W. Kinnard as pastor. Membership grew from 41 in 1865 to 210 in 1897, but by 1958 membership had declined so that the congregation disbanded. The adjacent cemetery has served residents in this part of Limestone County since at least 1876” {src('THC marker, 1986',U['thc_eben'])}. Church records cited by Basse give 1876 as the founding date {src('Basse 2019',U['basse2019'])}.</p>
<p>It sits on the Limestone/Robertson line at 31.26866, −96.50069, about 0.6 mi up CR 462 from the Headsville GNIS point. The church building still stands. Find a Grave lists 783 memorials, and the cemetery association meets on the 2nd Saturday of October {src('Find a Grave',U['fag_eben'])} {src('TXGenWeb',U['gen_eben_ah'])}. <a href="where.html#place=ebenezer">Show on map</a></p>
{G(eb,'eben')}
<h2 id="head">Head Cemetery (41RT409) — moved <span class="badge exact">Exact (Find a Grave coords)</span></h2>
<p>The Head family burial ground stood about 1.2 mi northeast of the GNIS point, beside the old CR 477 alignment (31.27190, −96.47890). The 1966 USGS topo labels it “Head Cem.” For the Kosse Mine it was excavated and moved to Ebenezer Cemetery in 2012–13. Basse counted 114 interments (56 marked); Find a Grave and TXGenWeb say 122 people were moved {src('Basse 2013',U['basse2013'])} {src('Find a Grave',U['fag_head'])} {src('TXGenWeb',U['gen_headcem'])}. J.A. Head was reinterred on 16 Aug 2013 {src('WikiTree',U['wikitree'])}. The original site is inside the mine area. <a href="where.html#place=headcem">Show on map</a></p>
{G(hc,'headcem')}
<h2 id="adams">Adams Cemetery &amp; Homestead (41RT367) — moved <span class="badge approx">Approximate</span></h2>
<p>The Adams family cemetery and homestead lay north of SH 7 on the Robertson County side, above a tributary of Steele Creek (Basse 2019 Fig. 1.1). Its 11 burials were moved to Ebenezer {src('Basse 2019',U['basse2019'])}. Basse notes the Head and Adams cemeteries were close together but seem to have been “viewed as burial grounds of different types.” <a href="where.html#place=rt367">Show on map</a></p>
{G(['maps/basse2019_fig3-5_adams_cemetery_interment_map.jpg','maps/basse2019_fig1-1_head_adams_cemetery_locations_map.jpg'],'adams')}
<h2 id="kw">King-Williams Cemetery <span class="badge exact">Exact</span></h2>
<p>A family cemetery on SH 7, about 8 miles east of Kosse, with a 2006 THC marker {src('HMDB 156969',U['hmdb_kw'])} {src('Find a Grave',U['fag_kw'])}. <a href="where.html#place=kingwilliams">Show on map</a></p>
{G(kw,'kw')}
<h2 id="school">School</h2>
<p>In 1904 Headsville had a school with one teacher and 54 pupils {src('TSHA',U['tsha'])}. A Limestone County school history lists “Headsville #65” becoming part of High Prairie #24, perhaps around 1893 (the newspaper OCR is garbled, so the date is tentative) {src('Groesbeck Journal, 19 May 2005',U['groesbeck'])}. According to Carson’s thesis, the first teacher was “a young man named Smith” {src('Carson 1954',U['carson'])}. No source found gives the school building’s location.</p>
</div></section>'''
    return page('church.html','Church, Cemeteries & School',body,'Ebenezer Church, Head Cemetery, Adams Cemetery, King-Williams Cemetery and the Headsville school.')

def kilns():
    rows=[('Kimik Kiln marker (THC #14038)','Lee Kimik, 1870s–80s','<span class="badge exact">Exact</span> 31.28135, −96.49806, on SH 7 east of CR 462','Marker text: Headsville was “1.5 mi. S.” It is not on the kiln site.','m_kimik'),
          ('41LT198 Kimik Kiln site','Lee Kimik, c.1875–1883','<span class="badge approx">Approx.</span> ~31.2856, −96.4906 (±150 m), on Heads Creek north of SH 7 (Atkins Fig. 2, georeferenced)','Groundhog kiln with long, deep side walls; up to 5 workers; ~$3,000 of wares (1880 census)','lt198'),
          ('41LT424 clay quarry','Historic kaolin pit','<span class="badge approx">Approx.</span> ~31.3540, −96.4519, 2 mi W of Oletha','Tested in Atkins 2011, Ch. 11','lt424'),
          ('41LT441 kiln near Oletha','H.H. Stephenson; W.S. Roberts &amp; T.F. Thames; P.K. McKenzie','<span class="badge approx">Approx.</span> ~31.3565, −96.4173','Recorded 2009; a kiln is shown nearby on a 1919 highway map','lt441'),
          ('41LT11 Johnson/Knox/Fowler (Pottersville)','W.C. Knox 1869–73; John &amp; Eugene Fowler 1873–1912','<span class="badge approx">Approx.</span> ~31.3816, −96.4496','Up to 60 workers; chief artisan J.L. Stone; possible Anna Pottery (Illinois) link','lt11'),
          ('41LT122 Alberry Johnson kiln','Alberry Johnson, 1859–1869','<span class="badge approx">Approx.</span> ~31.4336, −96.4581, near Dooley Creek','First pottery in Limestone County (THC marker)','lt122'),
          ('41LT197 Stone kiln','Louie &amp; Douie Stone, c.1915–1925','<span class="badge approx">Approx.</span> ~31.4294, −96.4335, near Old Union','Sons of J.L. Stone','lt197')]
    tr=''.join(f'<tr><td><b>{a}</b><br><a class="small" href="where.html#place={i}">map ↗</a></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d,i in rows)
    un=''.join(f'<li><b>{E(a)}</b> <span class="badge unloc">Location unknown</span><p>{E(b)} {src(c,u)}</p></li>' for a,b,c,u in UNLOCATED[:4])
    body=page_hero('Kilns &amp; Pottery','Lee Kimik’s kiln sold stoneware straight to Headsville; bigger potteries grew up on the kaolin around Oletha and Pottersville.','images/hmdb_kimik_kiln_marker_2.jpg')+f'''
<section><div class="wrap">
<div class="grid g2" style="align-items:start"><div>
<h2 style="margin-top:0">The Kimik Kiln</h2>
<p>“Near this site, German immigrant Lee Kimik built a kiln active in the 1870s and 1880s. Records indicated that the business remained in fulltime operation eight months of the year. The kiln, similar to other groundhog examples, had longer and deeper sidewalls, possibly indicating European design influences. Unlike other area potters who marketed their work collectively, Kimik sold his wares directly to the community of Headsville (1.5 mi. S). He also marked his pottery, a rare feature among his Texas peers” {src('THC marker #14038 (2007)',U['thc_kimik'])}.</p>
<p>The Kosse Mine report adds: “the Kimik kiln and pottery (41LT198), operated near Headsville from approximately 1875 to 1883… The small-scale operation owned by German immigrant Lee Kimik supplied local residents with affordable utilitarian wares, and building materials.” Georgeanna Greer saw the unusual design as reflecting “Old World German architectural influences not typically seen in Texas.” The 1880 census lists “up to” 5 employees and about $3,000 of “stone and earthen wares.” Atkins places the kiln on Heads Creek {src('Atkins 2011',U['atkins2011'])}.</p>
<div class="callout"><p><b>Where it was:</b> the <b>marker</b> is on SH 7 just east of CR 462 (exact). The <b>kiln site</b> (41LT198) is plotted on Atkins 2011 Fig. 2. Matching that map’s roads to today’s road lines puts the site at about <b>31.2856, −96.4906</b>, give or take about 150 m. That is about 0.5 mi northeast of the marker, about 0.4 mi north of SH 7, and 30 m from Heads Creek. It is on private land inside the mine permit area.</p></div>
<h3>How the position was worked out</h3>
<ul>
<li><b>Atkins 2011 Fig. 2</b> (“Regional Potteries,” 1 inch = 2 miles) was made from the mine consultants’ GIS. Its road lines were fitted to today’s Census road lines, and the fit was close everywhere on the sheet. The Kimik dot falls 30 m from the stream the National Hydrography Dataset names Heads Creek. That agrees with Atkins: “Lee Kimik operated a kiln on Heads Creek (41LT198)” {src('Atkins 2011',U['atkins2011'])}.</li>
<li><b>Georgeanna Greer’s typed notes</b> on her visit, from about 1984: “This site is now within land owned by a utility company with the prospect of mining lignite in the area. It is reached off of the road between Kosse and Maequez [Marquez]… One walks along Steel’s Creek bed and follows the eastern branch after about ½ a mile. Following along a trail in this direction, the site is about another ½ mile to the east. It is just west of the creek channel at that point. All of the area is covered with mixed hardwood forest.” She describes kiln remains “probably nearly 30 ft. in length,” with side walls about eight feet apart still standing to about 24 inches, and “another large pile… at a point of the property between two creek branches” {src('Greer, UTSA-GG-019, via MFAH Hill Archive',U['greer_kimik'])}. Heads Creek flows into Steele Creek. About a mile up the creek from SH 7 brings you to the estimated spot, which is wooded on the 1966 topo and still wooded today.</li>
<li><b>Mine records:</b> the Railroad Commission’s index of the Kosse Mine Permit No. 50 file lists item 33, “Site 41LT198 Revisit and Relocation (Cultural Resources),” dated 11-20-2008. That report itself is not online {src('RRC permit file index',U['rrc_kosse50'])}.</li>
<li><b>LiDAR (speculative):</b> in USGS 1 m LiDAR the estimated spot is a wooded block on Heads Creek that the mine’s haul roads curve around. That fits a site being avoided, but nothing in the LiDAR can be identified as the kiln {src('USGS 3DEP',U['usgs3dep'])}.</li>
</ul>
<p class="small">The exact site record (TARL / Texas Archeological Sites Atlas) is restricted to qualified researchers. This position is an estimate from published maps and descriptions.</p>
<div class="callout warn"><p>The THC Atlas transcription of the marker reads “41LT98”. The cast marker (HMDB photo) and the 2011 report both read <b>41LT198</b>.</p></div>
</div><div>{fig('maps/crop_atkins2011_fig02_headsville_kimik.jpg','Atkins 2011 Fig. 2 (crop): Headsville, the Kimik Kiln (41LT198) on Heads Creek, Garrett Jett Rd (CR 477) and Hildebrandt Rd.','kiln')}
{fig('kimik/lidar_hillshade_800m_annot.png',None,'kiln')}
{fig('kimik/topo1966_streams_estimate.png',None,'kiln')}
{fig('images/hmdb_kimik_kiln_marker_1.jpg',None,'kiln')}</div></div>
<h2>The county’s stoneware industry</h2>
<p>“Limestone County historically supported numerous pottery producing kilns. This industry succeeded near area outcroppings of kaolin, or potter’s clay, within the Wilcox geologic formation. Alberry Johnson began the first county pottery in 1859 near Dooley Creek… William Curtis Knox later moved Johnson’s operation and established the town of Pottersville” {src('THC marker #14038',U['thc_kimik'])}. Early-1900s clay surveys found significant deposits “in Limestone County near Headsville” {src('Atkins 2011, citing Reis 1908 and Potter &amp; McKnight 1931',U['atkins2011'])}.</p>
<div class="table-wrap"><table><thead><tr><th>Site</th><th>Operators &amp; dates</th><th>Location (exact vs. approximate)</th><th>Notes</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="small">Operators, dates and notes from the Atkins 2011 regional pottery table and text. Approximate coordinates were estimated by this project from Atkins 2011 Fig. 2; the report itself publishes no coordinates.</p>
<div class="grid g2" style="align-items:start"><div>{fig('maps/atkins2011_fig02_regional_potteries_headsville_kimik_kiln.jpg','Atkins 2011 Fig. 2 “Regional Potteries”: Headsville at the bottom; Kimik Kiln; 41LT424; and the kilns at Oletha, Pottersville and Old Union to the north.','kiln')}</div>
<div><h3 style="margin-top:0">Other potteries named in the sources (sites unknown)</h3><ul class="src-list">{un}</ul>
<div class="callout warn"><p><b>Private land.</b> Every kiln and clay-pit site listed here is on private property or inside the mine area. The THC marker on SH 7 is the public place to visit.</p></div></div></div>
</div></section>'''
    return page('kilns.html','Kilns & Pottery',body,'Lee Kimik’s kiln (41LT198) near Headsville and the Limestone County stoneware industry.')

def photos():
    cats=[('markers','Markers & church','hmdb_'),('fag','Find a Grave','findagrave_'),('b2013','Head Cemetery (Basse 2013)','basse2013_'),('b2019','Families & artifacts (Basse 2019)','basse2019_')]
    items=[f for f,m in MAN.items() if m['type']=='photo']
    def cat(f):
        b=os.path.basename(f)
        for k,_,p in cats:
            if b.startswith(p): return k
        return 'other'
    bar='<div class="pill-nav" data-filter-group="pg"><button class="active" data-filter="all">All ('+str(len(items))+')</button>'+''.join(f'<button data-filter="{k}">{E(l)} ({sum(1 for f in items if cat(f)==k)})</button>' for k,l,_ in cats)+'</div>'
    gal=''.join(gitem(f,'photos',cat=cat(f)) for f in items)
    body=page_hero('Photo Gallery',f'All {len(items)} photographs collected for this project. Tap any image to enlarge, zoom and read its source.','images/basse2019_fig4-9_mary_catherine_scott_hunt_children_c1893.jpg')+f'<section><div class="wrap">{bar}<div class="gallery" id="pg">{gal}</div><p class="small" style="margin-top:20px">Photos remain the property of their photographers and repositories (HMDB contributors, Find a Grave contributors, UT Austin / Basse). They are shown here for non-commercial research, with links back to the originals.</p></div></section>'
    return page('photos.html','Photo Gallery',body,'Photo gallery: Headsville markers, Ebenezer Church, headstones, Head and Hunt family portraits, and artifacts.')

YEARS=[('loc_glo','1889'),('soil_map','1907'),('tslac_map03931','1907'),('1936','1936/40'),('04981','1936/40'),('04931','1936/40'),('Waco_116943','1954'),('waco_1954','1954'),('1961','1961'),('05278','1961'),('05218','1961'),('1966','1966'),('Kosse_East','1966'),('1972','1972'),('05637','1972'),('05567','1972'),('Marlin','1985'),('marlin','1985'),('20100319','2010'),('atkins2011','2011'),('basse2013','2013'),('basse2019','2019'),('2022','2022'),('aerial','Recent'),('headsville_sites','2026')]
def year(f):
    for k,y in YEARS:
        if k in f: return y
    return ''
def maps():
    items=[f for f,m in MAN.items() if m['type'] in('map','aerial')]
    order=lambda f:(year(f).replace('Recent','2025'),f)
    items.sort(key=order)
    def cat(f):
        b=os.path.basename(f)
        if 'aerial' in b: return 'aerial'
        if 'atkins' in b or 'basse' in b or 'headsville_sites' in b: return 'reports'
        if b.startswith('TX_') or 'oletha' in b or 'kosse' in b or 'marlin' in b or 'waco' in b or 'ustopo' in b: return 'usgs'
        if 'aerial' in b: return 'aerial'
        return 'county'
    labels=[('county','County, GLO & highway maps'),('usgs','USGS topos'),('reports','Report site maps'),('aerial','Aerials')]
    bar='<div class="pill-nav" data-filter-group="mg"><button class="active" data-filter="all">All ('+str(len(items))+')</button>'+''.join(f'<button data-filter="{k}">{E(l)} ({sum(1 for f in items if cat(f)==k)})</button>' for k,l in labels)+'</div>'
    def cap(f):
        m=MAN[f]; c=m['caption']
        if f.endswith('.pdf'): c+=f' — preview image; full GeoPDF at the source'
        return c
    def it(f):
        g=gitem(f,'maps',cap=cap(f),cls='map',cat=cat(f),year=year(f))
        if f.endswith('.pdf'): g=g.replace('</figcaption>',f'<span class="src"><a href="{E(MAN[f]["source_url"])}" target="_blank" rel="noopener">Download original PDF ↗</a></span></figcaption>')
        return g
    gal=''.join(it(f) for f in items)
    body=page_hero('Historic Maps',f'{len(items)} maps and aerials from 1889 to 2022, in date order. Open any map to zoom in: scroll, pinch or double-tap.','maps/crop_loc_glo_robertson_1889_jarrett_young_survey.jpg')+f'''<section><div class="wrap">
<div class="callout info"><p><b>Tip:</b> on the <a href="where.html">interactive map</a> you can lay the 1966 USGS topo over today’s streets and satellite view with an opacity slider. Full-county TSLAC and GLO sheets are compressed for the web; follow each source link for archival resolution.</p></div>
{bar}<div class="gallery big" id="mg">{gal}</div></div></section>'''
    return page('maps.html','Historic Maps',body,'Historic maps of Headsville, Texas: 1889 GLO, 1907 soil map, highway maps, USGS topos, report site maps and aerials.')

def newspapers():
    pages={os.path.basename(f)[3:13]:f for f,m in MAN.items() if m['type']=='newspaper'}
    rows=[]
    for n in NEWS:
        f=pages.get(n['date'])
        t=(f'<a class="lb" data-group="news" href="{img(f)}"><img loading="lazy" src="{th(f)}" alt="{E(n["paper"])} {n["date"]}" style="width:110px;border-radius:6px;border:1px solid var(--line)"></a><template class="cap">{E(n["paper"])}, {n["date"]}: {E(n["summary"])} <span class="src">Source: <a href="{E(n["url"])}" target="_blank">Chronicling America / LOC</a></span></template>') if f else '<span class="small">No page image (search link)</span>'
        rows.append(f'<tr><td style="white-space:nowrap"><b>{n["date"]}</b></td><td>{t}</td><td><b>{E(n["paper"])}</b> <span class="chip">{E(n["term"])}</span><br>{E(n["summary"])}<br><a class="small" href="{E(n["url"])}" target="_blank" rel="noopener">Read at the source ↗</a></td></tr>')
    pat=''
    for num,d,title,who,url,key in PATENTS:
        fs=sorted(f for f in MAN if key in f)
        g=''.join(gitem(f,'pat_'+key) for f in fs)
        pat+=f'<h3>{num} — “{E(title)}” ({d})</h3><p>{E(who)}. {src("Portal to Texas History",url)}</p><div class="gallery">{g}</div>'
    docs=''.join(gitem(f,'docs') for f,m in MAN.items() if m['type']=='document')
    body=page_hero('Newspapers &amp; Patents','Headsville and Head’s Prairie in Texas papers, 1877–1901, plus three patents by local inventors.','articles/newspapers/ca_1883-06-07_sn86088296.jpg')+f'''<section><div class="wrap">
<div class="toc"><a href="#news">Newspapers</a><a href="#patents">Patents</a><a href="#docs">Almanacs &amp; gazetteer</a></div>
<h2 id="news">Newspaper mentions</h2><p>Found by searching Chronicling America (Library of Congress) for “Headsville” and “Heads Prairie” in Texas papers {src('LOC search',U['ca_search'])}. Tap a page to open the full scan. The mention is usually a short item somewhere on the page.</p>
<div class="table-wrap"><table><thead><tr><th>Date</th><th>Page</th><th>Paper &amp; summary</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<h2 id="patents">Patents by Headsville inventors</h2>{pat}
<h2 id="docs">Almanacs &amp; gazetteer pages</h2><div class="gallery">{docs}</div>
</div></section>'''
    return page('newspapers.html','Newspapers & Patents',body,'Newspaper mentions of Headsville and Head’s Prairie (1877–2005) and patents by Headsville inventors.')

def reports():
    cards=''
    for t,d,u,pdf,host in REPORTS:
        pl=f' · <a href="{E(pdf)}" target="_blank" rel="noopener">Direct PDF ↗</a>' if pdf else ''
        cards+=f'<div class="card"><div class="body doc-card"><div class="ico">{"PDF" if pdf else "DOC"}</div><div><h3 style="margin:0 0 4px">{E(t)}</h3><p style="margin:0 0 6px;font-size:.94rem">{E(d)}</p><a href="{E(u)}" target="_blank" rel="noopener">{E(host)} ↗</a>{pl}</div></div></div>'
    rep=['maps/atkins2011_fig01_project_setting_kosse_mine_41RT413.jpg','maps/atkins2011_fig75_site_41RT413_plan_map.jpg','maps/atkins2011_fig81_41RT413_feature1_gin_foundation.jpg','maps/atkins2011_fig77_41RT413_feature4_dipping_vat.jpg','maps/basse2019_fig1-1_head_adams_cemetery_locations_map.jpg']
    body=page_hero('Reports &amp; Documents','The archaeology and history reports behind this site. Large PDFs are linked at their original homes.','maps/atkins2011_fig75_site_41RT413_plan_map.jpg')+f'''<section><div class="wrap">
<div class="callout info"><p>The Atkins reports were prepared for Luminant’s Kosse Mine, and the Basse studies came out of the Head and Adams cemetery relocation. Following standard Texas practice, they leave out exact site coordinates. That is why the site positions on this website’s map are marked approximate.</p></div>
<div class="grid g2">{cards}</div>
<h2>Figures from the reports</h2><div class="gallery big">{''.join(gitem(f,'rep') for f in rep)}</div>
<h2>Where the trail goes cold</h2><p>These sources would answer open questions but need paid, offline or archival access:</p><ul>{''.join(f'<li>{E(g)}</li>' for g in GAPS)}</ul>
</div></section>'''
    return page('reports.html','Reports & Documents',body,'Archaeology reports (Atkins 2011/2012, Basse 2013/2019) and historical documents about Headsville, Texas.')

def today():
    body=page_hero('Headsville Today','A lignite mine, a moved cemetery, a few markers, and the name on the map.','maps/aerial_usgs_headsville_region_kosse_mine.jpg')+f'''<section><div class="wrap">
<div class="grid g2" style="align-items:start"><div>
<p>The townsite lies inside or next to Luminant’s Kosse lignite mine. The archaeology reports say virtually all physical remains are gone, apart from the Ebenezer church and cemetery {src('Atkins 2011',U['atkins2011'])} {src('Basse 2019',U['basse2019'])}. Before mining, Luminant paid for the testing of the Headsville sites and the relocation of the Head and Adams cemeteries, and the work won a 2012 THC Award of Merit {src('Luminant',U['luminant'])}.</p>
<p>The name lives on in the 2022 US Topo, on the 2022 Robertson County road map and on road signs: <b>Headsville Rd</b> and CR 462 / Ebenezer Church Rd {src('USGS',U['tnm'])} {src('Robertson County',U['county'])}. The old road that once ran from the town past the Head Cemetery to SH 7 (seen on the 1966 topo) has been cut by the mine.</p>
<h3>What you can visit from public roads</h3><ul>
<li><b>Ebenezer Church &amp; Cemetery</b> on CR 462, with the 1986 church marker and the J.A. Head markers of 1962 and 2014/16. <a href="where.html#place=ebenezer">map</a></li>
<li><b>Kimik Kiln marker</b> on SH 7 east of CR 462. <a href="where.html#place=m_kimik">map</a></li>
<li><b>King-Williams Cemetery</b> and marker on SH 7. <a href="where.html#place=kingwilliams">map</a></li>
<li>The <b>Headsville GNIS point</b> at CR 477 / CR 462. <a href="where.html#place=gnis">map</a></li></ul>
<div class="callout warn"><p><b>Please respect private property.</b> The archaeological sites (41RT413 and the other commercial-core sites, 41LT198 Kimik Kiln, 41RT367) and the original Head Cemetery site are on private land or in the active or reclaimed mine permit area. Disturbing archaeological sites can also break state law.</p></div>
<p>There is no Wikipedia article, and no YouTube, Reddit or Facebook community page turned up during research.</p>
</div><div>{fig('maps/crop_ustopo_oletha_2022_headsville.png',None,'today')}{fig('maps/aerial_usgs_headsville_region_kosse_mine.jpg',None,'today')}</div></div>
</div></section>'''
    return page('today.html','Today',body,'What remains of Headsville, Texas today: the Kosse Mine, Ebenezer Cemetery and historical markers.')

def sources():
    md=open(R+'sources.md').read()
    secs=re.split(r'\n## ',md)[1:]
    out=''
    for s in secs:
        lines=s.strip().split('\n'); title=lines[0]
        lis=''
        for l in lines[1:]:
            m=re.match(r'- (\S+)( †)? — (.*)',l)
            if m: lis+=f'<li><a href="{E(m.group(1))}" target="_blank" rel="noopener">{E(m.group(1))}</a>{" <span class=small>†</span>" if m.group(2) else ""}<p>{E(m.group(3).replace("*",""))}</p></li>'
        if lis: out+=f'<h2>{E(title)}</h2><ul class="src-list">{lis}</ul>'
    dis=''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a,b,c in DISAGREE)
    extra=f'''<h2>Map data &amp; methods</h2><ul class="src-list">
<li><a href="{U['tiger']}" target="_blank">{U['tiger']}</a><p>US Census TIGERweb road lines (local roads and secondary roads) for Headsville Rd, CR 477, CR 462, Rd 460 NE / Mitchell Rd and SH 7. OpenStreetMap’s Overpass API could not be reached from the build machine (TLS errors), so TIGER was used. The background tiles are OpenStreetMap and Esri World Imagery.</p></li>
<li><a href="{U['tnm']}" target="_blank">{U['tnm']}</a><p>1966 USGS Oletha (114837) and Kosse East (110072) GeoPDFs. They were georeferenced from their embedded LGIDict registration (Polyconic, NAD27) and warped to WGS84 for the topo overlay. A check against TIGER roads and the GNIS, Ebenezer and Head Cemetery points matched to within a few meters.</p></li>
<li><span>Approximate archaeological site positions</span><p>Estimated by an affine fit of Atkins 2011 Fig. 1 and Fig. 2 and Basse 2019 Fig. 1.1 to TIGER road intersections (residuals of about 12–190 m). Treat them as ±200–400 m. The reports themselves give no coordinates.</p></li>
<li><span>Old Headsville road alignment</span><p>Traced by hand from the georeferenced 1966 Oletha topo. It matches a surviving TIGER CR 477 fragment near 31.2736, −96.4713.</p></li></ul>'''
    body=page_hero('Sources','Every source used on this site, with links. † = the site blocks automated link checks but opens in a browser.','maps/crop_tslac_robertson_highway_1936rev1940_headsville.jpg')+f'''<section><div class="wrap narrow">
<p>Links were checked on 25 Nov 2026 (82 URLs; none returned 404). Facts on every page carry inline citations in [brackets].</p>
<h2 id="disagree">Where sources disagree</h2><div class="table-wrap"><table><thead><tr><th>Question</th><th>Version A</th><th>Version B</th></tr></thead><tbody>{dis}</tbody></table></div>
{out}{extra}</div></section>'''
    return page('sources.html','Sources',body,'Full list of sources for the Headsville, Texas history site.')

def main():
    for d in ['css','js','vendor']:
        if os.path.exists(OUT+'/'+d): shutil.rmtree(OUT+'/'+d)
        shutil.copytree(SRC+'/static/'+d,OUT+'/'+d)
    build_data()
    P={'index.html':home,'where.html':where_page,'timeline.html':timeline,'people.html':people,'church.html':church,'kilns.html':kilns,'photos.html':photos,'maps.html':maps,'newspapers.html':newspapers,'reports.html':reports,'today.html':today,'sources.html':sources}
    for f,fn in P.items(): open(OUT+'/'+f,'w').write(fn())
    open(OUT+'/.nojekyll','w').write('')
    open(OUT+'/404.html','w').write(page('404.html','Not found','<section class="section-pad"><div class="wrap narrow"><h1>Page not found</h1><p><a href="index.html">Back to the home page</a></p></div></section>','Not found'))
    print('built',len(P),'pages')
if __name__=='__main__': main()
