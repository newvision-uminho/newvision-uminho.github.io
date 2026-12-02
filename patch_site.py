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

# --- 2026-11-30: content aligned with the preliminary report (v35) ---
import json
D = json.loads(r"""{"posts":{"en":["Updates","See on Instagram",["November 26, 2026","Talking to a future user","We showed the FlexiBag concept to a man with an upper-limb amputation. He said it would help him when shopping, asked for a breathable lining on the armband and advised us to launch at a low price to build a reputation first."],["October 20, 2026","Visiting MAGODER and JOIA","Split into two groups, we visited two footwear factories in Felgueiras. We saw how they cut and sew leather, learned that offcuts are one of their biggest problems, and both offered to give us theirs for the FlexiBag."]],"pt":["Novidades","Ver no Instagram",["26 de novembro de 2026","À conversa com um futuro utilizador","Mostrámos o conceito da FlexiBag a um homem com amputação do membro superior. Disse que o ajudaria nas compras, pediu um forro respirável para a braçadeira e aconselhou-nos a entrar no mercado com um preço baixo, para primeiro ganharmos reputação."],["20 de outubro de 2026","Visita à MAGODER e à JOIA","Divididos em dois grupos, visitámos duas fábricas de calçado em Felgueiras. Vimos como cortam e cosem a pele, percebemos que as aparas são um dos seus maiores problemas, e as duas ofereceram-se para nos ceder as suas para a FlexiBag."]],"de":["Neuigkeiten","Auf Instagram ansehen",["26. November 2026","Im Gespräch mit einem künftigen Nutzer","Wir haben das Konzept der FlexiBag einem Mann mit einer Amputation der oberen Gliedmaßen gezeigt. Er sagte, sie würde ihm beim Einkaufen helfen, wünschte sich ein atmungsaktives Futter für die Armmanschette und riet uns, mit einem niedrigen Preis zu starten, um uns zuerst einen Ruf aufzubauen."],["20. Oktober 2026","Besuch bei MAGODER und JOIA","In zwei Gruppen haben wir zwei Schuhfabriken in Felgueiras besucht. Wir haben gesehen, wie dort Leder geschnitten und genäht wird, erfahren, dass Lederreste eines ihrer größten Probleme sind, und beide haben angeboten, uns ihre Reste für die FlexiBag zu überlassen."]],"es":["Novedades","Ver en Instagram",["26 de noviembre de 2026","Hablando con un futuro usuario","Mostramos el concepto de la FlexiBag a un hombre con amputación del miembro superior. Nos dijo que le ayudaría al hacer la compra, pidió un forro transpirable para el brazalete y nos aconsejó entrar en el mercado con un precio bajo para ganar primero reputación."],["20 de octubre de 2026","Visita a MAGODER y JOIA","Divididos en dos grupos, visitamos dos fábricas de calzado en Felgueiras. Vimos cómo cortan y cosen la piel, comprobamos que los recortes son uno de sus mayores problemas y las dos se ofrecieron a cedernos los suyos para la FlexiBag."]],"fr":["Actualités","Voir sur Instagram",["26 novembre 2026","À la rencontre d’un futur utilisateur","Nous avons présenté le concept de la FlexiBag à un homme amputé d’un membre supérieur. Il nous a dit qu’elle l’aiderait pour ses courses, a demandé une doublure respirante pour le brassard et nous a conseillé de nous lancer à petit prix pour d’abord nous faire une réputation."],["20 octobre 2026","Visite chez MAGODER et JOIA","Répartis en deux groupes, nous avons visité deux usines de chaussures à Felgueiras. Nous avons vu comment elles coupent et cousent le cuir, appris que les chutes sont l’un de leurs plus gros problèmes, et toutes deux ont proposé de nous céder les leurs pour la FlexiBag."]],"it":["Aggiornamenti","Vedi su Instagram",["26 novembre 2026","A colloquio con un futuro utente","Abbiamo mostrato il concept della FlexiBag a un uomo con amputazione dell’arto superiore. Ci ha detto che lo aiuterebbe quando fa la spesa, ha chiesto una fodera traspirante per il bracciale e ci ha consigliato di entrare sul mercato con un prezzo basso, per farci prima una reputazione."],["20 ottobre 2026","Visita a MAGODER e JOIA","Divisi in due gruppi, abbiamo visitato due calzaturifici a Felgueiras. Abbiamo visto come tagliano e cuciono la pelle, scoperto che gli scarti sono uno dei loro problemi più grandi, ed entrambi si sono offerti di cederci i loro per la FlexiBag."]],"uk":["Новини","Дивитися в Instagram",["26 листопада 2026","Розмова з майбутнім користувачем","Ми показали концепт FlexiBag чоловікові з ампутацією верхньої кінцівки. Він сказав, що сумка допомогла б йому під час покупок, попросив дихаючу підкладку для манжети й порадив виходити на ринок із низькою ціною, щоб спершу здобути репутацію."],["20 жовтня 2026","Візит на MAGODER і JOIA","Розділившись на дві групи, ми відвідали дві взуттєві фабрики у Фелгейраші. Побачили, як там розкроюють і шиють шкіру, дізналися, що обрізки — одна з їхніх найбільших проблем, і обидві фабрики запропонували віддавати їх нам для FlexiBag."]],"ru":["Новости","Смотреть в Instagram",["26 ноября 2026","Разговор с будущим пользователем","Мы показали концепт FlexiBag мужчине с ампутацией верхней конечности. Он сказал, что сумка помогла бы ему при покупках, попросил дышащую подкладку для манжеты и посоветовал выходить на рынок с низкой ценой, чтобы сначала заработать репутацию."],["20 октября 2026","Визит на MAGODER и JOIA","Разделившись на две группы, мы посетили две обувные фабрики в Фелгейраше. Увидели, как там кроят и шьют кожу, узнали, что обрезки — одна из их самых больших проблем, и обе фабрики предложили отдавать их нам для FlexiBag."]],"pl":["Aktualności","Zobacz na Instagramie",["26 listopada 2026","Rozmowa z przyszłym użytkownikiem","Pokazaliśmy koncepcję FlexiBag mężczyźnie po amputacji kończyny górnej. Powiedział, że pomogłaby mu przy zakupach, poprosił o oddychającą podszewkę opaski i doradził, by wejść na rynek z niską ceną i najpierw zbudować renomę."],["20 października 2026","Wizyta w MAGODER i JOIA","Podzieleni na dwie grupy odwiedziliśmy dwie fabryki obuwia w Felgueiras. Zobaczyliśmy, jak kroją i szyją skórę, dowiedzieliśmy się, że ścinki są jednym z ich największych problemów, a obie zaproponowały, że przekażą nam swoje na FlexiBag."]]},"pairs":{"index":{"en":[["Our objectives include building and main",1,"In this phase we estimated the demand and costs of the FlexiBag, designed its production system and layout, and built the information system that supports them. Next comes the prototype, which we will test with future users."]],"pt":[["Os nossos objetivos incluem criar e mant",1,"Nesta fase estimámos a procura e os custos da FlexiBag, projetámos o sistema de produção e a sua implantação e desenvolvemos o sistema de informação que os apoia. Segue-se o protótipo, que vamos testar com futuros utilizadores."]],"de":[["Zu unseren Zielen gehören ein Blog, der ",1,"In dieser Phase haben wir die Nachfrage und die Kosten der FlexiBag geschätzt, ihr Produktionssystem und Layout geplant und das Informationssystem entwickelt, das beides unterstützt. Als Nächstes folgt der Prototyp, den wir mit künftigen Nutzern testen werden."]],"es":[["Entre nuestros objetivos están crear y m",1,"En esta fase hemos estimado la demanda y los costes de la FlexiBag, hemos diseñado su sistema de producción y su distribución en planta y hemos desarrollado el sistema de información que los apoya. Lo siguiente es el prototipo, que probaremos con futuros usuarios."]],"fr":[["Nos objectifs incluent la création et la",1,"Au cours de cette phase, nous avons estimé la demande et les coûts de la FlexiBag, conçu son système de production et son implantation, et développé le système d’information qui les accompagne. Vient ensuite le prototype, que nous testerons avec de futurs utilisateurs."]],"it":[["Tra i nostri obiettivi ci sono creare e ",1,"In questa fase abbiamo stimato la domanda e i costi della FlexiBag, progettato il suo sistema produttivo e il layout e sviluppato il sistema informativo che li supporta. Il prossimo passo è il prototipo, che testeremo con i futuri utenti."]],"uk":[["Серед наших цілей — створити й вести бло",1,"На цьому етапі ми оцінили попит і витрати на FlexiBag, спроєктували її виробничу систему та планування цеху й розробили інформаційну систему, яка їх підтримує. Далі — прототип, який ми випробуємо з майбутніми користувачами."]],"ru":[["Среди наших целей — создать и вести блог",1,"На этом этапе мы оценили спрос и затраты на FlexiBag, спроектировали её производственную систему и планировку цеха и разработали информационную систему, которая их поддерживает. Дальше — прототип, который мы испытаем с будущими пользователями."]],"pl":[["Nasze cele obejmują prowadzenie bloga do",1,"Na tym etapie oszacowaliśmy popyt i koszty FlexiBag, zaprojektowaliśmy jej system produkcyjny i układ hali oraz opracowaliśmy wspierający je system informacyjny. Następny krok to prototyp, który przetestujemy z przyszłymi użytkownikami."]]},"sustainability":{"en":[["We collect offcuts, end-of-roll material",1,"Every two weeks we collect leather offcuts from MAGODER and JOIA in Felgueiras, in a single trip to cut down on transport."],["Sort &amp; design",0,"Sort &amp; cut"],["Materials are sorted by type, size and c",1,"Offcuts are sorted by type, colour and size, then cut into pieces of about 8 cm with a clicking press and cutting dies."],["The FlexiBag is built from modular parts",1,"25 overlapping pieces are sewn together to form the body, which is assembled to order. Offcuts too small to cut are shredded and come back as the recycled-leather base."],["Maximise reused content",0,"Use every offcut"],["Target: at least 70% reused material in ",1,"Each bag reuses about 0.48 kg of offcuts, and the pieces too small to cut become its base, so what we collect stays out of landfill."],["We will publish our impact figures every",1,"We will track three indicators, the share of offcuts used, the kilos kept out of landfill each month and the energy used per bag, and publish them on this page."],["Packaging made from recycled or surplus ",1,"Packaging made from recycled cardboard, with no single-use plastic."]],"pt":[["Recolhemos retalhos, fins de rolo e comp",1,"De duas em duas semanas recolhemos aparas de pele na MAGODER e na JOIA, em Felgueiras, numa só viagem para reduzir o transporte."],["Triar e desenhar",0,"Triar e cortar"],["Os materiais são triados por tipo, taman",1,"As aparas são triadas por tipo, cor e tamanho e depois cortadas em peças de cerca de 8 cm com balancé e cortantes."],["A FlexiBag é feita de peças modulares, q",1,"25 peças sobrepostas e cosidas formam o corpo, que é montado por encomenda. As aparas demasiado pequenas para cortar são trituradas e voltam como base de pele reciclada."],["Maximizar o material reaproveitado",0,"Aproveitar cada apara"],["Meta: pelo menos 70% de material reaprov",1,"Cada bolsa reaproveita cerca de 0,48 kg de aparas, e as peças pequenas demais para cortar passam a ser a sua base, para que o que recolhemos não acabe em aterro."],["Publicaremos os nossos números de impact",1,"Vamos acompanhar três indicadores, a taxa de aproveitamento das aparas, os quilos desviados de aterro por mês e a energia gasta por bolsa, e publicá-los nesta página."],["Embalagem feita com material reciclado o",1,"Embalagem em cartão reciclado, sem plástico de uso único."]],"de":[["Wir sammeln Verschnitt, Restrollen und ü",1,"Alle zwei Wochen holen wir Lederreste bei MAGODER und JOIA in Felgueiras ab, in einer einzigen Fahrt, um Transportwege zu sparen."],["Sortieren &amp; entwerfen",0,"Sortieren &amp; zuschneiden"],["Die Materialien werden nach Art, Größe u",1,"Die Reste werden nach Art, Farbe und Größe sortiert und dann mit Stanzpresse und Stanzmessern in Stücke von etwa 8 cm geschnitten."],["Die FlexiBag besteht aus modularen Teile",1,"25 überlappende, vernähte Stücke bilden den Korpus, der auf Bestellung montiert wird. Zu kleine Reste werden zerkleinert und kommen als Boden aus recyceltem Leder zurück."],["Wiederverwendeten Anteil maximieren",0,"Jeden Rest nutzen"],["Ziel: mindestens 70 % wiederverwendetes ",1,"Jede Tasche verwertet etwa 0,48 kg Lederreste, und zu kleine Stücke werden zu ihrem Boden, damit nichts von dem Gesammelten auf der Deponie landet."],["Wir veröffentlichen unsere Wirkungszahle",1,"Wir verfolgen drei Kennzahlen, den Anteil verwerteter Reste, die monatlich vor der Deponie bewahrten Kilos und den Energieverbrauch pro Tasche, und veröffentlichen sie auf dieser Seite."],["Verpackung aus recyceltem oder überschüs",1,"Verpackung aus Recyclingkarton, ohne Einwegplastik."]],"es":[["Recogemos recortes, finales de rollo y c",1,"Cada dos semanas recogemos recortes de piel en MAGODER y JOIA, en Felgueiras, en un solo viaje para reducir el transporte."],["Clasificar y diseñar",0,"Clasificar y cortar"],["Los materiales se clasifican por tipo, t",1,"Los recortes se clasifican por tipo, color y tamaño y se cortan en piezas de unos 8 cm con balancín y troqueles."],["La FlexiBag está hecha de piezas modular",1,"25 piezas superpuestas y cosidas forman el cuerpo, que se monta bajo pedido. Los recortes demasiado pequeños para cortar se trituran y vuelven como base de piel reciclada."],["Maximizar el material reutilizado",0,"Aprovechar cada recorte"],["Objetivo: al menos un 70 % de material r",1,"Cada bolso reaprovecha unos 0,48 kg de recortes, y las piezas demasiado pequeñas para cortar pasan a ser su base, para que lo que recogemos no acabe en el vertedero."],["Publicaremos nuestras cifras de impacto ",1,"Seguiremos tres indicadores, la tasa de aprovechamiento de los recortes, los kilos que se evitan en el vertedero cada mes y la energía consumida por bolso, y los publicaremos en esta página."],["Embalaje hecho con material reciclado o ",1,"Embalaje de cartón reciclado, sin plástico de un solo uso."]],"fr":[["Nous collectons chutes, fins de rouleaux",1,"Toutes les deux semaines, nous collectons des chutes de cuir chez MAGODER et JOIA, à Felgueiras, en un seul trajet pour limiter le transport."],["Trier &amp; concevoir",0,"Trier &amp; découper"],["Les matériaux sont triés par type, taill",1,"Les chutes sont triées par type, couleur et taille, puis découpées en pièces d’environ 8 cm à la presse et à l’emporte-pièce."],["La FlexiBag est faite de pièces modulair",1,"25 pièces superposées et cousues forment le corps, assemblé à la commande. Les chutes trop petites pour être découpées sont broyées et reviennent sous forme de fond en cuir recyclé."],["Maximiser la part réutilisée",0,"Valoriser chaque chute"],["Objectif : au moins 70 % de matériaux ré",1,"Chaque sac réutilise environ 0,48 kg de chutes, et les morceaux trop petits pour être découpés deviennent son fond : ce que nous collectons ne finit pas en décharge."],["Nous publierons nos chiffres d’impact ch",1,"Nous suivrons trois indicateurs, le taux de valorisation des chutes, les kilos évités en décharge chaque mois et l’énergie consommée par sac, et les publierons sur cette page."],["Emballage en matériaux recyclés ou excéd",1,"Emballage en carton recyclé, sans plastique à usage unique."]],"it":[["Raccogliamo ritagli, fine rotolo e compo",1,"Ogni due settimane raccogliamo gli scarti di pelle da MAGODER e JOIA, a Felgueiras, in un unico viaggio per ridurre i trasporti."],["Selezionare &amp; progettare",0,"Selezionare &amp; tagliare"],["I materiali vengono selezionati per tipo",1,"Gli scarti vengono selezionati per tipo, colore e dimensione e poi tagliati in pezzi di circa 8 cm con trancia e fustelle."],["La FlexiBag è composta da parti modulari",1,"25 pezzi sovrapposti e cuciti formano il corpo, assemblato su ordinazione. Gli scarti troppo piccoli per essere tagliati vengono triturati e tornano come base in pelle riciclata."],["Massimizzare il materiale riutilizzato",0,"Usare ogni scarto"],["Obiettivo: almeno il 70% di materiale ri",1,"Ogni borsa riutilizza circa 0,48 kg di scarti, e i pezzi troppo piccoli da tagliare diventano la sua base, così ciò che raccogliamo non finisce in discarica."],["Pubblicheremo i dati di impatto ogni sem",1,"Seguiremo tre indicatori, la quota di scarti utilizzati, i chili sottratti alla discarica ogni mese e l’energia consumata per borsa, e li pubblicheremo su questa pagina."],["Imballaggio in materiale riciclato o di ",1,"Imballaggio in cartone riciclato, senza plastica monouso."]],"uk":[["Ми збираємо обрізки, залишки рулонів і н",1,"Раз на два тижні ми забираємо обрізки шкіри з фабрик MAGODER і JOIA у Фелгейраші — однією поїздкою, щоб скоротити перевезення."],["Сортуємо та проєктуємо",0,"Сортуємо та розкроюємо"],["Матеріали сортуються за типом, розміром ",1,"Обрізки сортуємо за типом, кольором і розміром, а потім вирубуємо пресом і різаками на шматки близько 8 см."],["FlexiBag складається з модульних частин,",1,"25 зшитих внахлест шматків утворюють корпус, який збираємо під замовлення. Надто дрібні обрізки подрібнюють, і вони повертаються як дно з переробленої шкіри."],["Максимум повторно використаних матеріалів",0,"Використати кожен обрізок"],["Ціль: щонайменше 70 % повторно використа",1,"Кожна сумка використовує близько 0,48 кг обрізків, а надто дрібні шматки стають її дном, тож зібране не потрапляє на звалище."],["Ми публікуватимемо показники впливу щосе",1,"Ми відстежуватимемо три показники — частку використаних обрізків, кілограми, щомісяця вбережені від звалища, та енергію на одну сумку — і публікуватимемо їх на цій сторінці."],["Упаковка з перероблених або надлишкових ",1,"Пакування з переробленого картону, без одноразового пластику."]],"ru":[["Мы собираем обрезки, остатки рулонов и и",1,"Раз в две недели мы забираем обрезки кожи с фабрик MAGODER и JOIA в Фелгейраше — одной поездкой, чтобы сократить перевозки."],["Сортируем и проектируем",0,"Сортируем и раскраиваем"],["Материалы сортируются по типу, размеру и",1,"Обрезки сортируем по типу, цвету и размеру, а затем вырубаем прессом и резаками на куски около 8 см."],["FlexiBag состоит из модульных частей, ко",1,"25 сшитых внахлёст кусков образуют корпус, который собираем под заказ. Слишком мелкие обрезки измельчают, и они возвращаются как дно из переработанной кожи."],["Максимум повторно использованных материалов",0,"Использовать каждый обрезок"],["Цель: не менее 70 % повторно использован",1,"Каждая сумка использует около 0,48 кг обрезков, а слишком мелкие куски становятся её дном, поэтому собранное не попадает на свалку."],["Мы будем публиковать показатели влияния ",1,"Мы будем отслеживать три показателя — долю использованных обрезков, килограммы, ежемесячно сбережённые от свалки, и энергию на одну сумку — и публиковать их на этой странице."],["Упаковка из переработанных или излишков ",1,"Упаковка из переработанного картона, без одноразового пластика."]],"pl":[["Zbieramy ścinki, końcówki rolek i nadwyż",1,"Co dwa tygodnie odbieramy ścinki skóry z fabryk MAGODER i JOIA w Felgueiras, jednym kursem, aby ograniczyć transport."],["Sortujemy i projektujemy",0,"Sortujemy i wykrawamy"],["Materiały sortujemy według rodzaju, rozm",1,"Ścinki sortujemy według rodzaju, koloru i wielkości, a następnie wykrawamy prasą i wykrojnikami na kawałki o boku około 8 cm."],["FlexiBag składa się z modułowych części,",1,"25 zachodzących na siebie, zszytych kawałków tworzy korpus, montowany na zamówienie. Zbyt małe ścinki są rozdrabniane i wracają jako spód ze skóry z recyklingu."],["Maksymalnie dużo materiałów z odzysku",0,"Wykorzystać każdy ścinek"],["Cel: co najmniej 70% materiałów z odzysk",1,"Każda torba wykorzystuje około 0,48 kg ścinków, a kawałki zbyt małe do wykrojenia stają się jej spodem, dzięki czemu to, co zbieramy, nie trafia na wysypisko."],["Co semestr będziemy publikować wskaźniki",1,"Będziemy śledzić trzy wskaźniki: udział wykorzystanych ścinków, kilogramy co miesiąc zatrzymane przed wysypiskiem i energię zużytą na torbę, i publikować je na tej stronie."],["Opakowanie z materiałów z recyklingu lub",1,"Opakowanie z kartonu z recyklingu, bez plastiku jednorazowego użytku."]]},"ethics":{"en":[["We have prepared questionnaires for peop",1,"We interviewed a person with an upper-limb amputation, who asked for a breathable lining on the armband, now a product requirement. We have also prepared questionnaires for people with upper-limb amputation and wheelchair users, and the bag will be tested with them before it is finished. We use respectful, person-first language and value lived experience."]],"pt":[["Preparámos questionários para pessoas co",1,"Entrevistámos uma pessoa com amputação do membro superior, que pediu um forro respirável para a braçadeira, agora um requisito do produto. Preparámos também questionários para pessoas com amputação do membro superior e utilizadores de cadeira de rodas, e a bolsa será testada com eles antes de estar concluída. Usamos linguagem respeitosa, centrada na pessoa, e valorizamos a experiência vivida."]],"de":[["Wir haben Fragebögen für Menschen mit Am",1,"Wir haben eine Person mit einer Amputation der oberen Gliedmaßen interviewt, die sich ein atmungsaktives Futter für die Armmanschette gewünscht hat; das ist jetzt eine Produktanforderung. Außerdem haben wir Fragebögen für Menschen mit Amputation der oberen Gliedmaßen und für Rollstuhlnutzer vorbereitet, und die Tasche wird vor ihrer Fertigstellung mit ihnen getestet. Wir verwenden eine respektvolle, personenzentrierte Sprache und schätzen gelebte Erfahrung."]],"es":[["Hemos preparado cuestionarios para perso",1,"Entrevistamos a una persona con amputación del miembro superior, que pidió un forro transpirable para el brazalete, ahora un requisito del producto. También hemos preparado cuestionarios para personas con amputación del miembro superior y usuarios de silla de ruedas, y el bolso se probará con ellos antes de estar terminado. Usamos un lenguaje respetuoso, centrado en la persona, y valoramos la experiencia vivida."]],"fr":[["Nous avons préparé des questionnaires po",1,"Nous avons interrogé une personne amputée d’un membre supérieur, qui a demandé une doublure respirante pour le brassard, désormais une exigence du produit. Nous avons aussi préparé des questionnaires pour les personnes amputées d’un membre supérieur et les utilisateurs de fauteuil roulant, et le sac sera testé avec eux avant d’être finalisé. Nous utilisons un langage respectueux, centré sur la personne, et valorisons l’expérience vécue."]],"it":[["Abbiamo preparato questionari per person",1,"Abbiamo intervistato una persona con amputazione dell’arto superiore, che ha chiesto una fodera traspirante per il bracciale, ora un requisito del prodotto. Abbiamo anche preparato questionari per persone con amputazione dell’arto superiore e utenti in sedia a rotelle, e la borsa sarà testata con loro prima di essere completata. Usiamo un linguaggio rispettoso, incentrato sulla persona, e valorizziamo l’esperienza vissuta."]],"uk":[["Ми підготували анкети для людей з ампута",1,"Ми поспілкувалися з людиною з ампутацією верхньої кінцівки, яка попросила дихаючу підкладку для манжети — тепер це вимога до продукту. Ми також підготували анкети для людей з ампутацією верхньої кінцівки та користувачів крісел колісних, і сумку буде випробувано з ними до завершення. Ми використовуємо шанобливу, людиноцентровану мову й цінуємо життєвий досвід."]],"ru":[["Мы подготовили анкеты для людей с ампута",1,"Мы поговорили с человеком с ампутацией верхней конечности, который попросил дышащую подкладку для манжеты — теперь это требование к продукту. Мы также подготовили анкеты для людей с ампутацией верхней конечности и пользователей инвалидных колясок, и сумку испытают с ними до завершения. Мы используем уважительный, ориентированный на человека язык и ценим жизненный опыт."]],"pl":[["Przygotowaliśmy ankiety dla osób po ampu",1,"Przeprowadziliśmy wywiad z osobą po amputacji kończyny górnej, która poprosiła o oddychającą podszewkę opaski — to teraz wymóg produktu. Przygotowaliśmy też ankiety dla osób po amputacji kończyny górnej i użytkowników wózków inwalidzkich, a torba zostanie z nimi przetestowana przed ukończeniem. Używamy pełnego szacunku języka, stawiającego osobę na pierwszym miejscu, i cenimy doświadczenie życiowe."]]}}}""")
L9 = ["en", "pt", "de", "es", "fr", "it", "uk", "ru", "pl"]
IG = "https://www.instagram.com/newvision.um/"
for f in glob.glob("_site/**/*.html", recursive=True):
    parts = f[6:].split("/")
    lang = parts[0] if len(parts) > 1 and parts[0] in L9 else "en"
    page = parts[-1][:-5]
    h = open(f, encoding="utf-8").read()
    if page == "partners":
        h = h.replace('"Magoder"', '"MAGODER"').replace(">Magoder<", ">MAGODER<")
    for pre, isp, new in D["pairs"].get(page, {}).get(lang, []):
        h = re.sub(re.escape(pre) + ("[^<]*" if isp else ""), lambda m: new, h, count=1)
    if page == "index" and "data-v35" not in h:
        arts = re.findall(r'<article class="post">.*?</article>', h, flags=re.S)
        if len(arts) >= 3:
            cat, lab, a1, a2 = D["posts"][lang]
            img = re.search(r'<div class="img">.*?</div></div>', arts[0], flags=re.S).group(0)
            def mk(x):
                return (f'<article class="post" data-v35>\n      {img}\n      <div class="body"><span class="cat">{cat}</span><span class="date">{x[0]}</span>\n'
                        f'        <h3>{x[1]}</h3><p>{x[2]}</p>\n        <a class="link-arrow" href="{IG}" target="_blank" rel="noopener">{lab} →</a></div>\n    </article>')
            s0 = h.find(arts[0]); e = h.find(arts[2]) + len(arts[2])
            h = h[:s0] + mk(a1) + mk(a2) + arts[0] + h[e:]
    open(f, "w", encoding="utf-8").write(h)
