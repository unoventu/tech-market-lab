# -*- coding: utf-8 -*-
"""Карточка каталога tech-market — тёмная тема + Apple liquid glass.
Фишка — пастельный градиент; плашки Хит/Новинка/Premium — градиент логотипа (другие цвета).
Мобайл: сверху бейдж+название во всю ширину, ниже фото слева + инфо справа.
Реальные товары /tmp/cards.json."""
import json, html

import os
_here = os.path.dirname(os.path.abspath(__file__))
_data = os.path.join(_here, 'cards.json')
src = json.load(open(_data if os.path.exists(_data) else '/tmp/cards.json', encoding='utf-8'))
# Поля: (индекс в cards.json, бейдж, чипы, фишка, ТИП, БРЕНД, МОДЕЛЬ).
# Тип и бренд приглушаются, МОДЕЛЬ выделяется ярче всех — главное цепляется на лету.
# Память/цвет — в чипах, из названия убраны (не дублируем). В проде тип/бренд/модель
# парсятся из названия товара. Фишки нарочно разной длины — проверяем адаптивную высоту.
DEF = [
 (0,'hit',['256 ГБ','Titanium','eSIM'],'Титановый корпус и камера-перископ: снимает даже луну со стократным зумом, а заряда хватает на двое суток активного дня.','Смартфон','Samsung','Galaxy S25 Ultra'),
 (3,'hit',['256 ГБ','Black','2 SIM'],'ИИ обрабатывает каждый кадр прямо на лету.','Смартфон','Samsung','Galaxy S26 Ultra'),
 (11,'premium',['1 ТБ','Black','eSIM'],'Планшет, который складывается и убирается в карман.','Смартфон','Samsung','Galaxy Z Fold7'),
 (10,'new',['256 ГБ','Coral','eSIM'],'Раскладушка в ладонь.','Смартфон','Samsung','Galaxy Z Flip7'),
 (8,'',['256 ГБ','Violet','2 SIM'],'Батарея уверенно держит двое суток без подзарядки, даже в играх и съёмке видео.','Смартфон','Samsung','Galaxy S26'),
 (5,'premium',['512 ГБ','Titanium','eSIM'],'Терабайт памяти под съёмку в 8K и тысячи фотографий.','Смартфон','Samsung','Galaxy S26 Ultra'),
 (1,'',['256 ГБ','Icyblue','2 SIM'],'Чистый Android и честная цена.','Смартфон','Samsung','Galaxy S25+'),
 (2,'new',['256 ГБ','Silver','eSIM'],'Серебро и топовая начинка флагмана.','Смартфон','Samsung','Galaxy S25+'),
]
BADGE={'hit':'Хит','new':'Новинка','premium':'Premium'}
def fmt(n): return f'{n:,}'.replace(',', '.')   # разделитель тысяч — точка: 84.990

items=[]
for i,b,sp,p,kind,brand,model in DEF:
    s=src[i]
    items.append(dict(kind=kind,brand=brand,model=model,name=f'{kind} {brand} {model}',img=s['img'],hover=s['hover'] or s['img'],
        price=s['price'],badge=b,specs=sp,pitch=p))

PLUS='<svg class="i-add" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>'

def chips(sp): return ''.join(f'<span class="c-chip">{html.escape(t)}</span>' for t in sp)
def badge(b): return f'<span class="c-badge c-badge--{b}">{BADGE[b]}</span>' if b else ''

