import json, sys

TPL = r'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>%(title)s</title>
<meta name="claude:search" content="%(search)s">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=%(font)s&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--bg:%(bg)s;--ink:%(ink)s;--mute:%(mute)s;--line:%(line)s;--acc:%(acc)s;--band:%(band)s;--bandink:%(bandink)s}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 %(body)s;overflow-x:clip}
h1,h2,h3{margin:0;font-family:%(head)s;font-weight:%(hw)s;letter-spacing:-.02em;line-height:1.04}
h2{font-size:clamp(32px,5vw,58px)}
.w{max-width:1200px;margin:0 auto;padding:0 20px}
section{padding:84px 0}
a.btn,button{font:inherit;font-weight:700;border:0;border-radius:%(radius)s;min-height:48px;padding:0 24px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;text-decoration:none}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
.demo{background:#14181a;color:#fff;font:14px/1.4 system-ui,sans-serif;text-align:center;padding:9px 12px}
.demo a{color:#7fe3ee}
.hero{position:relative;min-height:min(88vh,820px);display:flex;flex-direction:column;color:#fff;background:#222}
.hero img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%(pos)s}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 25%%,rgba(0,0,0,.1) 45%%,rgba(0,0,0,.82)),linear-gradient(90deg,rgba(0,0,0,.4),rgba(0,0,0,0) 65%%)}
.hero>*{position:relative;z-index:1}.hero>.w{width:100%%}
.bar{display:flex;align-items:center;gap:20px;min-height:70px}
.logo{font-family:%(head)s;font-weight:%(hw)s;font-size:26px;color:#fff;text-decoration:none;margin-right:auto}
.bar a.lnk{color:#fff;text-decoration:none;opacity:.9}
.hb{margin-top:auto;padding-bottom:56px}
.hb h1{font-size:clamp(42px,8vw,100px);max-width:12ch;text-shadow:0 2px 18px rgba(0,0,0,.45)}
.hb p{font-size:clamp(17px,2vw,21px);max-width:30em;margin:18px 0 26px;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.pri{background:var(--acc);color:%(accink)s}
.list{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%%,330px),1fr));gap:0 48px;margin-top:32px}
.row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 16px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line)}
.row h3{font-size:21px;font-weight:700;font-family:inherit;letter-spacing:0}
.row .pr{font-size:21px;font-weight:800;white-space:nowrap}
.row p{margin:0;color:var(--mute);font-size:15px}
.ctl{grid-column:2;justify-self:end}
.add{background:var(--acc);color:%(accink)s;min-height:44px;padding:0 18px}
.qty{display:flex;align-items:center;gap:4px}
.qty button{width:44px;padding:0;min-height:44px;background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--line)}
.qty span{min-width:26px;text-align:center;font-weight:800}
.note{color:var(--mute);font-size:14px;margin-top:8px}
.ord{background:var(--band);color:var(--bandink)}
.ord .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,430px);gap:48px;align-items:start}
.ln{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid rgba(127,127,127,.35)}
form{background:var(--bg);color:var(--ink);border-radius:22px;padding:26px;display:grid;gap:14px}
form h3{font-size:24px}
label{font-weight:600;font-size:15px;display:block}
input,select{width:100%%;font:inherit;font-size:16px;min-height:50px;border-radius:12px;border:2px solid var(--line);padding:0 14px;margin-top:6px;background:#fff;color:#111}
.tot{display:flex;justify-content:space-between;font-size:24px;font-weight:800}
.go{background:var(--acc);color:%(accink)s;width:100%%}.go:disabled{opacity:.4}
.done{background:var(--band);color:var(--bandink);border-radius:12px;padding:12px 14px;font-weight:600}
.ab .w{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:56px;align-items:center}
.ph{border-radius:22px;overflow:hidden;aspect-ratio:4/3}.ph img{width:100%%;height:100%%;object-fit:cover;display:block}
.ab p{font-size:19px;color:var(--mute);margin-top:18px}
.ct{border-top:1px solid var(--line)}
.addr{font-family:%(head)s;font-weight:%(hw)s;font-size:clamp(32px,5vw,58px);line-height:1.05;margin:18px 0 22px}
dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 22px;font-size:18px;margin:0}
dt{color:var(--mute)}dd{margin:0;font-weight:600}
footer{padding:24px 0 40px;font-size:13px;color:var(--mute)}footer a{color:inherit}
@media(max-width:820px){.ord .w,.ab .w{grid-template-columns:1fr;gap:28px}.bar a.lnk{display:none}.hero img{height:56%%}.hero::after{background:linear-gradient(180deg,rgba(0,0,0,.4),rgba(0,0,0,0) 22%%,rgba(0,0,0,0) 40%%,%(dark)s 56%%)}.hero{background:%(dark)s}}
</style>
</head>
<body>
<div class="demo">Это пример сайта от <a href="index.html">Saytqa.kz</a>. Название, цены и адрес придуманы.</div>
<header class="hero">
  <img src="%(heroimg)s" alt="%(heroalt)s">
  <div class="w bar"><a class="logo" href="#">%(name)s</a><a class="lnk" href="#cat">%(catname)s</a><a class="lnk" href="#order">Заказ</a><a class="lnk" href="#contacts">Контакты</a></div>
  <div class="w hb">
    <h1>%(h1)s</h1>
    <p>%(lead)s</p>
    <a class="btn pri" href="#cat">%(cta)s</a>
  </div>
