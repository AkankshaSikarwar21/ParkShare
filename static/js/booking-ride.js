(() => {
  const svg=document.querySelector('.ride-scene svg'),button=document.getElementById('ride-motion');
  if(!svg||!button)return;
  let paused=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function update(){if(paused)svg.pauseAnimations();else svg.unpauseAnimations();button.textContent=paused?'▶ Play traffic':'Ⅱ Pause traffic';button.setAttribute('aria-pressed',String(paused))}
  update();button.onclick=()=>{paused=!paused;update()};
  document.querySelectorAll('[data-vehicle]').forEach(b=>b.onclick=()=>{
    const vehicle=b.dataset.vehicle;
    document.querySelectorAll('[data-vehicle]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
    svg.querySelector('.ride-car').style.opacity=vehicle==='car'?'1':'.55';
    svg.querySelector('.ride-bike').style.opacity=vehicle==='bike'?'1':'.55';
  });
})();
