# Applies the latest design fixes to the published site (run by the deploy workflow).
import glob, re
CSS = r""".tagbar{display:flex;gap:8px;align-items:center;margin:8px 0 28px;flex-wrap:wrap;background:none;padding:0;border-radius:0;color:inherit}
.tagbar span{background:#1E6F63;color:#fff;font-size:12px;font-weight:600;padding:7px 14px;border-radius:999px;white-space:nowrap}
.tagbar i{display:none}
/* ---------- Mobile polish ---------- */
@media (max-width:600px){
 .wrap{width:calc(100% - 40px)}
 .section{padding:56px 0}
 .section-head{margin-bottom:28px}
 .hero{padding:52px 0 44px}
 .hero .wrap{gap:36px}
 .hero h1{font-size:34px}
 .orbit{width:min(240px,62vw)}
 .orbit .tag span{font-size:13px;padding:6px 14px}
 .page-hero{padding:52px 0 44px}
 .page-hero p,.sx-hero-text p{font-size:16px}
 .sx-hero{padding-top:52px}
 .sx-hero h1{font-size:38px;margin-bottom:16px}
 .sx-stats-wrap{margin-top:36px;padding:22px 0 36px}
 .sx-stats{gap:26px 0}
 .sx-stat b{font-size:36px;margin-bottom:8px}
 .sx-stat span{font-size:13px}
 .mv-hero{padding-bottom:44px}
 .connect{padding:56px 0}
 .newsletter{padding:20px 16px;border-radius:18px}
 .form-card{padding:20px 14px;border-radius:18px}
 .form-card h3{margin:2px 4px 14px}
 .msform-link{margin-top:8px}
 /* product grid: two per row */
 .products{grid-template-columns:repeat(2,minmax(0,1fr))}
 .product{padding-bottom:16px;border-bottom:1px solid #fff}
 .product:nth-child(2n){border-right:0}
 .product .img{height:190px}
 .product .img .prod,.product .img .slide.prod{inset:30px 10px 30px;width:calc(100% - 20px);height:calc(100% - 60px)}
 .product .badge{top:10px;left:10px;font-size:11px}
 .product .meta{padding:10px 12px 0;font-size:13px;line-height:1.35}
 /* home mission cards: closed boxes when stacked */
 .cap{border-bottom:2px solid var(--rust);border-radius:18px;padding:22px 22px 18px}
 /* audio chapters */
 .chapter{grid-template-columns:34px 1fr;gap:4px 12px;padding:18px 18px 20px;align-items:start}
 .chapter .no{font-size:22px;line-height:1.2}
 .chapter > a.btn{grid-column:2;justify-self:start;margin-top:10px}
 /* cards & panels */
 .sx-goal{padding:24px 22px}
 .sx-goal-top{margin-bottom:14px}
 .sx-ico{width:46px;height:46px}
 .sx-problem{gap:28px}
 .sx-photo{border-radius:18px}
 .sx-quote{margin:20px 0;font-size:19px}
 .sx-cycle{gap:30px 14px}
 .sx-node{width:70px;height:70px;margin-bottom:14px}
 .sx-node svg{width:28px;height:28px}
 .sx-step h3{font-size:17px}
 .sx-step p{font-size:14px}
 .sx-loop{margin-top:32px;font-size:14px;border-radius:16px;padding:10px 16px}
 .sx-sdg-wrap{gap:36px}
 .sx-sdg{padding:14px 16px;gap:14px}
 .sx-sdg-n{width:44px;height:44px;font-size:20px;line-height:44px}
 .sx-sdg-fig{padding:18px 12px 20px;border-radius:18px}
 .sx-grid{gap:5px}
 .sx-cta{padding:48px 0}
 .sx-cta .wrap{gap:22px}
 .sx-cta-btn{width:100%;text-align:center;justify-content:center}
 .mv-pair{gap:18px}
 .mv-panel{padding:28px 22px;border-radius:20px}
 .mv-ico{top:24px;right:22px;width:46px;height:46px}
 .mv-statement{font-size:20px}
 .mv-team{margin-top:36px;border-radius:18px}
 .px-group{margin-top:36px}
 .px-group-head h3{font-size:20px}
 .px-cards{gap:16px}
 .px-logo{aspect-ratio:2/1}
 .px-body{padding:18px 20px 22px}
 footer.site{padding:28px 0}
 .logo-big img{width:min(260px,80%)}
 .connect h2{font-size:30px}
}
"""
for f in glob.glob("_site/**/*.html", recursive=True):
    h = open(f, encoding="utf-8").read()
    if "/* ---------- Mobile polish" not in h:
        h = h.replace("</style>", CSS + "</style>", 1)
    h = re.sub(r'\s*<div class="swatches"[^>]*>.*?</div>', "", h, flags=re.S)
    h = re.sub(r'\s*<div class="pdp-colours">.*?<div class="pdp-sw"></div></div>', "", h, flags=re.S)
    h = re.sub(r"\n[^\n]*\$\('\.pdp-sw'\)[^\n]*", "", h)
    open(f, "w", encoding="utf-8").write(h)
print("patched")