</header>
<section id="cat">
  <div class="w">
    <h2>%(catname)s</h2>
    <div class="list" id="list"></div>
  </div>
</section>
<section class="ord" id="order">
  <div class="w">
    <div><h2>Ваш заказ</h2><div id="lines" style="margin-top:22px"></div></div>
    <form id="form" novalidate>
      <h3>%(formh)s</h3>
      %(fields)s
      <label>Имя<input id="nm" autocomplete="given-name"></label>
      <label>Телефон<input type="tel" autocomplete="tel" inputmode="tel"></label>
      <div class="tot"><span>Итого</span><span id="tt">0 ₸</span></div>
      <button class="go" id="go" type="submit">Оформить заказ</button>
      <div class="done" id="done" hidden></div>
      <p class="note" style="margin:0">Это пример: заказ никуда не отправляется.</p>
    </form>
  </div>
</section>
<section class="ab">
  <div class="w">
    <div class="ph"><img src="%(img2)s" alt="%(alt2)s" loading="lazy"></div>
    <div><h2>%(abh)s</h2><p>%(abp)s</p></div>
  </div>
</section>
<section class="ct" id="contacts">
  <div class="w">
    <h2>Где нас найти</h2>
    <div class="addr">%(addr)s</div>
    <dl><dt>Часы</dt><dd>%(hours)s</dd><dt>Телефон</dt><dd>+7 700 000 00 00</dd><dt>Instagram</dt><dd>%(insta)s</dd></dl>
  </div>
</section>
<footer><div class="w">%(name)s — пример сайта от <a href="index.html">Saytqa.kz</a>. Фото: %(credits)s; Wikimedia Commons.</div></footer>
<script>
{
const M=%(items)s;
let cart={};
const $=i=>document.getElementById(i);
const f=n=>n.toLocaleString('ru-RU')+' ₸';
const q=m=>`<div class="qty"><button type="button" data-d="${m.id}" aria-label="Убрать: ${m.n}">−</button><span>${cart[m.id]}</span><button type="button" data-a="${m.id}" aria-label="Ещё: ${m.n}">+</button></div>`;
function draw(){
 $('list').innerHTML=M.map(m=>`<div class="row"><h3>${m.n}</h3><span class="pr">${f(m.p)}</span><p>${m.d}</p><div class="ctl">${cart[m.id]?q(m):`<button type="button" class="add" data-a="${m.id}">В заказ</button>`}</div></div>`).join('');
 const ls=M.filter(m=>cart[m.id]);const t=ls.reduce((s,m)=>s+m.p*cart[m.id],0);
 $('lines').innerHTML=ls.length?ls.map(m=>`<div class="ln"><span>${m.n} × ${cart[m.id]}</span><b>${f(m.p*cart[m.id])}</b></div>`).join(''):'<p>Пока пусто. Выберите что-нибудь выше.</p>';
 $('tt').textContent=f(t);$('go').disabled=!ls.length;
}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.a){cart[b.dataset.a]=(cart[b.dataset.a]||0)+1;$('done').hidden=true;draw()}
 else if(b.dataset.d){const k=b.dataset.d;if(--cart[k]<1)delete cart[k];draw()}});
$('form').addEventListener('submit',e=>{e.preventDefault();if(!Object.keys(cart).length)return;cart={};draw();
 const d=$('done');d.textContent=`${$('nm').value.trim()||'Спасибо'}, заказ принят! %(donemsg)s`;d.hidden=false});