print("report v35 content applied")

# --- 2026-12-02: full card borders + floating newsletter reminder ---
NL_CSS = "/* ---------- Floating newsletter reminder ---------- */\n#newsletter{position:fixed;right:20px;bottom:20px;z-index:85;font-family:var(--sans)}\n#newsletter .nl-card{width:320px;max-width:calc(100vw - 32px);background:var(--green);border:1px solid rgba(234,240,213,.3);color:var(--cream);border-radius:20px;padding:20px 20px 18px;box-shadow:0 16px 44px rgba(0,0,0,.28);position:relative;animation:nlIn .35s ease}\n#newsletter .nl-card h3{font-family:var(--serif);font-size:20px;margin:0 30px 6px 0;color:var(--cream);display:flex;align-items:center;gap:8px}\n#newsletter .nl-card h3 svg{width:22px;height:22px;flex:none}\n#newsletter .nl-card p{font-size:14px;line-height:1.5;margin:0 0 14px;opacity:.92}\n#newsletter .nl-card p a{color:var(--cream)}\n#newsletter .nl-card .btn{background:var(--cream);color:var(--green);width:100%;justify-content:center;text-align:center}\n#newsletter .nl-x{position:absolute;top:12px;right:12px;width:30px;height:30px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:var(--cream);font-size:18px;line-height:1;cursor:pointer}\n#newsletter .nl-x:hover{background:rgba(255,255,255,.26)}\n#newsletter .nl-pill{display:none;align-items:center;gap:8px;border:1px solid rgba(234,240,213,.3);border-radius:999px;background:var(--green);color:var(--cream);padding:12px 18px 12px 14px;font:600 15px var(--sans);box-shadow:0 10px 30px rgba(0,0,0,.25);cursor:pointer;animation:nlIn .3s ease}\n#newsletter .nl-pill svg{width:22px;height:22px}\n#newsletter .nl-pill .dot{width:8px;height:8px;border-radius:50%;background:#E59A5B;animation:nlPulse 2s infinite}\n#newsletter.min .nl-card{display:none}\n#newsletter.min .nl-pill{display:inline-flex}\n@keyframes nlIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}\n@keyframes nlPulse{0%,100%{opacity:1}50%{opacity:.35}}\nbody:has(#reader.open) #newsletter{bottom:84px}\nbody:has(.pdp:not([hidden])) #newsletter{display:none}\n@media (max-width:600px){#newsletter{right:12px;bottom:12px}#newsletter .nl-pill{padding:11px 14px}#newsletter .nl-pill .lbl{display:none}body:has(#reader.open) #newsletter{bottom:76px}}\n@media (prefers-reduced-motion:reduce){#newsletter .nl-card,#newsletter .nl-pill,#newsletter .nl-pill .dot{animation:none}}\n"
NL_JS = "<script>/* newsletter reminder: opens on first visit, then stays as a small button */\n(function(){\n  var n=document.getElementById('newsletter'); if(!n) return;\n  var K='nv-nl-min', min=false; try{min=localStorage.getItem(K)==='1';}catch(e){}\n  function set(m){ n.classList.toggle('min',m); try{localStorage.setItem(K,m?'1':'0');}catch(e){} }\n  if(!min) setTimeout(function(){ n.classList.remove('min'); },1200);\n  n.querySelector('.nl-x').addEventListener('click',function(){ set(true); n.querySelector('.nl-pill').focus(); });\n  n.querySelector('.nl-pill').addEventListener('click',function(){ set(false); n.querySelector('.nl-card .btn').focus(); });\n  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!n.classList.contains('min')&&n.contains(document.activeElement)) set(true); });\n  document.addEventListener('click',function(e){ var a=e.target.closest('a[href=\"#newsletter\"]'); if(!a) return; e.preventDefault(); set(false); });\n})();\n</script>"
NL_MAIL = "<svg viewBox=\"0 0 48 48\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"3\" aria-hidden=\"true\"><rect x=\"4\" y=\"10\" width=\"40\" height=\"28\" rx=\"2\"/><path d=\"M4 12l20 15 20-15M4 37l15-13M44 37L29 24\"/></svg>"
NL_LAB = {"en": ["Subscribe", "Hide the newsletter", "Open the newsletter"], "pt": ["Subscrever", "Esconder a newsletter", "Abrir a newsletter"], "de": ["Abonnieren", "Newsletter ausblenden", "Newsletter öffnen"], "es": ["Suscribirme", "Ocultar el boletín", "Abrir el boletín"], "fr": ["S’abonner", "Masquer la newsletter", "Ouvrir la newsletter"], "it": ["Iscriviti", "Nascondi la newsletter", "Apri la newsletter"], "uk": ["Підписатися", "Сховати розсилку", "Відкрити розсилку"], "ru": ["Подписаться", "Скрыть рассылку", "Открыть рассылку"], "pl": ["Subskrybuj", "Ukryj newsletter", "Otwórz newsletter"]}
NL_URL = "https://forms.office.com/Pages/ResponsePage.aspx?id=gExd0B7a10yDpg0glLIEGFcNu_bsTE9MqegLTbvd94FUMldPUzdMVkRXMFAyNlozWURZVTM5TTE5WS4u"
for f in glob.glob("_site/**/*.html", recursive=True):
    parts = f[6:].split("/")
    lang = parts[0] if len(parts) > 1 and parts[0] in NL_LAB else "en"
    h = open(f, encoding="utf-8").read()
    if "Floating newsletter reminder" in h:
        continue
    h = h.replace(".cap{border:2px solid var(--rust);border-bottom:0;border-radius:20px 20px 0 0;padding:28px 28px 8px}",
                  ".cap{border:2px solid var(--rust);border-radius:20px;padding:28px 28px 24px;height:100%}")
    h = h.replace("</style>", NL_CSS + "</style>", 1)
    m = re.search(r'\n?\s*<div class="newsletter" id="newsletter">(.*?)</div>(\s*</div></section>)', h, flags=re.S)
    if m:
        title = re.search(r"<h3>(.*?)</h3>", m.group(1), flags=re.S).group(1)
        desc = re.search(r"<p[^>]*>(.*?)</p>", m.group(1), flags=re.S).group(1)
        h = h[:m.start()] + m.group(2) + h[m.end():]
        sub, hide, opn = NL_LAB[lang]
        aside = (f'<aside id="newsletter" class="min" aria-label="{title}">\n  <div class="nl-card" role="dialog" aria-labelledby="nl-h">\n'
                 f'    <button type="button" class="nl-x" aria-label="{hide}">×</button>\n    <h3 id="nl-h">{NL_MAIL}{title}</h3>\n'
                 f'    <p>{desc}</p>\n    <a class="btn btn-green" href="{NL_URL}" target="_blank" rel="noopener">{sub} ↗</a>\n  </div>\n'
                 f'  <button type="button" class="nl-pill" aria-label="{opn}">{NL_MAIL}<span class="lbl">{title}</span><span class="dot" aria-hidden="true"></span></button>\n</aside>\n')
        i = h.find('<footer')
        h = h[:i] + aside + h[i:]
        h = h.replace("</body>", NL_JS + "\n</body>", 1)
    open(f, "w", encoding="utf-8").write(h)
