(() => {
  const stops=[
    ['Gateway of India',72.8347,18.9220],['CSM Terminus',72.8354,18.9402],
    ['Marine Drive',72.8233,18.9355],['Haji Ali Dargah',72.8081,18.9827],
    ['Bandra–Worli Sea Link',72.8177,19.0368],['Goregaon',72.8486,19.1551]
  ];
  const root=document.getElementById('city-tour'), host=document.getElementById('tour-map');
  if(!root||!host)return;
  const cards=[...root.querySelectorAll('[data-stop]')],status=document.getElementById('tour-status');
  const play=document.getElementById('tour-play'),ns='http://www.w3.org/2000/svg';
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const project=([lng,lat])=>[(lng-72.785)*6200,(19.17-lat)*3200];
  const xy=p=>project(p).map(n=>n.toFixed(1)).join(' ');
  function node(tag,attrs,parent){const el=document.createElementNS(ns,tag);Object.entries(attrs).forEach(([k,v])=>el.setAttribute(k,v));parent?.append(el);return el}
  const svg=node('svg',{viewBox:'0 0 650 850',width:'100%',height:'100%',role:'img','aria-label':'Illustrated Mumbai route map'},host);
  const defs=node('defs',{},svg), clip=node('clipPath',{id:'tour-land'},defs);
  const coast=[[72.88,19.18],[72.88,18.91],[72.827,18.91],[72.825,18.923],[72.814,18.928],[72.815,18.945],[72.802,18.960],[72.806,18.978],[72.806,18.994],[72.815,19.012],[72.822,19.023],[72.817,19.037],[72.826,19.050],[72.825,19.065],[72.836,19.082],[72.833,19.101],[72.839,19.12],[72.838,19.14],[72.845,19.16],[72.84,19.18]];
  const polygon='M'+coast.map(xy).join(' L')+' Z';
  node('path',{d:polygon},clip);
  node('rect',{width:650,height:850,fill:'#b9d9d4'},svg);
  const wave=node('pattern',{id:'tour-waves',width:26,height:18,patternUnits:'userSpaceOnUse'},defs);
  node('path',{d:'M2 10q4 -3 8 0t8 0',stroke:'#8bbdb3',fill:'none','stroke-width':1},wave);
  node('rect',{width:650,height:850,fill:'url(#tour-waves)'},svg);
  node('path',{d:polygon,fill:'#e9e7ce',stroke:'#94b6a4','stroke-width':3},svg);
  const land=node('g',{'clip-path':'url(#tour-land)'},svg);
  let seed=61;function rand(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}
  const grid=node('g',{transform:'rotate(-18 320 425)'},land);
  for(let x=-400;x<1100;x+=26){
    node('path',{d:'M'+x+' -400 V1250',stroke:'#f9f4de','stroke-width':4},grid);
    for(let y=-390;y<1200;y+=24){
      if(rand()<.16)node('rect',{x:x+4,y,width:18,height:16,rx:3,fill:'#a9c49c'},grid);
      else node('rect',{x:x+5,y,width:8+rand()*9,height:8+rand()*9,rx:1,fill:['#cdb99c','#d6c7a8','#c5b79c'][Math.floor(rand()*3)]},grid);
    }
  }
  for(let y=-400;y<1250;y+=24)node('path',{d:'M-400 '+y+' H1100',stroke:'#f9f4de','stroke-width':4},grid);
  const waypoints=[[72.8347,18.922],[72.835,18.929],[72.8354,18.9402],[72.830,18.938],[72.8233,18.9355],[72.815,18.947],[72.811,18.961],[72.8081,18.9827],[72.816,19.006],[72.819,19.023],[72.8177,19.0368],[72.828,19.050],[72.832,19.074],[72.835,19.100],[72.842,19.128],[72.8486,19.1551]];
  const route=node('path',{fill:'none',stroke:'#e47c47','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},svg);
  const under=node('path',{fill:'none',stroke:'#fff6d9','stroke-width':7,'stroke-linecap':'round','stroke-linejoin':'round'},svg);
  svg.insertBefore(under,route);
  const pins=node('g',{},svg);
  stops.forEach(([name,lng,lat],i)=>{
    const [x,y]=project([lng,lat]),g=node('g',{transform:'translate('+x+' '+y+')',tabindex:0,role:'button','aria-label':name,style:'cursor:pointer'},pins);
    node('circle',{r:6,fill:'#21664b',stroke:'#fff8df','stroke-width':2},g);
    node('text',{x:9,y:-6,fill:'#264b39','font-size':10,'font-weight':800,stroke:'#f6f1da','stroke-width':3,'paint-order':'stroke'},g).textContent=name;
    g.onclick=()=>go(i);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go(i)}};
  });
  const car=node('g',{},svg);
  node('rect',{x:-7,y:-4,width:14,height:8,rx:3,fill:'#f5a24c',stroke:'#723d22','stroke-width':1.5},car);
  node('path',{d:'M-3 -3 H3 L5 0 H-5Z',fill:'#d5e9df'},car);
  let pathLength=0,indices=[],progress=0,playing=false,frame=0,last=0,live=null,liveCar=null,road=null;
  let follow=true,zoom=1,box=[0,0,440,330];
  function view(x,y,w,h){
    box=[Math.max(0,Math.min(650-w,x)),Math.max(0,Math.min(850-h,y)),w,h];
    svg.setAttribute('viewBox',box.join(' '));
  }
  function focusPoint(x,y){
    const w=Math.min(650,440/zoom),h=w*.75;
    view(x-w/2,y-h/2,w,h);
  }
  function setRoute(points){
    const d='M'+points.map(xy).join(' L');route.setAttribute('d',d);under.setAttribute('d',d);
    pathLength=route.getTotalLength();
    indices=stops.map(([,lng,lat])=>{
      const [x,y]=project([lng,lat]);let best=0,dist=Infinity;
      for(let n=0;n<=800;n++){const p=route.getPointAtLength(pathLength*n/800),v=(p.x-x)**2+(p.y-y)**2;if(v<dist){dist=v;best=n/800}}
      return best*pathLength;
    });
    indices[0]=0;indices[indices.length-1]=pathLength;
    draw(progress);
  }
  function draw(value){
    progress=Math.max(0,Math.min(1,value));
    const scaled=progress*(stops.length-1),i=Math.min(stops.length-2,Math.floor(scaled)),f=scaled-i;
    const active=progress===1?stops.length-1:i;
    cards.forEach((c,k)=>c.classList.toggle('is-active',k===active));
    document.getElementById('tour-current').textContent=stops[active][0];
    document.getElementById('tour-count').textContent=String(active+1).padStart(2,'0')+' / 06';
    if(!pathLength)return;
    const distance=indices[i]+f*(indices[i+1]-indices[i]),p=route.getPointAtLength(distance);
    car.setAttribute('transform','translate('+p.x+' '+p.y+')');
    if(live&&liveCar&&road){
      const lng=p.x/6200+72.785,lat=19.17-p.y/3200;
      liveCar.setLngLat([lng,lat]);
      if(!reduce&&follow)live.jumpTo({center:[lng,lat],zoom:13.4});
    }
    if(follow)focusPoint(p.x,p.y);
  }
  function pause(){playing=false;cancelAnimationFrame(frame);last=0;play.textContent='▶ Play ride'}
  function go(i){pause();follow=true;popup.hidden=true;draw(i/(stops.length-1))}
  function tick(t){if(!playing)return;if(last)draw(progress+(t-last)/45000);last=t;if(progress>=1){pause();return}frame=requestAnimationFrame(tick)}
  play.disabled=false;play.onclick=()=>{if(playing){pause();return}follow=true;popup.hidden=true;if(progress>=1)draw(0);playing=true;last=0;play.textContent='Ⅱ Pause ride';frame=requestAnimationFrame(tick)};
  cards.forEach((c,i)=>c.querySelector('button').onclick=()=>{go(i);c.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'})});
  let queued=false;
  window.addEventListener('scroll',()=>{
    if(queued)return;queued=true;requestAnimationFrame(()=>{
      queued=false;if(playing)return;
      const anchor=innerHeight*.53,first=cards[0].getBoundingClientRect().top,end=cards.at(-1).getBoundingClientRect().top;
      if(first<=anchor&&end>=anchor-100){
        let value=0;
        for(let i=0;i<cards.length-1;i++){const a=cards[i].getBoundingClientRect().top,b=cards[i+1].getBoundingClientRect().top;if(anchor>=a)value=(i+Math.min(1,(anchor-a)/(b-a)))/(cards.length-1)}
        draw(value);
      }
    });
  },{passive:true});
  setRoute(waypoints);
  status.textContent='Illustrated route · approximate streets';
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),10000);
  const coords=stops.map(s=>s.slice(1).join(',')).join(';');
  fetch('https://router.project-osrm.org/route/v1/driving/'+coords+'?overview=full&geometries=geojson',{signal:controller.signal})
    .then(r=>{if(!r.ok)throw Error();return r.json()})
    .then(data=>{
      const points=data.routes?.[0]?.geometry?.coordinates;
      if(!points||points.length<2)throw Error();
      road=points;setRoute(points);status.textContent='Road route · illustrated map';
      installLiveRoute();
    }).catch(()=>{}).finally(()=>clearTimeout(timer));
  // Parking locations remain accessible even when external map services are down.
  const raw=document.getElementById('ps-map-spaces');
  const spaces=raw?JSON.parse(raw.textContent):[];
  const popup=document.createElement('div');popup.className='tour-local-popup';popup.hidden=true;host.append(popup);
  function showSpace(s){
    popup.replaceChildren();
    const title=document.createElement('strong');title.textContent=s.title;
    const p=document.createElement('p');p.textContent=s.address+' · ₹'+s.price+'/hr';
    const a=document.createElement('a');a.href='https://www.google.com/maps/dir/?api=1&destination='+s.latitude+','+s.longitude;a.target='_blank';a.rel='noopener';a.textContent='Directions ↗';
    const book=document.createElement('a');book.className='tour-book';book.textContent='Book space';book.href=host.dataset.bookingUrl.replace('/0/','/'+s.id+'/');
    const b=document.createElement('button');b.textContent='×';b.setAttribute('aria-label','Close parking details');b.onclick=()=>popup.hidden=true;
    popup.append(title,p,book,a,b);popup.hidden=false;
  }
  spaces.forEach(s=>{
    const [x,y]=project([s.longitude,s.latitude]);
    if(x<0||x>650||y<0||y>850)return;
    const g=node('g',{transform:'translate('+x+' '+y+')',tabindex:0,role:'button',style:'cursor:pointer'},pins);
    node('circle',{r:6,fill:'#20825e',stroke:'white','stroke-width':2},g);
    node('text',{x:0,y:3,'text-anchor':'middle',fill:'white','font-size':8,'font-weight':800},g).textContent='P';
    function show(){follow=false;showSpace(s)}
    g.onclick=show;g.onkeydown=e=>{if(e.key==='Enter')show()};
  });
  const controls=document.createElement('div');controls.className='tour-local-controls';
  controls.setAttribute('aria-label','Map controls');host.append(controls);
  function control(label,text,action){
    const b=document.createElement('button');b.type='button';b.textContent=text;b.title=label;b.setAttribute('aria-label',label);b.onclick=action;controls.append(b);
  }
  function changeZoom(factor,point){
    if(live&&!liveBox.hidden){factor>1?live.zoomIn():live.zoomOut();return}
    follow=false;
    const [x,y,w,h]=box,cx=point?.x??x+w/2,cy=point?.y??y+h/2;
    const nw=Math.max(110,Math.min(650,w/factor)),nh=nw*.75;
    view(cx-(cx-x)/w*nw,cy-(cy-y)/h*nh,nw,nh);
  }
  control('Zoom in','+',()=>changeZoom(1.4));
  control('Zoom out','−',()=>changeZoom(1/1.4));
  control('Follow the car','⌖',()=>{
    follow=true;zoom=1;popup.hidden=true;
    if(live&&!liveBox.hidden)live.jumpTo({center:carPosition(),zoom:13.4});
    draw(progress);
  });
  function carPosition(){
    const scaled=progress*(stops.length-1),i=Math.min(stops.length-2,Math.floor(scaled)),f=scaled-i;
    const distance=indices[i]+f*(indices[i+1]-indices[i]);
    const p=route.getPointAtLength(Math.max(0,Math.min(pathLength,distance||0)));
    return [p.x/6200+72.785,19.17-p.y/3200];
  }
  function localPoint(e,matrix=svg.getScreenCTM().inverse()){
    return new DOMPoint(e.clientX,e.clientY).matrixTransform(matrix);
  }
  let drag=null,ignoreClick=false;
  svg.style.touchAction='none';
  svg.addEventListener('pointerdown',e=>{
    if(e.button!==0)return;
    const matrix=svg.getScreenCTM().inverse(),p=localPoint(e,matrix);
    drag={id:e.pointerId,matrix,p,box:[...box],sx:e.clientX,sy:e.clientY,moved:false};
  });
  window.addEventListener('pointermove',e=>{
    if(!drag||drag.id!==e.pointerId)return;
    if(!drag.moved&&Math.hypot(e.clientX-drag.sx,e.clientY-drag.sy)<5)return;
    drag.moved=true;follow=false;
    const p=localPoint(e,drag.matrix),[x,y,w,h]=drag.box;
    view(x+drag.p.x-p.x,y+drag.p.y-p.y,w,h);
  });
  function endDrag(e){if(drag?.id===e.pointerId){ignoreClick=drag.moved;drag=null;setTimeout(()=>ignoreClick=false,0)}}
  window.addEventListener('pointerup',endDrag);window.addEventListener('pointercancel',endDrag);
  svg.addEventListener('click',e=>{if(ignoreClick){e.preventDefault();e.stopImmediatePropagation()}},true);
  svg.addEventListener('wheel',e=>{
    if(!e.ctrlKey&&!e.metaKey)return;
    e.preventDefault();changeZoom(e.deltaY<0?1.2:1/1.2,localPoint(e));
  },{passive:false});
  const picker=document.createElement('select');picker.className='tour-space-picker';
  picker.setAttribute('aria-label','Find a parking space');
  const placeholder=document.createElement('option');placeholder.value='';placeholder.textContent='Find a parking space';picker.append(placeholder);
  spaces.forEach((s,i)=>{const opt=document.createElement('option');opt.value=String(i);opt.textContent=s.title;picker.append(opt)});
  host.parentElement.querySelector('.tour-map-footer').prepend(picker);
  picker.onchange=()=>{
    if(picker.value==='')return;
    const s=spaces[Number(picker.value)];if(!s)return;
    pause();follow=false;
    if(live&&!liveBox.hidden)live.flyTo({center:[s.longitude,s.latitude],zoom:15});
    else{
      const [x,y]=project([s.longitude,s.latitude]);
      if(x>=0&&x<=650&&y>=0&&y<=850)focusPoint(x,y);
      else status.textContent='Outside illustrated area · use Street map for its location';
    }
    showSpace(s);
  };
  const mapHint=document.createElement('span');mapHint.className='tour-map-hint';
  mapHint.textContent='Drag to pan · Ctrl + scroll to zoom';host.parentElement.querySelector('.tour-map-footer').append(mapHint);
  const liveBox=document.createElement('div');liveBox.className='tour-live-map';liveBox.hidden=true;host.append(liveBox);
  const switcher=document.createElement('button');switcher.type='button';switcher.className='tour-map-switch';switcher.textContent='Street map';
  host.parentElement.querySelector('.tour-map-footer').prepend(switcher);
  function loadAsset(tag,url){
    return new Promise((resolve,reject)=>{
      const el=document.createElement(tag);
      if(tag==='script')el.src=url;else{el.rel='stylesheet';el.href=url}
      const timer=setTimeout(()=>{el.remove();reject(Error('timeout'))},10000);
      el.onload=()=>{clearTimeout(timer);resolve()};el.onerror=()=>{clearTimeout(timer);el.remove();reject(Error('load failed'))};
      document.head.append(el);
    });
  }
  function installLiveRoute(){
    if(!live||!live.isStyleLoaded()||!road)return;
    if(!live.getSource('tour-road')){
      live.addSource('tour-road',{type:'geojson',data:{type:'Feature',geometry:{type:'LineString',coordinates:road}}});
      live.addLayer({id:'tour-road',type:'line',source:'tour-road',paint:{'line-color':'#e47c47','line-width':4}});
    }
    if(!liveCar){const el=document.createElement('div');el.className='tour-car';el.textContent='🚕';liveCar=new maplibregl.Marker({element:el}).setLngLat(road[0]).addTo(live)}
    draw(progress);
  }
  switcher.onclick=async()=>{
    if(live){liveBox.hidden=!liveBox.hidden;svg.style.visibility=liveBox.hidden?'visible':'hidden';switcher.textContent=liveBox.hidden?'Street map':'Illustrated map';if(!liveBox.hidden)live.resize();return}
    switcher.disabled=true;switcher.textContent='Connecting…';
    try{
      if(!window.maplibregl)await Promise.all([
        loadAsset('script','https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.js'),
        loadAsset('link','https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.css')
      ]);
      liveBox.hidden=false;
      live=new maplibregl.Map({container:liveBox,style:'https://tiles.openfreemap.org/styles/'+(document.documentElement.dataset.psTheme==='dark'?'dark':'liberty'),center:[72.8347,18.922],zoom:13});
      await new Promise((resolve,reject)=>{
        const timer=setTimeout(()=>reject(Error('Map timed out')),12000);
        live.once('load',()=>{clearTimeout(timer);resolve()});
      });
      live.addControl(new maplibregl.NavigationControl(),'top-right');
      live.on('dragstart',()=>{follow=false});
      live.on('zoomstart',e=>{if(e.originalEvent)follow=false});
      stops.forEach(([name,lng,lat])=>new maplibregl.Marker({color:'#21664b'}).setLngLat([lng,lat]).setPopup(new maplibregl.Popup().setText(name)).addTo(live));
      spaces.forEach(s=>{const box=document.createElement('div'),a=document.createElement('a');box.textContent=s.title+' · ';a.textContent='Book space';a.href=host.dataset.bookingUrl.replace('/0/','/'+s.id+'/');box.append(a);new maplibregl.Marker({color:'#259c71'}).setLngLat([s.longitude,s.latitude]).setPopup(new maplibregl.Popup().setDOMContent(box)).addTo(live)});
      svg.style.visibility='hidden';switcher.textContent='Illustrated map';installLiveRoute();
    }catch(e){
      if(live)live.remove();live=null;liveCar=null;liveBox.hidden=true;svg.style.visibility='visible';
      switcher.textContent='Street map';status.textContent='Street map unavailable. Illustrated map remains available.';
    }finally{switcher.disabled=false}
  };
  window.addEventListener('parkshare-theme-change',e=>{
    if(live){live.setStyle('https://tiles.openfreemap.org/styles/'+(e.detail==='dark'?'dark':'liberty'),{diff:false});live.once('style.load',installLiveRoute)}
  });
})();