draw();
}
</script>
</body>
</html>
'''

def build(cfg, out):
    cfg = dict(cfg)
    cfg['items'] = json.dumps(cfg['items'], ensure_ascii=False)
    open(out, 'w').write(TPL % cfg)

gul = dict(
 title='Цветы «Гүл» — пример сайта', name='Гүл',
 search='Пример сайта цветочного магазина на русском: фото флориста на первом экране, каталог букетов с ценами в тенге, заказ с доставкой по дате и адресу, контакты. Похоже на сайт небольшого цветочного магазина.',
 font='Playfair+Display:wght@600;700&family=Manrope:wght@400;600;700;800',
 head="'Playfair Display',Georgia,serif", hw='700', body="Manrope,system-ui,sans-serif",
 bg='#fffdfb', ink='#2a1d22', mute='#6f5d63', line='#ecdfe2', acc='#b4235a', accink='#fff', band='#f3e4ea', bandink='#2a1d22', radius='999px',
 pos='35% 50%', heroimg='gul-hero.webp', heroalt='Флорист подрезает стебли букета',
 h1='Свежие букеты с доставкой', lead='Соберём букет сегодня и привезём к нужному часу. Каждый букет фотографируем перед отправкой.', cta='Выбрать букет',
 catname='Букеты', formh='Доставка',
 fields='<label>Дата<input type="date"></label><label>Время<select><option>10:00–13:00</option><option>13:00–16:00</option><option>16:00–19:00</option><option>19:00–21:00</option></select></label><label>Адрес<input autocomplete="street-address"></label>',
 img2='gul-2.webp', alt2='Букет экзотических цветов в ведре на прилавке',
 abh='Цветы, которые стоят неделю', abp='Получаем цветы три раза в неделю и храним в холодильнике. Если букет завянет раньше чем через 5 дней, соберём новый бесплатно.',
 addr='ул. Абая, 21', hours='каждый день, 8:00–21:00', insta='@gul.flowers',
 credits='direct2Florist, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; Leo219, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>',
 donemsg='Флорист позвонит, чтобы уточнить детали.', dark='#2a1d22',
 items=[
  dict(id='r15',n='15 красных роз',d='Розы 60 см в крафтовой бумаге',p=18000),
  dict(id='r25',n='25 роз микс',d='Белые и розовые, лента в тон',p=27000),
  dict(id='tul',n='Тюльпаны, 21 шт.',d='Весенний букет, цвета на выбор',p=15000),
  dict(id='box',n='Цветы в коробке',d='Шляпная коробка, сезонные цветы',p=22000),
  dict(id='ex',n='Экзотика',d='Протеи и леукадендроны, стоят 2 недели',p=25000),
  dict(id='mini',n='Мини-букет',d='Небольшой букет к подарку',p=7000),
 ])

nan = dict(
 title='Пекарня «Нан» — пример сайта', name='Нан',
 search='Пример сайта пекарни на русском: фото хлеба в печи на первом экране, список хлеба и выпечки с ценами в тенге, предзаказ на завтра, контакты. Похоже на сайт небольшой городской пекарни.',
 font='Rubik:wght@400;500;700;800',
 head="Rubik,system-ui,sans-serif", hw='800', body="Rubik,system-ui,sans-serif",
 bg='#fbf8f2', ink='#231a12', mute='#6b5e50', line='#e6dccd', acc='#1f5c45', accink='#fff', band='#1f5c45', bandink='#fff', radius='12px',
 pos='50% 60%', heroimg='nan-hero.webp', heroalt='Круглые ржаные хлебы в открытой каменной печи',
 h1='Хлеб из печи каждое утро', lead='Печём на закваске с 5 утра. Закажите вечером — заберёте горячий хлеб завтра.', cta='Выбрать хлеб',
 catname='Хлеб и выпечка', formh='Предзаказ на завтра',
 fields='<label>Заберу в<select><option>7:00–9:00</option><option>9:00–12:00</option><option>12:00–15:00</option><option>15:00–19:00</option></select></label>',
 img2='nan-2.webp', alt2='Тесто подходит в плетёных корзинах на деревянном столе',
 abh='Тесто отдыхает 16 часов', abp='Мы не используем дрожжи из пакета: только закваска, мука, вода и соль. Поэтому хлеб долго остаётся мягким.',
 addr='ул. Достык, 8', hours='каждый день, 7:00–19:00', insta='@nan.bakery',
 credits='Johann Jaritz, <a href="https://creativecommons.org/licenses/by-sa/3.0/at/">CC BY-SA 3.0 AT</a>; Wald1siedel, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>',
 donemsg='Хлеб будет ждать вас завтра.', dark='#1d1610',
 items=[
  dict(id='rye',n='Ржаной на закваске',d='800 г, с тмином',p=1200),
  dict(id='wht',n='Пшеничный батон',d='600 г, хрустящая корочка',p=900),
  dict(id='baur',n='Баурсаки',d='10 штук, к чаю',p=1000),
  dict(id='lep',n='Лепёшка тандырная',d='Печём каждый час',p=400),
  dict(id='sams',n='Самса с мясом',d='Из тандыра, 1 шт.',p=700),
  dict(id='cin',n='Булочка с корицей',d='Сливочная глазурь',p=650),
 ])

build(gul, sys.argv[1] + '/gul.html')
build(nan, sys.argv[1] + '/nan.html')