print("newsletter reminder applied")


# --- 2026-12-02: photos in the three update posts ---
import os, shutil
POST_IMGS = {"en": [["inuse-forearm.jpg", "The FlexiBag worn on the forearm, held by the armband"], ["post-visita-joia.jpg", "Five team members in front of the JOIA footwear factory in Felgueiras"], ["post-reuniao.jpg", "The New Vision team working on laptops around a table during a meeting"]], "pt": [["inuse-forearm.jpg", "A FlexiBag usada no antebraço, presa pela braçadeira"], ["post-visita-joia.jpg", "Cinco elementos da equipa à frente da fábrica de calçado JOIA, em Felgueiras"], ["post-reuniao.jpg", "A equipa New Vision a trabalhar nos portáteis à volta de uma mesa, durante uma reunião"]], "de": [["inuse-forearm.jpg", "Die FlexiBag am Unterarm getragen, gehalten von der Armmanschette"], ["post-visita-joia.jpg", "Fünf Teammitglieder vor der Schuhfabrik JOIA in Felgueiras"], ["post-reuniao.jpg", "Das New-Vision-Team arbeitet während eines Treffens an Laptops um einen Tisch"]], "es": [["inuse-forearm.jpg", "La FlexiBag llevada en el antebrazo, sujeta con el brazalete"], ["post-visita-joia.jpg", "Cinco miembros del equipo frente a la fábrica de calzado JOIA, en Felgueiras"], ["post-reuniao.jpg", "El equipo New Vision trabajando con portátiles alrededor de una mesa durante una reunión"]], "fr": [["inuse-forearm.jpg", "La FlexiBag portée sur l’avant-bras, tenue par le brassard"], ["post-visita-joia.jpg", "Cinq membres de l’équipe devant l’usine de chaussures JOIA, à Felgueiras"], ["post-reuniao.jpg", "L’équipe New Vision travaillant sur des ordinateurs portables autour d’une table pendant une réunion"]], "it": [["inuse-forearm.jpg", "La FlexiBag indossata sull’avambraccio, fissata con il bracciale"], ["post-visita-joia.jpg", "Cinque membri del team davanti al calzaturificio JOIA, a Felgueiras"], ["post-reuniao.jpg", "Il team New Vision al lavoro sui portatili attorno a un tavolo durante una riunione"]], "uk": [["inuse-forearm.jpg", "FlexiBag на передпліччі, закріплена манжетою"], ["post-visita-joia.jpg", "П’ятеро учасників команди перед взуттєвою фабрикою JOIA у Фелгейраші"], ["post-reuniao.jpg", "Команда New Vision працює за ноутбуками навколо столу під час зустрічі"]], "ru": [["inuse-forearm.jpg", "FlexiBag на предплечье, закреплённая манжетой"], ["post-visita-joia.jpg", "Пятеро участников команды перед обувной фабрикой JOIA в Фелгейраше"], ["post-reuniao.jpg", "Команда New Vision работает за ноутбуками вокруг стола во время встречи"]], "pl": [["inuse-forearm.jpg", "FlexiBag noszona na przedramieniu, przytrzymywana opaską"], ["post-visita-joia.jpg", "Pięcioro członków zespołu przed fabryką obuwia JOIA w Felgueiras"], ["post-reuniao.jpg", "Zespół New Vision pracuje na laptopach przy stole podczas spotkania"]]}
POST_CSS = ".post .img img{width:100%;height:100%;object-fit:cover;display:block}\n.post .img img[src*=\"inuse-\"]{object-fit:contain;background:#F1EEE7}\n"
if os.path.exists("post-assets/post-visita-joia.jpg") and os.path.exists("post-assets/post-reuniao.jpg"):
    os.makedirs("_site/assets", exist_ok=True)
    for n in ("post-visita-joia.jpg", "post-reuniao.jpg"):
        shutil.copy("post-assets/" + n, "_site/assets/" + n)
    for f in glob.glob("_site/**/index.html", recursive=True):
        parts = f[6:].split("/")
        lang = parts[0] if len(parts) > 1 and parts[0] in POST_IMGS else "en"
        pre = "" if lang == "en" else "../"
        h = open(f, encoding="utf-8").read()
        if "post-reuniao.jpg" in h:
            continue
        arts = re.findall(r'<article class="post"[^>]*>.*?</article>', h, flags=re.S)
        for art, (img, alt) in zip(arts[:3], POST_IMGS[lang]):
            new = re.sub(r'<div class="img">.*?</div></div>', f'<div class="img"><img src="{pre}assets/{img}" alt="{alt}" loading="lazy"></div>', art, count=1, flags=re.S)
            h = h.replace(art, new, 1)
        h = h.replace("</style>", POST_CSS + "</style>", 1)
        open(f, "w", encoding="utf-8").write(h)
    print("post photos applied")
