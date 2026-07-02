# -*- coding: utf-8 -*-
"""Sci-fi / «космический корабль» концепты карточки каталога.
Тёмная тема, полупрозрачные HUD-панели, неон, голография. Не привязано к стилю сайта.
3 варианта: S1 HUD Cockpit · S2 Hologram · S3 Glass Panel. Реальные товары из /tmp/cards.json."""
import json, html

src = json.load(open('/tmp/cards.json', encoding='utf-8'))
DEF = [
 (0,'hit',['256 ГБ','Titanium','eSIM'],'Камера-перископ и титан — флагман, который не стыдно достать.'),
 (3,'hit',['256 ГБ','Black','2 SIM'],'Самый умный Galaxy: ИИ-обработка снимков на лету.'),
 (11,'premium',['1 ТБ','Black','eSIM'],'Складной экран-планшет в кармане без компромиссов.'),
 (10,'new',['256 ГБ','Coral','eSIM'],'Раскладушка в ладонь, ловит каждый взгляд.'),
 (8,'',['256 ГБ','Violet','2 SIM'],'Яркий экран и батарея на двое суток.'),
 (5,'premium',['512 ГБ','Titanium','eSIM'],'Максимум памяти для съёмки в 8K.'),
 (1,'',['256 ГБ','Icyblue','2 SIM'],'Лёгкий корпус и честная цена флагмана.'),
 (2,'new',['256 ГБ','Silver','eSIM'],'Свежий S25+ в серебре, топовая начинка.'),
]
BADGE={'hit':'Хит','new':'Новинка','premium':'Premium'}
def fmt(n): return f'{n:,}'.replace(',', ' ')

items=[]
for i,b,sp,p in DEF:
    s=src[i]
    items.append(dict(name=s['name'],img=s['img'],hover=s['hover'] or s['img'],
        price=s['price'],mir=round(s['price']*1.025/10)*10,badge=b,specs=sp,pitch=p))

CART='<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.6L23 6H6"/></svg>'

def chips(sp,cls): return ''.join(f'<span class="{cls}">{html.escape(t)}</span>' for t in sp)
def badge(b,cls): return f'<span class="{cls} {cls}--{b}">{BADGE[b]}</span>' if b else ''

# S1 · HUD Cockpit
def s1(it):
    return f'''
    <article class="s1" data-tilt>
      <span class="s1-cor s1-cor--tl"></span><span class="s1-cor s1-cor--tr"></span>
      <span class="s1-cor s1-cor--bl"></span><span class="s1-cor s1-cor--br"></span>
      <div class="s1-screen">
        {badge(it["badge"],"s1-badge")}
        <img src="{it["img"]}" alt="{html.escape(it["name"])}" loading="lazy">
        <img class="hv" src="{it["hover"]}" alt="" aria-hidden="true" loading="lazy">
        <span class="s1-scan"></span>
      </div>
      <div class="s1-body">
        <h3 class="s1-name">{html.escape(it["name"])}</h3>
        <div class="s1-spec">{chips(it["specs"],"s1-chip")}</div>
        <p class="s1-pitch">{html.escape(it["pitch"])}</p>
        <div class="s1-stock"><i></i>в наличии · самовывоз сегодня</div>
        <div class="s1-foot">
          <div class="s1-price">{fmt(it["price"])} ₽<span>МИР {fmt(it["mir"])} ₽</span></div>
          <button class="s1-buy">{CART}<b>Беру</b></button>
        </div>
      </div>
    </article>'''

# S2 · Hologram
def s2(it):
    return f'''
    <article class="s2">
      <span class="s2-rim"></span>
      <div class="s2-in">
        <div class="s2-screen">
          {badge(it["badge"],"s2-badge")}
          <img src="{it["img"]}" alt="{html.escape(it["name"])}" loading="lazy">
          <img class="hv" src="{it["hover"]}" alt="" aria-hidden="true" loading="lazy">
        </div>
        <h3 class="s2-name">{html.escape(it["name"])}</h3>
        <div class="s2-spec">{chips(it["specs"],"s2-chip")}</div>
        <p class="s2-pitch">{html.escape(it["pitch"])}</p>
        <div class="s2-stock"><i></i>в наличии · самовывоз сегодня</div>
        <div class="s2-foot">
          <div class="s2-price">{fmt(it["price"])} ₽<span>по карте МИР {fmt(it["mir"])} ₽</span></div>
          <button class="s2-buy">{CART}<b>Беру</b></button>
        </div>
      </div>
    </article>'''