CARDS=''.join(f'''
   <article class="c-card">
     <div class="c-top">
       <button class="c-media" type="button" data-quick aria-label="Фото и быстрый просмотр: {html.escape(it["name"])}">
         <img class="c-img c-img--main" src="{it["img"]}" alt="{html.escape(it["name"])}" loading="lazy" decoding="async">
         <img class="c-img c-img--hover" src="{it["hover"]}" alt="" aria-hidden="true" loading="lazy" decoding="async">
       </button>
       <div class="c-info">
         <div class="c-meta">{badge(it["badge"])}</div>
         <h3 class="c-name"><a href="#"><span class="c-prefix">{html.escape(it["kind"])} {html.escape(it["brand"])}</span><span class="c-model">{html.escape(it["model"])}</span></a></h3>
         <div class="c-specs">{chips(it["specs"])}</div>
       </div>
     </div>
     <p class="c-pitch"><span class="c-pitch__txt">{html.escape(it["pitch"])}</span></p>
     <div class="c-foot">
       <div class="c-buyinfo">
         <span class="c-price">{fmt(it["price"])}₽<span class="c-cash">наличными</span></span>
         <span class="c-stock"><span class="c-dot"></span>сегодня</span>
       </div>
       <button class="c-buy" type="button" aria-label="Беру">{PLUS}<span class="c-buy__label">Беру</span><span class="i-check" aria-hidden="true"></span></button>
     </div>
   </article>''' for it in items)

