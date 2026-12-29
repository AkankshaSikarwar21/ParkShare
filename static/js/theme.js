(() => {
  let theme;
  try { theme=localStorage.getItem('parkshare-theme'); } catch {}
  if(theme!=='dark' && theme!=='light') theme=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
  function apply(value,save) {
    theme=value;
    document.documentElement.dataset.bsTheme=value;
    document.documentElement.dataset.psTheme=value;
    const button=document.getElementById('ps-theme-toggle');
    if(button){button.textContent=value==='dark'?'☀ Light':'☾ Dark';button.setAttribute('aria-label','Switch color theme');button.setAttribute('aria-pressed',String(value==='dark'))}
    if(save){try{localStorage.setItem('parkshare-theme',value)}catch{};window.dispatchEvent(new CustomEvent('parkshare-theme-change',{detail:value}))}
  }
  apply(theme,false);
  document.addEventListener('DOMContentLoaded',()=>{
    const button=document.getElementById('ps-theme-toggle');
    apply(theme,false);
    button?.addEventListener('click',()=>apply(theme==='dark'?'light':'dark',true));
  });
})();