# S3 · Glass Panel
def s3(it):
    return f'''
    <article class="s3">
      <div class="s3-screen">
        {badge(it["badge"],"s3-badge")}
        <img src="{it["img"]}" alt="{html.escape(it["name"])}" loading="lazy">
        <img class="hv" src="{it["hover"]}" alt="" aria-hidden="true" loading="lazy">
      </div>
      <div class="s3-body">
        <h3 class="s3-name">{html.escape(it["name"])}</h3>
        <div class="s3-spec">{chips(it["specs"],"s3-chip")}</div>
        <p class="s3-pitch">{html.escape(it["pitch"])}</p>
        <div class="s3-stock"><i></i>в наличии · самовывоз сегодня</div>
        <div class="s3-foot">
          <div class="s3-price">{fmt(it["price"])} ₽<span>по карте МИР {fmt(it["mir"])} ₽</span></div>
          <button class="s3-buy">{CART}<b>Беру</b></button>
        </div>
      </div>
    </article>'''

G1=''.join(s1(i) for i in items); G2=''.join(s2(i) for i in items); G3=''.join(s3(i) for i in items)

HTML=f'''<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>tech-market · sci-fi концепты</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{
  --cyan:#22d3ee; --teal:#5eead4; --violet:#a78bfa; --magenta:#e879f9; --lime:#bef264; --amber:#fbbf24;
  --mono:'JetBrains Mono',ui-monospace,Menlo,monospace;
  --sans:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif;
  --e:cubic-bezier(.22,.61,.36,1);
  --holo:conic-gradient(from 0deg,#22d3ee,#a78bfa,#e879f9,#bef264,#22d3ee);
}}
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{font-family:var(--sans); color:#e7ecf5; background:#070b14; -webkit-font-smoothing:antialiased;
  background-image:
    radial-gradient(60% 50% at 12% 0%, rgba(34,211,238,.10), transparent 60%),
    radial-gradient(55% 45% at 92% 5%, rgba(167,139,250,.12), transparent 55%),
    radial-gradient(70% 60% at 80% 100%, rgba(232,121,249,.08), transparent 55%),
    linear-gradient(180deg,#070b14,#0a0f1c);
  background-attachment:fixed}}
/* лёгкая HUD-сетка фона */
body::before{{content:''; position:fixed; inset:0; z-index:0; pointer-events:none; opacity:.35;
  background-image:linear-gradient(rgba(120,160,220,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(120,160,220,.05) 1px,transparent 1px);
  background-size:42px 42px}}

.bar{{position:sticky; top:0; z-index:30; display:flex; gap:14px; align-items:center; flex-wrap:wrap;
  padding:13px 22px; background:rgba(8,12,20,.72); backdrop-filter:blur(14px); border-bottom:1px solid rgba(120,160,220,.12)}}
.bar h1{{font:600 13px var(--mono); margin:0; color:#cdd7e8}} .bar h1 b{{color:var(--cyan)}}
.bar .sp{{flex:1}}
.tabs{{display:inline-flex; gap:3px; padding:3px; background:rgba(120,160,220,.08); border-radius:11px}}
.tabs button{{font:600 12px var(--mono); border:0; background:transparent; color:#8595ac; padding:8px 13px; border-radius:9px; cursor:pointer; transition:.2s var(--e)}}
.tabs button.on{{background:rgba(34,211,238,.16); color:var(--cyan); box-shadow:inset 0 0 0 1px rgba(34,211,238,.4)}}

.wrap{{position:relative; z-index:1; max-width:1240px; margin:0 auto; padding:30px 22px 90px}}
.lede{{margin:0 0 6px; font:500 11px var(--mono); color:#62748f}}
.title{{margin:0 0 4px; font:600 22px var(--sans); letter-spacing:-.01em; color:#eef2f8}}
.sub{{margin:0 0 26px; font:400 13px/1.5 var(--sans); color:#8595ac; max-width:580px}}
.scene{{display:none}} .scene.on{{display:block}}
.grid{{display:grid; grid-template-columns:repeat(4,1fr); gap:20px}}
@media(max-width:1080px){{.grid{{grid-template-columns:repeat(3,1fr)}}}}
@media(max-width:780px){{.grid{{grid-template-columns:repeat(2,1fr); gap:13px}}}}

/* «экран» с фото — светлое окно как дисплей в кокпите */
.s1-screen,.s2-screen,.s3-screen{{position:relative; aspect-ratio:1/1; overflow:hidden;
  background:radial-gradient(120% 120% at 50% 0%,#f4f7fb,#dfe6ef)}}
.s1-screen img,.s2-screen img,.s3-screen img{{position:absolute; inset:0; width:100%; height:100%; object-fit:contain; padding:10%; transition:opacity .5s var(--e), transform .6s var(--e)}}
.hv{{opacity:0}}

/* единая кнопка-чип/наличие базово */
.s1-chip,.s2-chip,.s3-chip{{font:500 10px var(--mono); padding:4px 8px; border-radius:6px; white-space:nowrap}}

/* ═══════ S1 · HUD COCKPIT ═══════ */
.s1{{position:relative; background:rgba(14,22,36,.55); backdrop-filter:blur(12px) saturate(1.2);
  border:1px solid rgba(120,160,220,.18); padding:0; transform-style:preserve-3d; will-change:transform;
  clip-path:polygon(16px 0,100% 0,100% calc(100% - 16px),calc(100% - 16px) 100%,0 100%,0 16px);
  box-shadow:0 10px 40px rgba(0,0,0,.5), inset 0 0 0 1px rgba(34,211,238,.06);
  transition:box-shadow .35s var(--e), border-color .35s var(--e)}}
.s1:hover{{border-color:rgba(34,211,238,.5); box-shadow:0 14px 50px rgba(0,0,0,.55), 0 0 24px rgba(34,211,238,.18)}}
.s1:hover img:not(.hv){{opacity:0}} .s1:hover .hv{{opacity:1}} .s1:hover .s1-screen img{{transform:scale(1.04)}}
.s1-cor{{position:absolute; width:13px; height:13px; z-index:3; pointer-events:none; opacity:.5; transition:.3s var(--e)}}
.s1:hover .s1-cor{{opacity:1}}
.s1-cor--tl{{top:6px; left:6px; border-top:1.5px solid var(--cyan); border-left:1.5px solid var(--cyan)}}
.s1-cor--tr{{top:6px; right:6px; border-top:1.5px solid var(--cyan); border-right:1.5px solid var(--cyan)}}
.s1-cor--bl{{bottom:6px; left:6px; border-bottom:1.5px solid var(--cyan); border-left:1.5px solid var(--cyan)}}
.s1-cor--br{{bottom:6px; right:6px; border-bottom:1.5px solid var(--cyan); border-right:1.5px solid var(--cyan)}}
.s1-scan{{position:absolute; inset:0; pointer-events:none; opacity:.5;
  background:repeating-linear-gradient(0deg,rgba(10,20,35,.06) 0 2px,transparent 2px 4px)}}
.s1-badge{{position:absolute; top:9px; left:9px; z-index:2; font:600 10px var(--mono); padding:4px 9px;
  color:#06121c; background:var(--cyan); clip-path:polygon(5px 0,100% 0,100% 100%,0 100%,0 5px)}}
.s1-badge--premium{{background:var(--violet)}} .s1-badge--new{{background:var(--lime)}}
.s1-body{{padding:14px 14px 15px; display:flex; flex-direction:column; gap:8px}}
.s1-name{{margin:0; font:500 14px/1.3 var(--sans); color:#eef2f8}}
.s1-chip{{color:#bcd4e6; background:rgba(34,211,238,.1); box-shadow:inset 0 0 0 1px rgba(34,211,238,.18)}}
.s1-pitch{{margin:0; font:400 11.5px/1.45 var(--sans); color:#8ea0b8; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}}
.s1-stock{{display:flex; align-items:center; gap:7px; font:500 11px var(--mono); color:var(--teal)}}
.s1-stock i{{width:6px; height:6px; border-radius:50%; background:var(--teal); box-shadow:0 0 8px var(--teal)}}
.s1-foot{{display:flex; align-items:center; justify-content:space-between; gap:10px; margin-top:2px}}
.s1-price{{display:flex; flex-direction:column; font:700 17px var(--mono); color:#fff; font-variant-numeric:tabular-nums}}
.s1-price span{{font:500 9.5px var(--mono); color:#7e90a8}}
.s1-buy{{display:inline-flex; align-items:center; gap:6px; cursor:pointer; height:44px; padding:0 15px; border:0;
  color:#06121c; font:600 12.5px var(--mono); background:var(--cyan);
  clip-path:polygon(7px 0,100% 0,100% calc(100% - 7px),calc(100% - 7px) 100%,0 100%,0 7px);
  box-shadow:0 0 16px rgba(34,211,238,.45); transition:.2s var(--e)}}
.s1-buy:hover{{background:#67e8f9; box-shadow:0 0 24px rgba(34,211,238,.7)}}
.s1-buy.added{{background:var(--lime); box-shadow:0 0 18px rgba(190,242,100,.5)}}

/* ═══════ S2 · HOLOGRAM ═══════ */
.s2{{position:relative; border-radius:18px; padding:1.4px; isolation:isolate}}
.s2-rim{{position:absolute; inset:0; z-index:0; border-radius:18px; padding:1.4px; pointer-events:none; opacity:.55;
  background:var(--holo); -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0); -webkit-mask-composite:xor; mask-composite:exclude}}
.s2-rim::before{{content:''; position:absolute; inset:-60%; background:var(--holo); animation:spin 6s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.s2:hover .s2-rim{{opacity:1}}
.s2-in{{position:relative; z-index:1; border-radius:17px; overflow:hidden; background:rgba(12,18,32,.72);
  backdrop-filter:blur(16px) saturate(1.3); display:flex; flex-direction:column; gap:8px; padding-bottom:15px;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}}
.s2-screen{{border-radius:17px 17px 0 0}}
.s2:hover .s2-in img:not(.hv){{opacity:0}} .s2:hover .hv{{opacity:1}} .s2:hover .s2-screen img{{transform:scale(1.04)}}
.s2-badge{{position:absolute; top:10px; left:10px; z-index:2; font:600 10px var(--mono); padding:4px 10px; border-radius:999px;
  color:#0a1020; background:rgba(255,255,255,.85); backdrop-filter:blur(8px)}}
.s2-badge--premium{{background:rgba(167,139,250,.9); color:#0a1020}} .s2-badge--new{{background:rgba(190,242,100,.9)}}
.s2-name{{margin:0; padding:0 14px; font:500 14px/1.3 var(--sans); color:#eef2f8}}
.s2-spec{{padding:0 14px; display:flex; flex-wrap:wrap; gap:5px}}
.s2-chip{{color:#cdd9ea; background:rgba(255,255,255,.06); box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}}
.s2-pitch{{margin:0; padding:0 14px; font:400 11.5px/1.45 var(--sans); color:#8ea0b8; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}}
.s2-stock{{display:flex; align-items:center; gap:7px; padding:0 14px; font:500 11px var(--mono); color:var(--teal)}}
.s2-stock i{{width:6px; height:6px; border-radius:50%; background:var(--teal); box-shadow:0 0 8px var(--teal)}}
.s2-foot{{display:flex; align-items:center; justify-content:space-between; gap:10px; padding:2px 14px 0}}
.s2-price{{display:flex; flex-direction:column; font:700 17px var(--mono); color:#fff; font-variant-numeric:tabular-nums}}
.s2-price span{{font:500 9.5px var(--mono); color:#8294ac}}
.s2-buy{{display:inline-flex; align-items:center; gap:6px; cursor:pointer; height:44px; padding:0 16px; border-radius:999px;
  color:#0a1020; font:600 12.5px var(--mono); background:linear-gradient(180deg,#7de3f0,#22d3ee);
  box-shadow:0 0 16px rgba(34,211,238,.4), inset 0 1px 0 rgba(255,255,255,.6); transition:.2s var(--e)}}
.s2-buy:hover{{filter:brightness(1.08); box-shadow:0 0 26px rgba(34,211,238,.65), inset 0 1px 0 rgba(255,255,255,.7)}}
.s2-buy.added{{background:linear-gradient(180deg,#d4ff8a,#bef264)}}

/* ═══════ S3 · GLASS PANEL ═══════ */
.s3{{position:relative; border-radius:16px; overflow:hidden; background:rgba(255,255,255,.05);
  border:1px solid rgba(255,255,255,.1); backdrop-filter:blur(18px) saturate(1.2);
  box-shadow:0 12px 40px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.12);
  transition:transform .35s var(--e), box-shadow .35s var(--e), border-color .35s var(--e)}}
.s3:hover{{transform:translateY(-4px); border-color:rgba(94,234,212,.4); box-shadow:0 18px 54px rgba(0,0,0,.5), 0 0 22px rgba(94,234,212,.18)}}
.s3:hover img:not(.hv){{opacity:0}} .s3:hover .hv{{opacity:1}} .s3:hover .s3-screen img{{transform:scale(1.04)}}
.s3-badge{{position:absolute; top:10px; left:10px; z-index:2; font:600 10px var(--mono); padding:4px 10px; border-radius:8px;
  color:#0a1020; background:rgba(255,255,255,.8); backdrop-filter:blur(8px)}}
.s3-badge--premium{{background:rgba(20,26,40,.6); color:#eef2ff; box-shadow:inset 0 0 0 1px rgba(255,255,255,.2)}}
.s3-badge--new{{background:rgba(190,242,100,.9)}}
.s3-body{{padding:14px 15px 15px; display:flex; flex-direction:column; gap:8px}}
.s3-name{{margin:0; font:500 14px/1.3 var(--sans); color:#eef2f8}}
.s3-chip{{color:#cdd9ea; background:rgba(255,255,255,.07); box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}}
.s3-pitch{{margin:0; font:400 11.5px/1.45 var(--sans); color:#90a1b8; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}}
.s3-stock{{display:flex; align-items:center; gap:7px; font:500 11px var(--mono); color:var(--teal)}}
.s3-stock i{{width:6px; height:6px; border-radius:50%; background:var(--teal); box-shadow:0 0 8px var(--teal)}}
.s3-foot{{display:flex; align-items:center; justify-content:space-between; gap:10px; margin-top:2px}}
.s3-price{{display:flex; flex-direction:column; font:700 17px var(--mono); color:#fff; font-variant-numeric:tabular-nums}}
.s3-price span{{font:500 9.5px var(--mono); color:#8294ac}}
.s3-buy{{display:inline-flex; align-items:center; gap:6px; cursor:pointer; height:44px; padding:0 16px; border-radius:11px;
  color:#eafcff; font:600 12.5px var(--mono); background:rgba(94,234,212,.14);
  border:1px solid rgba(94,234,212,.5); box-shadow:inset 0 0 12px rgba(94,234,212,.15); transition:.2s var(--e)}}
.s3-buy:hover{{background:rgba(94,234,212,.24); box-shadow:inset 0 0 16px rgba(94,234,212,.3), 0 0 18px rgba(94,234,212,.3)}}
.s3-buy.added{{color:#0a1020; background:var(--lime); border-color:var(--lime)}}

.s1-buy,.s2-buy,.s3-buy{{touch-action:manipulation}}
.s1-buy:focus-visible,.s2-buy:focus-visible,.s3-buy:focus-visible{{outline:2px solid var(--cyan); outline-offset:2px}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important; transition:none!important}}}}
</style></head>
<body>
<div class="bar">
  <h1>tech-market · <b>sci-fi концепты</b></h1><div class="sp"></div>
  <div class="tabs" id="tabs">
    <button data-s="1" class="on">S1 · HUD Cockpit</button>
    <button data-s="2">S2 · Hologram</button>
    <button data-s="3">S3 · Glass Panel</button>
  </div>
</div>
<div class="scene on" id="scene1"><div class="wrap">
  <p class="lede">Концепт S1</p><h2 class="title">HUD Cockpit</h2>
  <p class="sub">Полупрозрачная панель с обрезанными углами как в кокпите, угловые HUD-скобки загораются на наведении, сканлайны на «дисплее» с товаром, неоновая кнопка-чип. Фото на светлом экране для читаемости.</p>
  <div class="grid">{G1}</div></div></div>
<div class="scene" id="scene2"><div class="wrap">
  <p class="lede">Концепт S2</p><h2 class="title">Hologram</h2>
  <p class="sub">Голопроекция: по краю медленно вращается переливающийся контур (cyan→violet→magenta→lime), панель полупрозрачная тёмная. Самый «голографический».</p>
  <div class="grid">{G2}</div></div></div>
<div class="scene" id="scene3"><div class="wrap">
  <p class="lede">Концепт S3</p><h2 class="title">Glass Panel</h2>
  <p class="sub">Чистая полупрозрачная стеклянная панель корабля: матовое стекло, мягкая бирюзовая грань на наведении, минимум деталей. Сдержанный sci-fi.</p>
  <div class="grid">{G3}</div></div></div>
<script>
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{{
  document.querySelectorAll('#tabs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');
  document.querySelectorAll('.scene').forEach(s=>s.classList.remove('on'));
  document.getElementById('scene'+b.dataset.s).classList.add('on');
}});
document.querySelectorAll('[data-tilt]').forEach(c=>{{
  c.addEventListener('pointermove',e=>{{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
    c.style.transform=`perspective(820px) rotateX(${{(-y*4).toFixed(2)}}deg) rotateY(${{(x*5).toFixed(2)}}deg)`;}});
  c.addEventListener('pointerleave',()=>c.style.transform='');
}});
document.querySelectorAll('.s1-buy,.s2-buy,.s3-buy').forEach(b=>b.onclick=e=>{{
  e.stopPropagation(); b.classList.toggle('added');
  const t=b.querySelector('b'); t.textContent=b.classList.contains('added')?'В корзине':'Беру';
}});
</script>
</body></html>'''
open('/Users/trump/Claude Trump/tech-market/tech-market-design/catalog-card/scifi.html','w',encoding='utf-8').write(HTML)
print('OK scifi.html:', len(HTML), 'байт')
