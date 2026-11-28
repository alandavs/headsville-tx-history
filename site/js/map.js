(function(){
  var map=L.map('map',{zoomControl:false,preferCanvas:false}).setView([31.268,-96.488],14);
  L.control.zoom({position:'topright'}).addTo(map);
  L.control.scale({imperial:true,metric:true,position:'bottomright'}).addTo(map);
  var osm=L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'});
  var sat=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,attribution:'Imagery &copy; Esri, Maxar, Earthstar Geographics, USDA FSA, USGS, GIS User Community'});
  var satLabels=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,attribution:'Labels &copy; Esri'});
  var usgs=L.tileLayer('https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}',{maxZoom:16,attribution:'USGS The National Map'});
  osm.addTo(map);
  var bases={'Street map (OpenStreetMap)':osm,'Satellite (Esri World Imagery)':L.layerGroup([sat,satLabels]),'USGS topo (current)':usgs};
  L.control.layers(bases,null,{position:'topright',collapsed:true}).addTo(map);
  var topo=L.imageOverlay('img/topo1966_overlay.png',[[31.25,-96.535],[31.30,-96.44]],{opacity:0,interactive:false,attribution:'1966 USGS Oletha &amp; Kosse East 7.5′ quads (georeferenced from GeoPDF)'}).addTo(map);
  var groups={roads:L.layerGroup().addTo(map),histroad:L.layerGroup().addTo(map),exact:L.layerGroup().addTo(map),approx:L.layerGroup().addTo(map),kilns:L.layerGroup().addTo(map),zones:L.layerGroup().addTo(map)};
  var STY={headsville:{color:'#f2c200',weight:7,opacity:.95},cr477:{color:'#e8590c',weight:6,opacity:.95},cr462:{color:'#2f9e44',weight:5},sh7:{color:'#495057',weight:6},rd460:{color:'#1971c2',weight:5},other:{color:'#868e96',weight:2.5,opacity:.8}};
  var COL={town:'#c92a2a',cemetery:'#2b8a3e',marker:'#1d6fd6',crm:'#d9480f',kiln:'#7b3fa0',zone:'#d9480f'};
  var byId={};
  function photoOpen(list,i){window.HLB.open(list.map(function(p){return{href:p.full,alt:p.cap,cap:p.cap+(p.src?' <br><small>Source: <a target="_blank" rel="noopener" href="'+p.url+'">'+p.src+'</a></small>':'')}}),i)}
  function bindPopup(layer,p){
    layer.bindPopup(p.popup,{maxWidth:320,autoPanPadding:[30,30]});
    layer.on('popupopen',function(e){var el=e.popup.getElement();el.querySelectorAll('img[data-i]').forEach(function(im){im.onclick=function(){photoOpen(p.photos,+im.getAttribute('data-i'))}})});
    layer.bindTooltip(p.short||p.name,{className:'place-tip',direction:'top',offset:[0,-8]});
  }
  Promise.all([fetch('data/roads.geojson').then(function(r){return r.json()}),fetch('data/places.json').then(function(r){return r.json()})]).then(function(res){
    var roads=res[0],places=res[1];
    L.geoJSON(roads,{filter:function(f){return f.properties.cls!=='hist'},style:function(f){return STY[f.properties.cls]||STY.other},
      onEachFeature:function(f,l){l.bindPopup('<h4>'+f.properties.name+'</h4><div>'+f.properties.note+'</div><div class="pop-src">Geometry: '+f.properties.src+'</div>');
        if(f.properties.cls!=='other')l.bindTooltip(f.properties.label||f.properties.name,{sticky:true})}}).addTo(groups.roads);
    L.geoJSON(roads,{filter:function(f){return f.properties.cls==='hist'},style:function(){return{color:'#e8590c',weight:5,dashArray:'8 8',opacity:.95}},
      onEachFeature:function(f,l){l.bindPopup('<h4>'+f.properties.name+'</h4><div>'+f.properties.note+'</div><div class="pop-src">Geometry: '+f.properties.src+'</div>');l.bindTooltip(f.properties.label,{sticky:true})}}).addTo(groups.histroad);
    // road labels
    roads.features.forEach(function(f){if(!f.properties.labelAt)return;L.marker(f.properties.labelAt,{interactive:false,icon:L.divIcon({className:'',html:'<span class="road-label'+(f.properties.cls==='headsville'?' hr':'')+(f.properties.cls==='cr462'?' anchor-right':'')+'">'+f.properties.label+'</span>',iconSize:null})}).addTo(f.properties.cls==='hist'?groups.histroad:groups.roads)});
    places.forEach(function(p){
      var c=COL[p.kind]||'#333',layer,g;
      if(p.kind==='zone'){layer=L.circle([p.lat,p.lon],{radius:p.radius,color:c,weight:2,dashArray:'6 6',fillOpacity:.08});bindPopup(layer,p);layer.addTo(groups.zones);byId[p.id]=layer;return}
      if(p.precision==='Exact'){
        layer=L.circleMarker([p.lat,p.lon],{radius:p.kind==='town'?10:8,color:'#fff',weight:2.5,fillColor:c,fillOpacity:1});
        g=groups.exact;
      }else{
        var ring=L.circle([p.lat,p.lon],{radius:p.radius||250,color:c,weight:1.5,dashArray:'5 6',fillColor:c,fillOpacity:.10,interactive:false});
        layer=L.circleMarker([p.lat,p.lon],{radius:8,color:c,weight:3,dashArray:'3 3',fillColor:'#fff',fillOpacity:.9});
        g=p.kind==='kiln'&&p.regional?groups.kilns:groups.approx;
        ring.addTo(g);
      }
      bindPopup(layer,p);layer.addTo(g);byId[p.id]=layer;
      if(p.kind==='kiln'&&!p.regional&&p.precision!=='Exact'){} 
    });
    // list
    var ul=document.getElementById('place-list');
    places.forEach(function(p){var li=document.createElement('li');li.innerHTML='<span class="badge '+(p.precision==='Exact'?'exact':'approx')+'">'+(p.precision==='Exact'?'Exact':'Approx')+'</span> '+p.name;
      li.onclick=function(){var l=byId[p.id];var gg=null;for(var k in groups){if(groups[k].hasLayer(l)){gg=k}}if(gg&&!map.hasLayer(groups[gg])){map.addLayer(groups[gg]);var cb=document.querySelector('[data-layer='+gg+']');if(cb)cb.checked=true}
        map.flyTo([p.lat,p.lon],p.regional?13:16,{duration:.8});setTimeout(function(){l.openPopup()},850);if(window.innerWidth<700)togglePanel(false)};ul.appendChild(li)});
    var m=location.hash.match(/place=([\w-]+)/);if(m&&byId[m[1]]){var pp=places.filter(function(q){return q.id===m[1]})[0];map.setView([pp.lat,pp.lon],16);byId[m[1]].openPopup()}
  });
  // controls
  document.querySelectorAll('[data-layer]').forEach(function(cb){cb.addEventListener('change',function(){var g=cb.getAttribute('data-layer');var lyr=g==='topo'?null:groups[g];
    if(g==='topo'){var v=cb.checked?(+document.getElementById('topo-op').value/100):0;topo.setOpacity(v);return}
    if(cb.checked)map.addLayer(lyr);else map.removeLayer(lyr)})});
  var op=document.getElementById('topo-op'),opv=document.getElementById('topo-op-v'),tcb=document.querySelector('[data-layer=topo]');
  op.addEventListener('input',function(){opv.textContent=op.value+'%';if(+op.value>0)tcb.checked=true;topo.setOpacity(tcb.checked?op.value/100:0)});
  document.getElementById('btn-local').onclick=function(){map.flyToBounds([[31.255,-96.505],[31.287,-96.462]],{duration:.8})};
  document.getElementById('btn-region').onclick=function(){map.addLayer(groups.kilns);document.querySelector('[data-layer=kilns]').checked=true;map.flyToBounds([[31.255,-96.51],[31.44,-96.41]],{duration:.8})};
  document.getElementById('btn-topo').onclick=function(){op.value=75;op.dispatchEvent(new Event('input'));map.flyToBounds([[31.252,-96.51],[31.29,-96.46]],{duration:.8})};
  var panel=document.querySelector('.map-panel'),openBtn=document.querySelector('.panel-open');
  function togglePanel(show){panel.classList.toggle('collapsed',!show);openBtn.style.display=show?'none':'block'}
  document.querySelector('.panel-close').onclick=function(){togglePanel(false)};openBtn.onclick=function(){togglePanel(true)};
  if(window.innerWidth<700)togglePanel(false);
  map.fitBounds([[31.255,-96.505],[31.287,-96.462]]);
  var tq=location.search.match(/topo=(\d+)/);if(tq){op.value=tq[1];op.dispatchEvent(new Event('input'))}
})();