REC = r"""<script>/* recorded narration: the Listen bar plays the page's MP3 when it exists, else the device voice */
(function(){
  var bar=document.getElementById('reader'); if(!bar) return;
  var C=['index','mission','sustainability','ethics','partners','feedback'];
  var seg=location.pathname.split('/').filter(Boolean), file=(seg[seg.length-1]||'index.html');
  if(!/\.html$/.test(file)){file='index.html';}
  var lang=(seg.length>1&&/^(pt|de|es|fr|it|uk|ru|pl)$/.test(seg[seg.length-2]))?seg[seg.length-2]:'en';
  var n=C.indexOf(file.replace('.html','')); if(n<0) return;
  var src='audio/'+lang+'/'+('0'+(n+1)).slice(-2)+'-'+C[n]+'.mp3';
  var a=new Audio(), ok=false;
  a.preload='metadata'; a.src=src;
  a.addEventListener('loadedmetadata',function(){ok=true;ui();});
  function t(s){s=Math.floor(s||0);return Math.floor(s/60)+':'+('0'+s%60).slice(-2);}
  function ui(){ if(!ok) return; var p=bar.querySelector('.play'), on=!a.paused;
    p.textContent=on?'❚❚':'▶'; p.setAttribute('aria-label',on?'Pause':'Play');
    bar.querySelector('.progress').textContent=t(a.currentTime)+' / '+t(a.duration); }
  ['timeupdate','play','pause','ended'].forEach(function(e){a.addEventListener(e,ui);});
  function stopIt(e){e.preventDefault();e.stopImmediatePropagation();}
  function open(){ bar.classList.add('open'); ui(); a.play().catch(function(){}); }
  document.addEventListener('click',function(e){
    if(!ok) return;
    var b=e.target.closest('[data-listen]');
    if(b){stopIt(e);open();return;}
    if(!bar.contains(e.target)) return;
    if(e.target.closest('.play')){stopIt(e);a.paused?a.play():a.pause();}
    else if(e.target.closest('.prev')){stopIt(e);a.currentTime=Math.max(0,a.currentTime-15);}
    else if(e.target.closest('.next')){stopIt(e);a.currentTime=Math.min(a.duration||0,a.currentTime+15);}
    else if(e.target.closest('.close')){a.pause();}
  },true);
  bar.querySelector('select').addEventListener('change',function(e){a.playbackRate=parseFloat(e.target.value)||1;},true);
  document.addEventListener('keydown',function(e){ if(ok&&e.altKey&&(e.key==='l'||e.key==='L')){stopIt(e); bar.classList.contains('open')?(a.paused?a.play():a.pause()):open();} },true);
  if(/[?&]listen=1/.test(location.search)) a.addEventListener('loadedmetadata',function(){ try{window.speechSynthesis&&speechSynthesis.cancel();}catch(x){} bar.classList.add('open'); ui(); },{once:true});
})();
</script>"""
SWAP = {
"The live narration uses your device’s built-in voice. Recorded narrations by the team will be added below.": "Each page has a recorded narration with a natural voice; where a recording is not available, the narration uses your device’s built-in voice.",
"A narração ao vivo usa a voz do seu dispositivo. As narrações gravadas pela equipa serão adicionadas abaixo.": "Cada página tem uma narração gravada com uma voz natural; quando não há gravação, a narração usa a voz do seu dispositivo.",
"Die Live-Sprachausgabe nutzt die integrierte Stimme Ihres Geräts. Vom Team aufgenommene Sprachfassungen folgen unten.": "Jede Seite hat eine aufgezeichnete Erzählung mit natürlicher Stimme; wo keine Aufnahme verfügbar ist, nutzt die Erzählung die integrierte Stimme Ihres Geräts.",
"La narración en directo usa la voz integrada de tu dispositivo. Las narraciones grabadas por el equipo se añadirán abajo.": "Cada página tiene una narración grabada con una voz natural; cuando no hay grabación, la narración usa la voz integrada de tu dispositivo.",
"La narration en direct utilise la voix intégrée de votre appareil. Les narrations enregistrées par l’équipe seront ajoutées ci-dessous.": "Chaque page dispose d’une narration enregistrée avec une voix naturelle ; lorsqu’aucun enregistrement n’est disponible, la narration utilise la voix intégrée de votre appareil.",
"La narrazione dal vivo usa la voce integrata del tuo dispositivo. Le narrazioni registrate dal team saranno aggiunte qui sotto.": "Ogni pagina ha una narrazione registrata con una voce naturale; quando la registrazione non è disponibile, la narrazione usa la voce integrata del tuo dispositivo.",
"Жива озвучка використовує вбудований голос вашого пристрою. Записи від команди буде додано нижче.": "Кожна сторінка має записане озвучення природним голосом; якщо запису немає, озвучення використовує вбудований голос вашого пристрою.",
"Живая озвучка использует встроенный голос вашего устройства. Записи от команды будут добавлены ниже.": "У каждой страницы есть записанное озвучивание естественным голосом; если записи нет, используется встроенный голос вашего устройства.",
"Narracja na żywo korzysta z wbudowanego głosu Twojego urządzenia. Nagrania zespołu zostaną dodane poniżej.": "Każda strona ma nagraną narrację naturalnym głosem; gdy nagranie jest niedostępne, narracja korzysta z wbudowanego głosu urządzenia."
}
for f in glob.glob("_site/**/*.html", recursive=True):
    h = open(f, encoding="utf-8").read()
    if "recorded narration:" not in h:
        h = h.replace("</body>", REC + "\n</body>", 1)
    for a, b in SWAP.items():
        h = h.replace(a, b)
    open(f, "w", encoding="utf-8").write(h)
print("recordings wired")
