(() => {
  const status = document.getElementById('ps-map-status');
  const button = document.getElementById('ps-ride');
  const spaces = JSON.parse(document.getElementById('ps-map-spaces').textContent);
  if (!window.maplibregl) {
    status.textContent = 'Map library unavailable. Use parking search below.';
    return;
  }
  let map;
  try {
    map = new maplibregl.Map({
      container: 'ps-map',
      style: 'https://tiles.openfreemap.org/styles/liberty',
      center: [72.83, 18.93], zoom: 12
    });
  } catch (error) {
    status.textContent = 'Map rendering unavailable in this browser.';
    return;
  }
  map.addControl(new maplibregl.NavigationControl(), 'top-left');
  map.on('error', () => { status.textContent = 'Map service unavailable. Use parking search if it does not load.'; });
  map.on('load', () => {
    const points = spaces.map(s => [s.longitude, s.latitude]);
    spaces.forEach(s => {
      const popup = document.createElement('div');
      const title = document.createElement('strong'); title.textContent = s.title;
      const address = document.createElement('p'); address.textContent = s.address + ' · ₹' + s.price + '/hr';
      const link = document.createElement('a'); link.textContent = 'Directions ↗';
      link.href = 'https://www.google.com/maps/dir/?api=1&destination=' + s.latitude + ',' + s.longitude;
      link.target = '_blank'; link.rel = 'noopener';
      popup.append(title, address, link);
      new maplibregl.Marker({color:'#218354'}).setLngLat([s.longitude,s.latitude])
        .setPopup(new maplibregl.Popup().setDOMContent(popup)).addTo(map);
    });
    if (points.length > 1) {
      const bounds = new maplibregl.LngLatBounds();
      points.forEach(p => bounds.extend(p));
      map.fitBounds(bounds, {padding:40,maxZoom:15});
    } else if (points.length === 1) map.jumpTo({center:points[0],zoom:15});
    status.textContent = points.length + ' mapped parking spaces';
    if (points.length < 2) return;
    status.textContent = 'Loading road route…';
    const coords = points.map(p => p.join(',')).join(';');
    fetch('https://router.project-osrm.org/route/v1/driving/' + coords + '?overview=full&geometries=geojson')
      .then(r => {if (!r.ok) throw Error(); return r.json();})
      .then(data => {
        const path = data.routes[0].geometry.coordinates;
        if (path.length < 2) throw Error();
        map.addSource('parking-route', {type:'geojson',data:{type:'Feature',geometry:{type:'LineString',coordinates:path}}});
        map.addLayer({id:'parking-route',type:'line',source:'parking-route',layout:{'line-join':'round','line-cap':'round'},paint:{'line-color':'#218354','line-width':4}});
        const icon = document.createElement('div'); icon.className = 'ps-car'; icon.textContent = '🚗';
        const car = new maplibregl.Marker({element:icon}).setLngLat(path[0]).addTo(map);
        const distances = [0];
        for (let i=1;i<path.length;i++) distances.push(distances[i-1]+Math.hypot(path[i][0]-path[i-1][0],path[i][1]-path[i-1][1]));
        const total = distances[distances.length-1];
        if (!total) return;
        let playing=false, progress=0, last=0;
        function frame(t) {
          if (!playing) return;
          if (last) progress=(progress+(t-last)/30000*total)%total;
          last=t;
          let i=1; while(i<distances.length-1 && distances[i]<progress) i++;
          const f=(progress-distances[i-1])/(distances[i]-distances[i-1]||1);
          car.setLngLat([path[i-1][0]+f*(path[i][0]-path[i-1][0]),path[i-1][1]+f*(path[i][1]-path[i-1][1])]);
          requestAnimationFrame(frame);
        }
        button.disabled=false;
        button.onclick=()=>{playing=!playing;last=0;button.textContent=playing?'Ⅱ Pause route':'▶ Play route';if(playing)requestAnimationFrame(frame);};
        status.textContent='Road route ready · '+points.length+' parking spaces';
      }).catch(()=>{status.textContent='Road routing unavailable. Select a pin for directions.';});
  });
})();