HTML=f'''<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>tech-market · карточка (dark glass)</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{
  --bg:#16171d; --ink:#eef0f5; --ink-2:#c2c7d4; --muted:#8e94a4; --muted-2:#6b7180;
  --pastel:linear-gradient(100deg,#6db8f0 0%,#a89bf0 50%,#f6b88a 100%);   /* фишка */
  --rainbow:linear-gradient(100deg,#ff8a5c 0%,#ffc24d 20%,#5fe39a 42%,#5fd9f0 60%,#8aa8ff 78%,#db8bff 100%); /* бейдж: радуга, осветлена для контраста на тёмном */
  --ok:#8fe38a;
  --glass:rgba(255,255,255,.055); --hair:rgba(255,255,255,.1);
  --mono:'JetBrains Mono',ui-monospace,Menlo,monospace;
  --sans:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif;
  --e:cubic-bezier(.22,.61,.36,1);
}}
*{{box-sizing:border-box}} html,body{{margin:0}} body{{overflow-x:hidden}}
body{{font-family:var(--sans); color:var(--ink); -webkit-font-smoothing:antialiased; min-height:100dvh;
  background:
    radial-gradient(50% 38% at 88% 0%, rgba(249,158,60,.10), transparent 60%),
    radial-gradient(52% 42% at 8% 4%, rgba(79,159,239,.12), transparent 60%),
    radial-gradient(60% 50% at 60% 100%, rgba(70,196,192,.07), transparent 60%),
    linear-gradient(180deg,#16171d,#101116);
  background-attachment:fixed}}

.wrap{{max-width:1240px; margin:0 auto; padding:30px 22px 90px}}
.greet{{margin:0 0 22px; font:700 22px/1.25 var(--sans); letter-spacing:-.01em;
  background:var(--pastel); -webkit-background-clip:text; background-clip:text; color:transparent; width:max-content; max-width:100%}}
.lede{{margin:0 0 4px; font:500 11px var(--mono); color:var(--muted)}}
/* горизонтальные карточки: 3 колонки на широком десктопе → 2 → 1 */
.grid{{display:grid; grid-template-columns:repeat(3,1fr); gap:16px}}
@media(max-width:1200px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media(max-width:820px){{.grid{{grid-template-columns:1fr; gap:12px}}}}

/* ── карточка: фото слева (float), текст обтекает; БЕЗ контура в покое, стекло на hover ── */
.c-card{{position:relative; min-width:0; display:flex; flex-direction:column; gap:10px; padding:12px 14px; border-radius:18px;
  background:transparent; border:1px solid transparent;
  transition:border-color .3s var(--e), background .3s var(--e), box-shadow .35s var(--e), backdrop-filter .3s var(--e)}}
.c-top{{display:grid; grid-template-columns:120px 1fr; gap:14px; align-items:center}}   /* фото | инфо, по центру вертикали */
.c-info{{min-width:0}}
@media(hover:hover){{ .c-card:hover{{background:var(--glass); -webkit-backdrop-filter:blur(22px) saturate(1.3); backdrop-filter:blur(22px) saturate(1.3);
  border-color:var(--hair); box-shadow:inset 0 1px 0 rgba(255,255,255,.14), 0 14px 40px rgba(0,0,0,.45)}} }}
.c-card:focus-within, .c-card:active{{background:var(--glass); -webkit-backdrop-filter:blur(22px) saturate(1.3); backdrop-filter:blur(22px) saturate(1.3);
  border-color:var(--hair); box-shadow:inset 0 1px 0 rgba(255,255,255,.14), 0 10px 30px rgba(0,0,0,.4)}}

.c-media{{position:relative; width:120px; height:120px; display:grid; place-items:center;
  border:0; padding:0; background:#fff; border-radius:14px; cursor:pointer; -webkit-appearance:none; overflow:hidden;
  -webkit-touch-callout:none; touch-action:pan-y}}
.c-img{{position:absolute; inset:0; width:100%; height:100%; object-fit:contain; padding:9%;
  transition:opacity .5s var(--e)}}
.c-img--hover{{opacity:0}}
@media(hover:hover){{.c-card:hover .c-img--main{{opacity:0}} .c-card:hover .c-img--hover{{opacity:1}}}}

/* мета-строка: бейдж (надпись) + наличие «самовывоз сегодня» в одну линию */
.c-meta{{display:flex; align-items:center; flex-wrap:wrap; gap:10px}}
.c-meta:empty{{display:none}}                          /* нет бейджа → строки нет */
/* бейдж — НАДПИСЬ (без плашки), яркий радужный градиент */
.c-badge{{display:inline-block; font:700 11px var(--mono); letter-spacing:.04em;
  background:var(--rainbow); -webkit-background-clip:text; background-clip:text; color:transparent}}
.c-name{{margin:4px 0 0}}
.c-name a{{display:block; color:var(--ink); text-decoration:none}}
.c-name a:hover .c-model{{opacity:.82}}
.c-prefix{{display:block; font:400 11px var(--mono); color:var(--muted); letter-spacing:.02em; margin-bottom:2px}}  /* тип+бренд — мелкий приглушённый префикс */
.c-model{{display:block; font:700 16px/1.25 var(--sans); color:var(--ink); letter-spacing:-.01em}}                /* модель — крупная, считывается первой */
.c-specs{{display:flex; flex-wrap:wrap; gap:5px; margin-top:8px}}
.c-chip{{font:500 11px var(--mono); color:var(--ink-2); background:rgba(255,255,255,.1); padding:5px 9px; border-radius:7px; white-space:nowrap}}
.c-chip:first-child{{color:var(--ink); background:rgba(255,255,255,.15)}}   /* память — ключевой параметр, акцент */
/* фишка — одна строка; если не влезает, превращается в прокручиваемую «бегущую строку»
   (drag мышью/пальцем/трекпадом + колесо), с fade-затемнением по краям, где текст уходит */
.c-pitch{{margin:0; min-width:0; opacity:.8; overflow-x:auto; overflow-y:hidden; white-space:nowrap;
  scrollbar-width:none; -ms-overflow-style:none; touch-action:pan-x; overscroll-behavior-x:contain;
  -webkit-mask-image:linear-gradient(90deg, transparent 0, #000 var(--fl,0px), #000 calc(100% - var(--fr,0px)), transparent 100%);
          mask-image:linear-gradient(90deg, transparent 0, #000 var(--fl,0px), #000 calc(100% - var(--fr,0px)), transparent 100%)}}
.c-pitch::-webkit-scrollbar{{display:none}}
.c-pitch.is-scrollable{{cursor:grab}}
.c-pitch.is-grabbing{{cursor:grabbing}}
.c-pitch__txt{{display:inline-block; white-space:nowrap; font:500 12px/1.45 var(--sans);
  background:var(--pastel); -webkit-background-clip:text; background-clip:text; color:transparent;
  -webkit-user-select:none; user-select:none}}
.c-stock{{display:inline-flex; align-items:center; gap:6px; font:500 11px var(--mono); color:var(--ok)}}
.c-dot{{width:7px; height:7px; border-radius:50%; background:var(--ok); box-shadow:0 0 8px rgba(143,227,138,.6)}}

.c-foot{{margin-top:auto; display:flex; align-items:center; justify-content:space-between; gap:10px}}   /* прижат к низу — цены в ряду на одной линии */
.c-buyinfo{{display:flex; align-items:baseline; flex-wrap:wrap; column-gap:10px; row-gap:2px; min-width:0}}  /* цена + наличие в одну строку */
.c-price{{display:inline-flex; align-items:baseline; gap:6px; font:700 18px var(--mono); color:var(--ink); font-variant-numeric:tabular-nums; white-space:nowrap}}
.c-cash{{font:500 10px var(--mono); color:var(--muted)}}

/* кнопка «Беру» — тихая текстовая (не плашка): не перетягивает внимание с инфо.
   Действие считывается, но в фокусе — модель/цена/параметры. hover в @media(hover:hover)
   против залипания на тач. Хит-зона ≥44px добирается псевдоэлементом. */
.c-buy{{position:relative; flex:none; box-sizing:border-box; height:32px; display:inline-flex; align-items:center; justify-content:center; gap:6px; cursor:pointer;
  background:rgba(255,255,255,.03); border:1px solid rgba(255,255,255,.14); border-radius:999px; padding:0 15px;
  color:var(--ink-2); font:600 13px var(--mono); letter-spacing:.01em; -webkit-tap-highlight-color:transparent;
  transition:color .2s var(--e), background .2s var(--e), border-color .2s var(--e), transform .14s var(--e)}}   /* фикс высота — галочка не раздувает кнопку */
.c-buy::after{{content:''; position:absolute; inset:-7px -8px}}    /* добор хит-зоны до ≥44px */
.c-buy .i-add{{flex:none}}
/* галочка «в корзине»: форма — mask, заливка — радужный градиент бейджей с переливом */
.c-buy .i-check{{display:none; width:18px; height:18px; flex:none; background:var(--rainbow); background-size:220% 100%;
  -webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6 9 17l-5-5' fill='none' stroke='%23000' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;
  mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6 9 17l-5-5' fill='none' stroke='%23000' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;
  animation:cshimmer 1.8s linear infinite}}
@keyframes cshimmer{{to{{background-position:220% 0}}}}
@media(hover:hover){{.c-buy:hover{{color:var(--ink); background:rgba(255,255,255,.09); border-color:rgba(255,255,255,.3)}}}}
.c-buy:active{{transform:scale(.94)}}
.c-buy:focus-visible, .c-media:focus-visible{{outline:2px solid #5fd9f0; outline-offset:2px}}
.c-name a:focus-visible{{outline:2px solid #5fd9f0; outline-offset:2px; border-radius:3px}}
.c-buy.in-cart .i-add,.c-buy.in-cart .c-buy__label{{display:none}}
.c-buy.in-cart .i-check{{display:inline-block}}

/* ── мобайл: компактный list-view. Фото слева мельче, инфо справа, фишка под ними,
      коммерция внизу. Та же grid-раскладка, что и десктоп — меняются размеры. ── */
@media(max-width:560px){{
  .wrap{{padding:16px 12px 64px}}
  .grid{{gap:9px}}
  .c-card{{gap:8px; padding:10px 11px; border-radius:14px}}
  .c-top{{grid-template-columns:78px 1fr; gap:11px}}     /* фото мельче */
  .c-media{{width:78px; height:78px; border-radius:11px}}
  .c-img{{padding:8%}}
  .c-meta{{gap:8px}}
  .c-badge{{font-size:10px}}
  .c-stock{{font-size:10px; gap:5px}}
  .c-name{{margin:2px 0 0}}
  .c-prefix{{font-size:10px; margin-bottom:1px}}
  .c-model{{font-size:14.5px; line-height:1.22; overflow-wrap:anywhere;
    display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}}
  .c-specs{{margin-top:5px; gap:5px}}
  .c-specs .c-chip{{font-size:10px; font-weight:500; padding:4px 7px}}
  .c-specs .c-chip:nth-of-type(n+3){{display:none}}
  .c-pitch__txt{{font-size:12px; line-height:1.45}}
  .c-foot{{align-items:center}}
  .c-price{{font-size:17px}}
  .c-cash{{font-size:10px}}
  .c-buy{{height:30px; padding:0 14px; font-size:12px}}
}}
@media(max-width:380px){{ .wrap{{padding:16px 11px 64px}} .c-top{{grid-template-columns:72px 1fr}} .c-media{{width:72px; height:72px}} }}

/* ── лайтбокс-галерея по зажатию ── */
.peek-ov{{position:fixed; inset:0; z-index:200; display:grid; place-items:center; padding:20px;
  background:rgba(8,9,13,.66); -webkit-backdrop-filter:blur(8px); backdrop-filter:blur(8px);
  opacity:0; transition:opacity .2s var(--e); -webkit-touch-callout:none}}
.peek-ov.on{{opacity:1}}
.peek-stage{{position:relative; width:min(86vw,440px); aspect-ratio:5/4; overflow:hidden; border-radius:20px;
  background:#fff; box-shadow:0 30px 80px rgba(0,0,0,.55); transform:scale(.55); transition:transform .26s var(--e); touch-action:pan-y}}
.peek-ov.on .peek-stage{{transform:scale(1)}}
.peek-track{{display:flex; height:100%; transition:transform .3s var(--e)}}
.peek-img{{flex:0 0 100%; width:100%; height:100%; object-fit:contain; padding:5%; background:#fff; -webkit-user-drag:none; user-select:none}}
.peek-close{{position:absolute; top:14px; right:14px; width:44px; height:44px; border-radius:50%; border:0; cursor:pointer;
  display:grid; place-items:center; color:#fff; background:rgba(0,0,0,.5); -webkit-backdrop-filter:blur(8px); backdrop-filter:blur(8px)}}
.peek-nav{{position:absolute; top:50%; transform:translateY(-50%); width:44px; height:44px; border-radius:50%; border:0; cursor:pointer; z-index:2;
  display:grid; place-items:center; color:#23304a; background:rgba(255,255,255,.82); -webkit-backdrop-filter:blur(8px); backdrop-filter:blur(8px)}}
.peek-prev{{left:8px}} .peek-next{{right:8px}}
.peek-dots{{position:absolute; left:0; right:0; bottom:12px; display:flex; gap:6px; justify-content:center; z-index:2}}
.peek-dot{{width:7px; height:7px; border-radius:50%; background:rgba(0,0,0,.25); transition:background .2s var(--e)}}
.peek-dot.on{{background:#4f9fef}}
.peek-close:focus-visible, .peek-nav:focus-visible{{outline:2px solid #fff; outline-offset:2px}}

@media (prefers-reduced-motion: reduce){{*{{animation:none!important; transition:none!important}}}}
@media (forced-colors: active){{ .c-pitch, .c-badge, .greet{{ -webkit-text-fill-color:currentColor; color:CanvasText; background:none }} }}
</style></head>
<body>
<div class="wrap">
  <p class="lede">Каталог · Смартфоны Samsung</p>
  <h2 class="greet">Привет! Вот что присмотрели для вас сегодня:</h2>
  <div class="grid">{CARDS}</div>
</div>
<script>
(function(){{
  let ov=null, idx=0, count=1, prevFocus=null;
  const ic=p=>'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>';
  function openPeek(media){{
    const name=(media.getAttribute('aria-label')||'').split(': ').pop().replace(/"/g,'');
    const imgs=[...media.querySelectorAll('.c-img')].map(i=>i.currentSrc||i.src).filter((s,i,a)=>s && a.indexOf(s)===i);
    count=imgs.length; idx=0; prevFocus=document.activeElement;
    ov=document.createElement('div'); ov.className='peek-ov';
    ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Фото товара');
    ov.innerHTML=
      '<div class="peek-stage"><div class="peek-track">'+imgs.map(s=>'<img class="peek-img" src="'+s+'" alt="'+name+'" draggable="false">').join('')+'</div>'+
      (count>1?'<button class="peek-nav peek-prev" aria-label="Предыдущее фото">'+ic('<path d="M15 18l-6-6 6-6"/>')+'</button><button class="peek-nav peek-next" aria-label="Следующее фото">'+ic('<path d="M9 18l6-6-6-6"/>')+'</button><div class="peek-dots">'+imgs.map((_,i)=>'<span class="peek-dot'+(i===0?' on':'')+'"></span>').join('')+'</div>':'')+
      '</div><button class="peek-close" aria-label="Закрыть">'+ic('<path d="M18 6 6 18M6 6l12 12"/>')+'</button>';
    document.body.appendChild(ov); document.body.style.overflow='hidden';
    ov.getBoundingClientRect(); ov.classList.add('on');
    if(navigator.vibrate){{ try{{navigator.vibrate(10);}}catch(e){{}} }}
    const track=ov.querySelector('.peek-track'), closeBtn=ov.querySelector('.peek-close');
    const go=n=>{{ idx=Math.max(0,Math.min(count-1,n)); track.style.transform='translateX('+(-idx*100)+'%)';
      ov.querySelectorAll('.peek-dot').forEach((d,i)=>d.classList.toggle('on',i===idx)); }};
    const prev=ov.querySelector('.peek-prev'), next=ov.querySelector('.peek-next');
    if(prev) prev.addEventListener('click',e=>{{e.stopPropagation();go(idx-1);}});
    if(next) next.addEventListener('click',e=>{{e.stopPropagation();go(idx+1);}});
    closeBtn.addEventListener('click',e=>{{e.stopPropagation();closePeek();}});
    ov.addEventListener('click',e=>{{ if(e.target===ov) closePeek(); }});
    const stage=ov.querySelector('.peek-stage'); let dsx=0,dx=0,drag=false;
    stage.addEventListener('pointerdown',e=>{{drag=true;dsx=e.clientX;dx=0;track.style.transition='none';try{{stage.setPointerCapture(e.pointerId);}}catch(_){{}}}});
    stage.addEventListener('pointermove',e=>{{ if(!drag)return; dx=e.clientX-dsx; track.style.transform='translateX(calc('+(-idx*100)+'% + '+dx+'px))'; }});
    const su=e=>{{ if(!drag)return; drag=false; track.style.transition=''; try{{stage.releasePointerCapture(e.pointerId);}}catch(_){{}} if(Math.abs(dx)>40) go(idx+(dx<0?1:-1)); else go(idx); }};
    stage.addEventListener('pointerup',su); stage.addEventListener('pointercancel',su);
    ov._key=e=>{{ if(e.key==='Escape')closePeek(); else if(e.key==='ArrowLeft')go(idx-1); else if(e.key==='ArrowRight')go(idx+1);
      else if(e.key==='Tab'){{ const f=ov.querySelectorAll('button'); if(!f.length)return; const a=f[0],z=f[f.length-1];
        if(e.shiftKey&&document.activeElement===a){{e.preventDefault();z.focus();}} else if(!e.shiftKey&&document.activeElement===z){{e.preventDefault();a.focus();}} }} }};
    document.addEventListener('keydown',ov._key);
    closeBtn.focus();
  }}
  function closePeek(){{ if(!ov) return; const o=ov; ov=null; document.removeEventListener('keydown',o._key);
    document.body.style.overflow=''; o.classList.remove('on'); setTimeout(()=>o.remove(),220);
    if(prevFocus&&prevFocus.focus) prevFocus.focus(); }}
  document.querySelectorAll('.c-media').forEach(media=>{{
    let timer=null, sx=0, sy=0;
    media.addEventListener('contextmenu', e=>e.preventDefault());
    media.addEventListener('pointerdown', e=>{{ if(ov) return; sx=e.clientX; sy=e.clientY; media._fired=false;
      timer=setTimeout(()=>{{ media._fired=true; openPeek(media); }}, 220); }});
    media.addEventListener('pointermove', e=>{{ if(Math.abs(e.clientX-sx)>8 || Math.abs(e.clientY-sy)>8) clearTimeout(timer); }});
    const end=()=>clearTimeout(timer);
    media.addEventListener('pointerup', end);
    media.addEventListener('pointercancel', end);
    // клавиатура: Enter/Space открывают галерею (long-press недоступен с клавиатуры)
    media.addEventListener('keydown', e=>{{ if((e.key==='Enter'||e.key===' ') && !ov){{ e.preventDefault(); media._fired=true; openPeek(media); }} }});
    media.addEventListener('click', e=>{{ e.preventDefault(); e.stopPropagation();
      if(media._fired){{ media._fired=false; return; }}
      alert('Быстрый просмотр (на сайте — готовый поп-ап «Хиты»)'); }});
  }});
  document.querySelectorAll('.c-buy').forEach(b=>b.addEventListener('click',e=>{{
    e.stopPropagation(); const inCart=b.classList.toggle('in-cart'); b.setAttribute('aria-label', inCart ? 'В корзине' : 'Беру');
  }}));
  // фишка-«бегущая строка»: fade по краям + drag мышью/пером (touch и колесо тоже двигают)
  document.querySelectorAll('.c-pitch').forEach(p=>{{
    const upd=()=>{{
      const max=p.scrollWidth-p.clientWidth;
      if(max<=1){{ p.classList.remove('is-scrollable'); p.style.setProperty('--fl','0px'); p.style.setProperty('--fr','0px'); return; }}
      p.classList.add('is-scrollable');
      p.style.setProperty('--fl', p.scrollLeft>1 ? '26px' : '0px');
      p.style.setProperty('--fr', p.scrollLeft < max-1 ? '26px' : '0px');
    }};
    upd();
    p.addEventListener('scroll', upd, {{passive:true}});
    window.addEventListener('resize', upd);
    let down=false, sx=0, sl=0, moved=false;
    p.addEventListener('pointerdown', e=>{{ if(e.pointerType==='touch') return; down=true; moved=false; sx=e.clientX; sl=p.scrollLeft; p.classList.add('is-grabbing'); }});
    p.addEventListener('pointermove', e=>{{ if(!down) return; const dx=e.clientX-sx; if(Math.abs(dx)>2) moved=true; p.scrollLeft=sl-dx; }});
    const end=()=>{{ down=false; p.classList.remove('is-grabbing'); }};
    p.addEventListener('pointerup', end); p.addEventListener('pointerleave', end); p.addEventListener('pointercancel', end);
    p.addEventListener('click', e=>{{ if(moved){{ e.preventDefault(); e.stopPropagation(); }} }});
    p.addEventListener('wheel', e=>{{ if(p.scrollWidth>p.clientWidth && Math.abs(e.deltaY)>Math.abs(e.deltaX)){{ p.scrollLeft+=e.deltaY; e.preventDefault(); }} }}, {{passive:false}});
  }});
}})();
</script>
</body></html>'''
open('/Users/trump/Claude Trump/tech-market/tech-market-design/catalog-card/s3.html','w',encoding='utf-8').write(HTML)
print('OK s3.html:', len(HTML), 'байт')
