# -*- coding: utf-8 -*-
"""Genera grupoumbral.co (ES + EN) a partir de un solo contenido bilingüe."""
import json, os, re, sys, shutil, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief as BR

HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, "assets.json")))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
L = "es"

def T(es, en):
    return es if L == "es" else en

UNS = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w={}&h={}&q=70"
def img(pid, w, h, alt="", lazy=True):
    return '<img{} src="{}" alt="{}">'.format(' loading="lazy"' if lazy else "", UNS.format(pid, w, h), H.escape(alt))

P = {  # foto por tema (ya usadas en el sitio)
 "snacks":"1787712000367-196bdf1d0f2f","choco":"1610450949065-1f2841536c88","pipeta":"1614935151651-0bea6508db6b",
 "gondola":"1534723452862-4c874018d66d","polvo":"1593095948071-474c5cc2989d","operario":"1762330018258-2cf9b8f80618",
 "sb":"1562245376-3f9dae9f0e73","edul":"1634612831148-03a8550e1d52","fibra":"1693996046865-19217d179161",
 "pan":"1509440159596-0249088772ff","chocol":"1623660053975-cf75a8be0908","confi":"1635342219731-4ae2bf39e1e9",
 "bebidas":"1613637069737-2cce919a4ab7","lacteos":"1571212515416-fef01fc43637","barras":"1633360821154-1935fb5671e6",
 "lab":"1658387575558-b36be686c2cb","planta":"1651525670099-f828fb5478a5","reunion":"1600880292203-757bb62b4baf",
}

# ---------- rutas por idioma ----------
PAGES = ["home","ing","marca","des","maq","brief","pol"]
ROUTE = {
 "es":{"home":"/","ing":"/ingredientes/","marca":"/marca-propia/","des":"/desarrollo/","maq":"/maquiladores/","brief":"/brief/","pol":"/politica-de-datos/"},
 "en":{"home":"/en/","ing":"/en/ingredients/","marca":"/en/private-label/","des":"/en/development/","maq":"/en/manufacturers/","brief":"/en/brief/","pol":"/en/privacy-policy/"},
}
def R(k): return ROUTE[L][k]
def other(k): return ROUTE["en" if L=="es" else "es"][k]

WA_ES = "https://wa.me/573006133231?text=Hola%20Umbral%2C%20quiero%20hablar%20sobre%20un%20producto."
WA_EN = "https://wa.me/573006133231?text=Hi%20Umbral%2C%20I%27d%20like%20to%20talk%20about%20a%20product."
def WA(): return T(WA_ES, WA_EN)

LOGO = '<svg viewBox="0 0 718.31 112.5" role="img" aria-label="Umbral"><rect width="24.75" height="87.5" fill="#0B2152"/><rect x="75.25" width="24.75" height="87.5" fill="#0B2152"/><rect y="87.5" width="100" height="25" fill="#15784A"/><use href="#wm" fill="#0B2152" transform="translate(199.13 101.812) scale(.132588)"/></svg>'

NEWCSS = r"""
nav a{white-space:nowrap}
@media (max-width:1120px) and (min-width:821px){nav ul{gap:18px}nav a{font-size:14.5px}}
/* ===== v2: multipágina ===== */
nav ul{gap:22px}
nav a[aria-current="page"]:not(.btn){color:var(--green);box-shadow:inset 0 -2px 0 var(--green)}
.eyebrow{font-family:"Montserrat",sans-serif;font-weight:700;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--green);display:block;margin-bottom:14px}
.sec-head{display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap;margin-bottom:40px}
.sec-head p{color:var(--muted);max-width:44ch;font-size:18px}
.sec-head h2{max-width:20ch}
.sec-head>div{flex:1 1 520px}.sec-head>p{flex:0 1 420px}
.solve.five{grid-template-columns:repeat(5,minmax(0,1fr))}
@media (max-width:1000px){.solve.five{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.solve.five{grid-template-columns:1fr}}
.white{background:#fff}.mintbg{background:var(--mint)}
section.tight{padding:clamp(56px,7vw,88px) 0}
/* page hero */
.phero{padding:clamp(36px,6vw,72px) 0 0}
.phero-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(28px,5vw,72px);align-items:end}
.phero h1{font-size:clamp(40px,6vw,76px);letter-spacing:-.035em;line-height:1}
.phero .lead{font-size:clamp(17px,1.6vw,21px);color:var(--muted);margin-top:20px;max-width:40ch}
.phero .ph{aspect-ratio:4/3;border-radius:200px 200px 0 0}
.phero .hero-cta{padding-bottom:clamp(28px,4vw,56px)}
.jump{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.jump a{font-size:14px;font-weight:600;text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:7px 14px;background:#fff}
.jump a:hover{border-color:var(--green);color:var(--green)}
/* routes (home) */
.routes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.route{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:26px;overflow:hidden;text-decoration:none;transition:transform .2s,border-color .2s}
.route:hover{transform:translateY(-4px);border-color:var(--green)}
.route .ph{aspect-ratio:16/10}
.route .tx{padding:24px 26px 28px;display:flex;flex-direction:column;gap:10px;flex:1}
.route .n{font-family:"Montserrat",sans-serif;font-weight:800;color:var(--green);font-size:14px;letter-spacing:.12em}
.route h3{font-size:24px}
.route p{color:var(--muted);font-size:16px}
.route ul{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.route li{font-size:13px;background:var(--mint);color:var(--green);font-weight:600;border-radius:999px;padding:4px 10px}
.route .go{margin-top:auto;padding-top:10px;font-family:"Montserrat",sans-serif;font-weight:700;font-size:15px;color:var(--green)}
/* generic cards */
.grid{display:grid;gap:16px}
.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.g4{grid-template-columns:repeat(4,minmax(0,1fr))}.g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px 24px 26px;display:flex;flex-direction:column;gap:8px}
.card.soft{background:var(--mint);border-color:transparent}
.card.dark{background:var(--navy);border-color:var(--navy);color:#fff}
.card.dark p{color:#C6CDE0}
.card h3{font-size:20px}
.card h3 em{font-style:normal;color:var(--green);font-size:.72em;margin-left:4px;font-weight:700}
.card .comp{color:var(--green);font-weight:700;font-size:14.5px}
.card p{color:var(--muted);font-size:15.5px}
.card .k{font-family:"Montserrat",sans-serif;font-weight:800;font-size:30px;color:var(--green);line-height:1}
.card .apps{margin-top:auto;padding-top:6px}
.badge{align-self:flex-start;font-size:12.5px;font-weight:700;border-radius:999px;padding:4px 11px;background:var(--navy);color:#fff}
.badge.g{background:var(--green)}
.sublabel{font-family:"Montserrat",sans-serif;font-weight:700;font-size:15px;color:var(--navy);margin:34px 0 14px;display:flex;align-items:center;gap:12px}
.sublabel::after{content:"";flex:1;height:1px;background:var(--line)}
.sublabel:first-child{margin-top:0}
/* spectrum */
.spec-bar{height:14px;border-radius:999px;background:linear-gradient(90deg,#C9A35F 0%,#7FD1A6 50%,var(--green) 100%);margin:6px 0 10px}
.spec-ends{display:flex;justify-content:space-between;font-family:"Montserrat",sans-serif;font-weight:700;font-size:14px;color:var(--muted)}
.spec{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:22px}
.spec .card h3{font-size:18px}
.spec .card ul{list-style:none;display:flex;flex-direction:column;gap:4px;font-size:15px;color:var(--navy)}
.spec .card li::before{content:"·";color:var(--green);font-weight:800;margin-right:6px}
/* table */
.tbl-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:20px;background:#fff}
.tbl{width:100%;border-collapse:collapse;font-size:15.5px;min-width:640px}
.tbl th{background:var(--navy);color:#fff;text-align:left;font-family:"Montserrat",sans-serif;font-size:14px;padding:14px 18px}
.tbl td{padding:14px 18px;border-top:1px solid var(--line);vertical-align:top;color:var(--muted)}
.tbl td:first-child{color:var(--navy);font-weight:700}
.tbl tr:nth-child(even) td{background:var(--paper)}
/* stats */
.stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.stat{background:var(--navy);color:#fff;border-radius:18px;padding:20px 22px}
.stat b{display:block;font-family:"Montserrat",sans-serif;font-weight:800;font-size:clamp(30px,3.4vw,44px);line-height:1}
.stat span{display:block;color:#C6CDE0;font-size:14.5px;margin-top:6px}
.feature{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:18px;align-items:stretch}
.feature .card{gap:12px}
/* compare (atajo) */
.compare{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.compare .card{padding:30px}
.compare ol{padding-left:22px;display:flex;flex-direction:column;gap:6px;font-size:16.5px}
.compare .card.off{background:var(--sky);border-color:transparent}
.compare .card.off h3,.compare .card.off ol{color:var(--muted)}
.compare .card.on{border:2px solid var(--green)}
.compare .card.on h3{color:var(--green)}
/* lines (marca propia) */
.pline{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(20px,4vw,48px);padding:clamp(28px,4vw,44px) 0;border-top:1px solid var(--line)}
.pline:first-of-type{border-top:0}
.pline .num{font-family:"Montserrat",sans-serif;font-weight:800;font-size:15px;letter-spacing:.14em;color:var(--green)}
.pline h3{font-size:clamp(26px,2.8vw,34px);margin-top:8px}
.pline .desc{color:var(--muted);margin-top:12px;font-size:17px}
.pline .ph{aspect-ratio:4/3;border-radius:22px;margin-top:20px}
.pline .items{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.pline .items .card{padding:18px 20px}
.pline .items h4{font-family:"Montserrat",sans-serif;font-size:17px}
.pline .items p{font-size:15px;color:var(--muted)}
.pline .fmts{margin-top:16px}
.pline .note{margin-top:14px;font-size:14.5px;color:var(--muted);border-left:3px solid var(--green);padding-left:12px}
/* flow */
.flow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;margin-top:8px}
.flow .lane{border-radius:24px;padding:26px;display:flex;flex-direction:column;gap:14px}
.flow .lane.yes{background:var(--mint)}.flow .lane.no{background:#fff;border:1px solid var(--line)}
.flow .lane h3{font-size:20px}
.flow .lane small{font-weight:700;color:var(--green);font-size:14px}
.flow ol{list-style:none;display:flex;gap:10px;flex-wrap:wrap}
.flow ol li{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px;font-weight:600;font-size:15px;display:flex;gap:8px;align-items:center}
.flow .lane.no ol li{background:var(--paper)}
.flow ol li b{width:26px;height:26px;border-radius:50%;background:var(--green);color:#fff;display:grid;place-items:center;font-size:13px}
.flow-q{grid-column:1/-1;text-align:center;font-family:"Montserrat",sans-serif;font-weight:800;font-size:clamp(20px,2.2vw,26px)}
.flow-end{grid-column:1/-1;background:var(--navy);color:#fff;border-radius:999px;text-align:center;padding:16px;font-family:"Montserrat",sans-serif;font-weight:700}
/* numbered steps (text) */
.nsteps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;list-style:none}
.nsteps li{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px}
.nsteps li b{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--navy);color:#fff;font-family:"Montserrat",sans-serif;margin-bottom:14px}
.nsteps h3{font-size:18px}
.nsteps p{color:var(--muted);font-size:15px;margin-top:6px}
/* checklist */
.checks{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.checks li{display:flex;gap:12px;align-items:flex-start;background:#fff;border-radius:16px;padding:16px 18px;border:1px solid var(--line);font-size:15.5px}
.checks li::before{content:"";flex:none;width:22px;height:22px;border-radius:50%;background:var(--green) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5L20 7'/%3E%3C/svg%3E") center/14px no-repeat;margin-top:1px}
/* chips row */
.chips{list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.chips li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 14px;font-weight:600;font-size:14.5px}
/* trust */
.trust{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.trust .card b{font-family:"Montserrat",sans-serif;font-size:19px}
/* cta band */
.cta-band{background:var(--navy);color:#fff;border-radius:32px;padding:clamp(28px,4vw,52px);display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.cta-band h2{color:#fff;font-size:clamp(26px,3.2vw,40px);max-width:22ch}
.cta-band p{color:#C6CDE0;margin-top:10px;max-width:46ch}
.cta-band .btns{display:flex;gap:12px;flex-wrap:wrap}
.cta-band .btn{background:#fff;color:var(--navy);border-color:#fff}
.cta-band .btn:hover{background:var(--green);border-color:var(--green);color:#fff}
.cta-band .btn.line{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
/* seals detail */
.thr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:26px}
.thr div{background:rgba(255,255,255,.08);border-radius:16px;padding:16px 18px}
.thr b{display:block;font-family:"Montserrat",sans-serif;color:#fff;font-size:16px}
.thr span{color:#C6CDE0;font-size:14.5px}
.seal-wide{display:block}
.seal-wide .seal-row{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center}
/* footer v2 */
.foot-links{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:15px;font-weight:600}
.foot .legal{flex-basis:100%;text-align:left}
.foot-links a{text-decoration:none}.foot-links a:hover{color:var(--green)}
/* policy page */
.pol.polpage{display:block;position:static;background:none;padding:0;overflow:visible}
.pol.polpage .pol-in{margin:0 auto}
/* hero teaser band for maquiladores on home */
.maq-band{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(24px,4vw,56px);align-items:center}
.maq-band .ph{aspect-ratio:4/3;border-radius:26px}
@media (max-width:1000px){
 .routes,.g3,.trust,.checks{grid-template-columns:repeat(2,minmax(0,1fr))}
 .g4,.g5,.spec,.nsteps,.thr{grid-template-columns:repeat(2,minmax(0,1fr))}
 .pline{grid-template-columns:1fr}
 .feature{grid-template-columns:1fr}
}
@media (max-width:760px){
 .phero-grid,.compare,.flow,.maq-band{grid-template-columns:1fr}
 .phero .ph{aspect-ratio:16/10;border-radius:120px 120px 0 0}
 .routes,.g2,.g3,.trust,.checks{grid-template-columns:1fr}
 .pline .items{grid-template-columns:1fr}
 .seal-wide .seal-row{grid-template-columns:1fr}
 .nums{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 16px}
}
@media (max-width:560px){
 .g4,.g5,.spec,.nsteps,.thr{grid-template-columns:1fr}
 .stats{grid-template-columns:1fr 1fr}
}
"""

def nav(cur):
    items = [("ing",T("Ingredientes","Ingredients")),("marca",T("Marca propia","Private label")),
             ("des",T("Desarrollo","Development")),("maq",T("Maquiladores","Manufacturers")),("brief","Brief")]
    lis = "".join('<li><a href="{}"{}>{}</a></li>'.format(R(k),' aria-current="page"' if k==cur else "",t) for k,t in items)
    lang = ('<li class="lang" aria-label="Idioma"><b>ES</b><a href="{}" hreflang="en" lang="en">EN</a></li>'.format(other(cur)) if L=="es"
            else '<li class="lang" aria-label="Language"><a href="{}" hreflang="es" lang="es">ES</a><b>EN</b></li>'.format(other(cur)))
    return '''<header>
  <div class="wrap bar">
    <a class="logo" href="{home}" aria-label="{al}">{logo}</a>
    <nav aria-label="{nl}">
      <button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="{ml}"><span></span><span></span><span></span></button>
      <ul id="menu">{lis}{lang}<li><a class="btn" href="#contacto">{cta}</a></li></ul>
    </nav>
  </div>
</header>'''.format(home=R("home"),al=T("Umbral, inicio","Umbral, home"),logo=LOGO,nl=T("Principal","Main"),
        ml=T("Abrir menú","Open menu"),lis=lis,lang=lang,cta=T("Hablemos","Let's talk"))

def contact():
    return '''<section id="contacto" class="contact">
  <div class="wrap contact-grid">
    <div style="padding-bottom:clamp(40px,6vw,80px)">
      <h2>{h}</h2>
      <p class="lead">{p}</p>
      <div class="btns">
        <a class="btn" href="{bf}">{bft}</a>
        <a class="btn line" href="{wa}" target="_blank" rel="noopener"><svg><use href="#wa-ic"/></svg>WhatsApp</a>
        <a class="btn line" href="mailto:ventas@grupoumbral.co?subject={subj}">ventas@grupoumbral.co</a>
      </div>
      <ul class="cinfo"><li><span>{c}</span><a href="mailto:ventas@grupoumbral.co">ventas@grupoumbral.co</a></li><li><span>WhatsApp</span><a href="https://wa.me/573006133231" target="_blank" rel="noopener">+57 300 613 3231</a></li><li><span>{city}</span><a href="https://maps.google.com/?q=Medell%C3%ADn" target="_blank" rel="noopener">Medellín, Colombia</a></li></ul>
    </div>
    <div><div class="ph">{img}</div></div>
  </div>
  <div class="threshold" aria-hidden="true"></div>
</section>'''.format(h=T("¿Qué producto quiere lanzar?","What product do you want to launch?"),
        p=T("30 minutos para saber si hay camino. Usted nos cuenta, nosotros proponemos con números.","30 minutes to know if there is a way. You tell us, we propose with numbers."),
        bf=R("brief"),bft=T("Diligenciar el brief","Fill in the brief"),wa=WA(),subj=T("Quiero%20hablar%20sobre%20un%20producto","I%27d%20like%20to%20talk%20about%20a%20product"),
        c=T("Correo","Email"),city=T("Ciudad","City"),img=img(P["reunion"],800,800,T("Reunión de trabajo con un cliente","Working meeting with a client")))

def footer(cur):
    links = [("ing",T("Ingredientes","Ingredients")),("marca",T("Marca propia","Private label")),("des",T("Desarrollo","Development")),
             ("maq",T("Maquiladores","Manufacturers")),("brief",T("Brief de proyecto","Project brief")),("pol",T("Política de datos","Privacy policy"))]
    fl = "".join('<a href="{}">{}</a>'.format(R(k),t) for k,t in links)
    fl += '<a href="{}" hreflang="{l}" lang="{l}">{t}</a>'.format(other(cur),l="en" if L=="es" else "es",t="English" if L=="es" else "Español")
    return '''<footer>
  <div class="wrap foot">
    <a class="logo" href="{home}" aria-label="Umbral">{logo}</a>
    <nav class="foot-links" aria-label="{fl_l}">{fl}</nav>
    <p class="legal"><b style="color:#15784A">{fr}</b><br>Grupo Umbral S.A.S. · {nit} 902.114.681-8 · Medellín, Colombia<br><a href="tel:+573006133231">+57 300 613 3231</a> · <a href="mailto:ventas@grupoumbral.co">ventas@grupoumbral.co</a></p>
  </div>
</footer>
<a class="wa" href="{wa}" target="_blank" rel="noopener" aria-label="{wal}"><svg><use href="#wa-ic"/></svg></a>'''.format(
        home=R("home"),logo=LOGO,fl_l=T("Mapa del sitio","Site map"),fl=fl,fr=T("Innovación que alimenta.","Innovation that nourishes."),
        nit=T("NIT","Tax ID (NIT)"),wa=WA(),wal=T("Escribir por WhatsApp","Message us on WhatsApp"))

JS = r"""<script>
(function(){
  var h=document.querySelector('header'),b=document.querySelector('.menu-btn'),m=document.getElementById('menu');
  function s(){h.classList.toggle('scrolled',scrollY>8)}addEventListener('scroll',s,{passive:true});s();
  b.onclick=function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)};
  m.onclick=function(e){if(e.target.closest('a')){m.classList.remove('open');b.setAttribute('aria-expanded','false')}};
  var f=document.querySelector('.maq-form');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();var m=f.querySelector('.fmsg');
    if(!f.querySelector('input[name=__CHK__]:checked')){m.className='fmsg is-err';m.textContent='__E1__';return}
    var b=f.querySelector('button');b.disabled=true;
    fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
    .then(function(r){if(!r.ok)throw 0;f.reset();m.className='fmsg is-ok';m.textContent='__OK__'})
    .catch(function(){m.className='fmsg is-err';m.textContent='__E2__'})
    .finally(function(){b.disabled=false});
  })}
  document.querySelectorAll('.ph img').forEach(function(i){i.addEventListener('error',function(){i.style.visibility='hidden'})});
})();
</script>"""

def page(key, title, desc, body):
    canon = "https://www.grupoumbral.co" + R(key)
    alt_es = "https://www.grupoumbral.co" + ROUTE["es"][key]; alt_en = "https://www.grupoumbral.co" + ROUTE["en"][key]
    og = "og-umbral.png" if L=="es" else "og-umbral-en.png"
    ld = {"@context":"https://schema.org","@type":"Organization","name":"Umbral","legalName":"Grupo Umbral S.A.S.","url":"https://www.grupoumbral.co/",
          "email":"ventas@grupoumbral.co","telephone":"+57 300 613 3231","slogan":T("Innovación que alimenta","Innovation that nourishes"),
          "address":{"@type":"PostalAddress","addressLocality":"Envigado","addressRegion":"Antioquia","addressCountry":"CO"}}
    js = (JS.replace("__CHK__", T("fabrica","products"))
            .replace("__E1__", T("Marque al menos un tipo de producto que fabrica.","Please select at least one product type you manufacture."))
            .replace("__OK__", T("Recibimos la inscripción de su planta. Le escribiremos cuando tengamos un proyecto para usted.","We have received your plant registration. We will reach out when we have a project for you."))
            .replace("__E2__", T("No se pudo enviar. Escríbanos a ventas@grupoumbral.co o por WhatsApp al +57 300 613 3231.","Your registration could not be sent. Please email ventas@grupoumbral.co or WhatsApp +57 300 613 3231.")))
    full_title = title if key=="home" else "{} · Umbral".format(title)
    return '''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#0B2152">
<link rel="canonical" href="{canon}"><link rel="alternate" hreflang="es" href="{aes}"><link rel="alternate" hreflang="en" href="{aen}"><link rel="alternate" hreflang="x-default" href="{aes}">
<meta property="og:type" content="website"><meta property="og:locale" content="{loc}"><meta property="og:site_name" content="Umbral">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="https://www.grupoumbral.co/{og}"><meta property="og:image:secure_url" content="https://www.grupoumbral.co/{og}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Umbral · {fr}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://www.grupoumbral.co/{og}">
{fav}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,400..800&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>{css}{new}</style>
</head>
<body>
<a class="skip" href="#contenido">{skip}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><path id="wm" d="{wm}"/>{waic}</defs></svg>
{nav}
<main id="contenido">
{body}
{contact}
</main>
{footer}
{js}
</body>
</html>
'''.format(lang=T("es-CO","en"),t=H.escape(full_title),d=H.escape(desc),canon=canon,aes=alt_es,aen=alt_en,loc=T("es_CO","en_US"),og=og,
           fr=T("Innovación que alimenta","Innovation that nourishes"),fav=A["favicon"],ld=json.dumps(ld,ensure_ascii=False),
           css=A["css"],new=NEWCSS,skip=T("Ir al contenido","Skip to content"),wm=A["wm"],waic=A["waic"],nav=nav(key),body=body,
           contact=contact() if key!="pol" else "",footer=footer(key),js=js)

# ---------- piezas comunes ----------
def phero(eyebrow, h1, lead, photo, alt, ctas="", jump=None):
    j = ""
    if jump:
        j = '<div class="jump">' + "".join('<a href="#{}">{}</a>'.format(a,t) for a,t in jump) + "</div>"
    return '''<div class="phero"><div class="wrap phero-grid"><div><span class="eyebrow">{e}</span><h1>{h}</h1><p class="lead">{l}</p>{j}<div class="hero-cta">{c}</div></div>
<div class="ph">{im}</div></div><div class="threshold" aria-hidden="true"></div></div>'''.format(e=eyebrow,h=h1,l=lead,j=j,c=ctas,im=img(photo,1000,760,alt,lazy=False))

def btn(href, t, line=False): return '<a class="btn{}" href="{}">{}</a>'.format(" line" if line else "", href, t)

def card(title, comp="", text="", apps=None, cls="", em="", badge="", k=""):
    a = ""
    if apps: a = '<ul class="apps">' + "".join("<li>{}</li>".format(x) for x in apps) + "</ul>"
    return '<div class="card {}">{}{}<h3>{}{}</h3>{}{}{}</div>'.format(cls,
        '<span class="badge g">{}</span>'.format(badge) if badge else "",
        '<span class="k">{}</span>'.format(k) if k else "",
        title, "<em>{}</em>".format(em) if em else "",
        '<p class="comp">{}</p>'.format(comp) if comp else "", "<p>{}</p>".format(text) if text else "", a)

def fmts(items):
    return '<div class="fmts">' + "".join("<span><b>{}</b>{}</span>".format(a,b) for a,b in items) + "</div>"

def cta_band(h, p, buttons):
    return '<div class="cta-band"><div><h2>{}</h2><p>{}</p></div><div class="btns">{}</div></div>'.format(h,p,buttons)

def seal_band():
    return '''<div class="seal-band seal-wide"><div class="seal-row">
  <div class="seals" aria-hidden="true">
    <div class="oct gone"><svg viewBox="0 0 100 100"><polygon points="30,2 70,2 98,30 98,70 70,98 30,98 2,70 2,30" fill="#000" stroke="#fff" stroke-width="3"/><text x="50" y="44" text-anchor="middle" fill="#fff" font-family="Arial,sans-serif" font-weight="800" font-size="15">{a}</text><text x="50" y="63" text-anchor="middle" fill="#fff" font-family="Arial,sans-serif" font-weight="800" font-size="12">{b}</text></svg></div>
    <svg class="arrow" viewBox="0 0 48 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h42"/><path d="m34 3 10 9-10 9"/></svg>
    <div class="ok">{ok}</div>
  </div>
  <div><h3>{h}</h3><p>{p}</p></div></div>
  <div class="thr">
    <div><b>{t1}</b><span>{d1}</span></div><div><b>{t2}</b><span>{d2}</span></div><div><b>{t3}</b><span>{d3}</span></div><div><b>{t4}</b><span>{d4}</span></div>
  </div></div>'''.format(a=T("ALTO EN","HIGH IN"),b=T("AZÚCARES","SUGARS"),ok=T("Sin<br>sellos","No<br>labels"),
        h=T("Los sellos se calculan desde la primera prueba.","Warning labels are calculated from the very first trial."),
        p=T("Usamos la metodología de la Resolución 810 de 2021, modificada por la 2492 de 2022, antes de diseñar el empaque. También trabajamos con los sistemas de rotulado frontal de México, Chile, Perú y Ecuador.",
            "We apply Colombia's Resolution 810 of 2021, as amended by Resolution 2492 of 2022, before the package is designed. We also work with the front-of-pack systems of Mexico, Chile, Peru and Ecuador."),
        t1=T("Azúcares libres","Free sugars"),d1=T("10 % o más de las calorías totales","10% or more of total calories"),
        t2=T("Grasas saturadas","Saturated fat"),d2=T("10 % o más de las calorías totales","10% or more of total calories"),
        t3=T("Grasas trans","Trans fat"),d3=T("1 % o más de las calorías totales","1% or more of total calories"),
        t4=T("Sodio","Sodium"),d4=T("1 mg o más por kcal, o 300 mg o más por 100 g","1 mg or more per kcal, or 300 mg or more per 100 g"))

ICON = {
 "sweet":'<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/>',
 "tex":'<path d="M3 12c3-4 6-4 9 0s6 4 9 0"/><path d="M3 18c3-4 6-4 9 0s6 4 9 0"/><path d="M3 6c3-4 6-4 9 0s6 4 9 0"/>',
 "flavor":'<path d="M12 2a5 5 0 0 1 5 5c0 4-5 9-5 9s-5-5-5-9a5 5 0 0 1 5-5Z"/><circle cx="12" cy="7" r="1.6"/><path d="M8 22h8"/>',
 "nutri":'<path d="M11 20A7 7 0 0 1 4 13c0-5 6-9 16-10-1 10-5 16-10 16"/><path d="M4 21c2-4 5-7 9-9"/>',
 "salt":'<path d="M12 2v6"/><path d="M8 4h8"/><path d="M6 10h12l-1.5 11h-9z"/>',
}
def tile(ic, h, p):
    return '<div class="tile"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{}</svg></div><h3>{}</h3><p>{}</p></div>'.format(ICON[ic],h,p)

def frentes():
    return "".join([
      tile("sweet",T("Edulcoración","Sweetness"),T("Menos azúcar, mismo dulzor. Del reemplazo parcial al total.","Less sugar, same sweetness. From partial to full replacement.")),
      tile("tex",T("Textura y cuerpo","Texture and body"),T("Recuperamos lo que se pierde al quitar el azúcar: volumen, humedad, crocancia.","We restore what is lost when sugar comes out: bulk, moisture, crunch.")),
      tile("flavor",T("Sabor","Flavor"),T("Enmascaramos regustos y potenciamos el perfil que su cliente ya conoce.","We mask off-notes and boost the profile your customers already know.")),
      tile("nutri",T("Nutrición","Nutrition"),T("Proteína y fibra para declarar más y sellar menos.","Protein and fiber to claim more and label less.")),
      tile("salt",T("Menos sodio","Less sodium"),T("Sustitutos de sal y estrategias por etapas, sin perder lo salado.","Salt substitutes and step-by-step strategies, without losing saltiness.")),
    ])

def spectrum():
    return '''<div class="spec-ends"><span>{a}</span><span>{b}</span><span>{c}</span></div><div class="spec-bar" aria-hidden="true"></div>
<div class="spec">
 <div class="card"><h3>{h1}</h3><ul><li>{i11}</li><li>{i12}</li></ul></div>
 <div class="card soft"><h3>{h2}</h3><ul><li>{i21}</li><li>{i22}</li></ul></div>
 <div class="card"><h3>{h3}</h3><ul><li>{i31}</li><li>{i32}</li><li>{i33}</li></ul></div>
 <div class="card dark"><h3>{h4}</h3><ul style="color:#fff"><li>Stevia Reb A · Reb M</li><li>Monk fruit</li><li>{i43}</li><li>{i44}</li></ul></div>
</div>'''.format(a=T("Con azúcar","With sugar"),b=T("Menos azúcar","Less sugar"),c=T("Sin azúcar añadido","No added sugar"),
        h1=T("Azúcares","Sugars"),i11=T("Azúcar blanca","White sugar"),i12=T("Azúcar pulverizada","Powdered sugar"),
        h2=T("Reducción parcial","Partial reduction"),i21=T("Azúcar + SweetBlend™","Sugar + SweetBlend™"),i22=T("Reemplazo del 30 al 50 %","30 to 50% replacement"),
        h3=T("Polioles y azúcares raros","Polyols and rare sugars"),i31=T("Maltitol, eritritol, isomalt, sorbitol","Maltitol, erythritol, isomalt, sorbitol"),
        i32=T("Alulosa","Allulose"),i33=T("Tagatosa","Tagatose"),
        h4=T("Alta intensidad","High intensity"),i43=T("Sucralosa","Sucralose"),i44=T("Taumatina","Thaumatin"))

# ================= PÁGINAS =================
def home():
    routes = [
      (P["sb"],"01",T("Ingredientes","Ingredients"),
       T("Especialidades propias SweetBlend™ y materias primas para edulcorar, dar textura, nutrir y bajar el sodio. Con ficha técnica y certificado por lote.",
         "Our own SweetBlend™ specialties and raw materials to sweeten, add texture, nourish and lower sodium. With data sheet and certificate per lot."),
       [T("5 especialidades","5 specialties"),T("15 edulcorantes","15 sweeteners"),T("Fibra y proteína","Fiber and protein"),T("Coberturas","Coatings")],R("ing"),T("Ver ingredientes","See ingredients")),
      (P["barras"],"02",T("Productos listos para su marca","Ready for your brand"),
       T("Fórmulas probadas en planta. Usted elige el producto, pone su marca y llega al primer lote en semanas, no en meses.",
         "Plant-proven formulas. You choose the product, add your brand and reach your first batch in weeks, not months."),
       [T("Gomitas","Gummies"),T("Barras","Bars"),T("Polvos","Powders"),T("Líquidos","Liquids"),T("Chocolatería","Chocolate")],R("marca"),T("Ver el catálogo","See the catalog")),
      (P["pipeta"],"03",T("Desarrollo a la medida","Custom development"),
       T("Somos su departamento de desarrollo: fórmula, costo, norma y escalado, hasta el primer lote en su planta o en la que administramos.",
         "We are your development department: formula, cost, compliance and scale-up, up to the first batch in your plant or one we manage."),
       ["Sprint",T("Desarrollo completo","Full development"),T("Maquila","Contract manufacturing")],R("des"),T("Cómo trabajamos","How we work")),
    ]
    rh = "".join('''<a class="route" href="{}"><div class="ph">{}</div><div class="tx"><span class="n">{}</span><h3>{}</h3><p>{}</p><ul>{}</ul><span class="go">{} →</span></div></a>'''.format(
        href, img(pid,800,500), n, h, p, "".join("<li>{}</li>".format(x) for x in tags), go) for pid,n,h,p,tags,href,go in routes)
    steps = [(P["pipeta"],T("Formulamos","We formulate"),T("En laboratorio, hasta que sabe como debe.","In the lab, until it tastes the way it should."),T("Científica formulando con pipeta en laboratorio","Scientist formulating with a pipette in the lab")),
             (P["gondola"],T("Validamos la norma","We check compliance"),T("Sellos, rotulado y declaraciones.","Warning labels, labeling and claims."),T("Góndola de supermercado con productos empacados","Supermarket shelf with packaged products")),
             (P["polvo"],T("Costeamos y abastecemos","We cost and supply"),T("Costo por kilo y el ingrediente a tiempo.","Cost per kilo, and the ingredient on time."),T("Materia prima en polvo pesada con una pala","Powdered raw material weighed with a scoop")),
             (P["operario"],T("Producimos","We produce"),T("En su planta o en una que administramos.","In your plant or one we manage."),T("Operario llenando bandejas en la línea de producción","Operator filling trays on the production line"))]
    st = "".join('<li class="step"><div class="ph">{}<span class="num">{}</span></div><h3>{}</h3><p>{}</p></li>'.format(img(pid,600,800,alt),i+1,h,p) for i,(pid,h,p,alt) in enumerate(steps))
    cats = A["cats_html"]
    if L=="en":
        for a,b in [("Para toda la industria.","For the whole industry."),("<span>Panadería</span>","<span>Bakery</span>"),("<span>Chocolatería</span>","<span>Chocolate</span>"),
                    ("<span>Confitería y gomas</span>","<span>Confectionery and gummies</span>"),("<span>Bebidas</span>","<span>Beverages</span>"),
                    ("<span>Lácteos y postres</span>","<span>Dairy and desserts</span>"),("<span>Snacks y barras</span>","<span>Snacks and bars</span>")]:
            cats = cats.replace(a,b)
    cats = cats.replace("Para toda la industria.","Ocho categorías, ninguna fórmula copiada.").replace("For the whole industry.","Eight categories, no copied formulas.")
    body = '''
<div class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1>{h1}</h1>
      <p>{hp}</p>
      <div class="hero-cta">{c1}{c2}</div>
    </div>
    <div class="u" aria-hidden="true">
      <div class="ph">{i1}<span class="chip">{ch1}</span></div>
      <div class="ph">{i2}<span class="chip">{ch2}</span></div>
    </div>
  </div>
  <div class="threshold top" aria-hidden="true"></div>
</div>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e1}</span><h2>{rt}</h2></div><p>{rp}</p></div>
    <div class="routes">{rh}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="nums">
      <div class="num-card"><b>20+</b><span>{n1}</span></div>
      <div class="num-card g"><b>8</b><span>{n2}</span></div>
      <div class="num-card"><b>5</b><span>{n3}</span></div>
      <div class="num-card g"><b>1</b><span>{n4}</span></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e5}</span><h2>{tr_h}</h2></div><p>{tr_p}</p></div>
    <div class="trust">
      <div class="card soft"><b>{t1}</b><p>{t1p}</p></div>
      <div class="card soft"><b>{t2}</b><p>{t2p}</p></div>
      <div class="card soft"><b>{t3}</b><p>{t3p}</p></div>
    </div>
    <p class="sublabel" style="margin-top:34px">{sect}</p>
    <ul class="chips">{chips}</ul>
  </div>
</section>

<section class="maq" id="{mid}">
  <div class="wrap maq-band">
    <div><span class="eyebrow">{e6}</span><h2>{mq_h}</h2><p class="maq-lead">{mq_p}</p><div class="hero-cta" style="padding-bottom:0">{mq_b}</div></div>
    <div class="ph">{pl}</div>
  </div>
</section>
'''.format(h1=T("De la idea al primer lote.","From idea to first batch."),
        hp=T("Ingredientes, productos listos para su marca y desarrollo de producto para la industria de alimentos.","Ingredients, ready-for-your-brand products and product development for the food industry."),
        c1=btn(R("brief"),T("Cuéntenos su producto","Tell us about your product")),c2=btn(R("ing"),T("Ver el portafolio","See the portfolio"),True),
        i1=img(P["snacks"],700,1000,lazy=False),i2=img(P["choco"],700,1000,lazy=False),ch1=T("En góndola","On the shelf"),ch2=T("Primer lote","First batch"),
        e1=T("Qué hacemos","What we do"),rt=T("Tres formas de llegar al mercado.","Three ways to reach the market."),
        rp=T("Compre el ingrediente, lance un producto que ya existe con su marca o desarrolle uno nuevo con nosotros.","Buy the ingredient, launch an existing product under your brand, or develop a new one with us."),
        rh=rh,e2=T("Qué resolvemos","What we solve"),st_h=T("Cinco frentes dentro de su producto.","Five fronts inside your product."),
        st_p=T("Diseñamos el sistema completo o le suministramos cada ingrediente.","We design the whole system or supply each ingredient."),
        fr=frentes(),seal=seal_band(),e3=T("Edulcoración","Sweetness"),sp_h=T("Toda la paleta del dulzor.","The full sweetness palette."),
        sp_p=T("Del azúcar al reemplazo total, con la herramienta que su producto, su costo y su consumidor necesitan.","From sugar to full replacement, with the tool your product, your cost and your consumer need."),
        spec=spectrum(),bt_ing=btn(R("ing")+"#edulcoracion",T("Ver edulcorantes y presentaciones","See sweeteners and pack sizes"),True),
        e4=T("Cómo lo hacemos","How we do it"),pr_h=T("Así llegamos al primer lote.","How we get to the first batch."),st=st,
        n1=T("años poniendo producto en planta","years putting products into production"),n2=T("categorías de alimentos","food categories"),
        n3=T("especialidades propias SweetBlend™","own SweetBlend™ specialties"),n4=T("solo responsable: fórmula, norma, costo e ingrediente","single point of accountability: formula, compliance, cost and ingredient"),
        e5=T("Ya confían en nosotros","They already trust us"),tr_h=T("No empezamos de cero.","We are not starting from scratch."),
        tr_p=T("Los nombres de nuestros clientes son confidenciales; las referencias se comparten con su autorización.","Client names are confidential; references are shared with their permission."),
        t1=T("Contratos de suministro en curso","Supply contracts underway"),t1p=T("Especialidades y materias primas despachadas con ficha técnica y COA por lote.","Specialties and raw materials shipped with data sheet and CoA per lot."),
        t2=T("Desarrollos en marcha","Developments in progress"),t2p=T("Reformulaciones y productos nuevos en distintas categorías.","Reformulations and new products across several categories."),
        t3=T("Alianzas de fabricación con contrato","Contracted manufacturing partners"),t3p=T("Plantas aliadas para producir con calidad controlada.","Partner plants that produce under controlled quality."),
        sect=T("Sectores que atendemos","Sectors we serve"),
        chips="".join("<li>{}</li>".format(x) for x in [T("Molinería y repostería","Milling and pastry"),T("Chocolatería","Chocolate"),T("Snacks y barras","Snacks and bars"),T("Cereales","Cereals"),T("Bebidas","Beverages"),T("Café funcional","Functional coffee"),T("Comercializadores de ingredientes","Ingredient distributors")]),
        cats=cats,lab=img(P["lab"],1000,800,T("Ingeniero en laboratorio de desarrollo de alimentos","Engineer in a food development lab")),
        q=T("«Un producto no está listo cuando sale bien en el laboratorio. Está listo cuando sale bien en la línea.»","“A product isn't ready when it works in the lab. It's ready when it works on the line.”"),
        qw=T("Gerente de Umbral · más de 20 años en la industria de alimentos","CEO of Umbral · 20+ years in the food industry"),
        e6=T("Maquiladores","Manufacturers"),mq_h=T("¿Tiene una planta? Fabrique con Umbral.","Have a plant? Manufacture with Umbral."),
        mq_p=T("Llevamos a su planta clientes con la fórmula lista y el volumen. Usted produce; nosotros coordinamos el cliente, los insumos y la calidad.","We bring clients with a finished formula and volume to your plant. You produce; we coordinate the client, the inputs and quality."),
        mid=T("maquiladores","manufacturers"),mq_b=btn(R("maq"),T("Inscribir mi planta","Register my plant")),pl=img(P["planta"],900,700,T("Planta de producción de alimentos","Food production plant")))
    return page("home", T("Umbral · De la idea al primer lote","Umbral · From idea to first batch"),
        T("Ingredientes, productos listos para su marca y desarrollo de producto para la industria de alimentos. Edulcoración, textura, nutrición y reducción de sodio, de la idea al primer lote.",
          "Ingredients, ready-for-your-brand products and product development for the food industry. Sweetness, texture, nutrition and sodium reduction, from idea to first batch."), body)

def ingredientes():
    sb = [("ALMONK",T("Alulosa · monk fruit","Allulose · monk fruit"),"1:1",T("Reemplaza el azúcar 1:1 en peso; dora y carameliza en el horneo como el azúcar.","Replaces sugar 1:1 by weight; browns and caramelizes in baking like sugar."),
           [T("Cereales y granolas","Cereals and granolas"),T("Barras","Bars"),T("Lácteos","Dairy"),T("Glaseados","Glazes"),T("Panadería","Bakery")]),
          ("REPSTEVIA",T("Maltitol · fibra · stevia","Maltitol · fiber · stevia"),"1:1",T("Sustitución 1:1 del azúcar en repostería, panadería y galletería, sin recalcular toda la fórmula.","1:1 sugar replacement in pastry, bakery and cookies, without reworking the whole formula."),
           [T("Tortas y ponqués","Cakes"),T("Galletas","Cookies"),T("Rellenos y cremas","Fillings and creams"),T("Premezclas","Premixes")]),
          ("HIVIA 150",T("Reb M · taumatina","Reb M · thaumatin"),"150×",T("150 veces el dulzor del azúcar, con un perfil limpio y redondo para bebidas.","150 times the sweetness of sugar, with a clean, rounded profile for beverages."),
           [T("Café","Coffee"),T("Bebidas","Beverages"),T("Tés e infusiones","Teas and infusions"),T("Concentrados","Concentrates")]),
          ("SORVIA",T("Sorbitol · polidextrosa · stevia","Sorbitol · polydextrose · stevia"),T("Cuerpo","Body"),T("Aporta cuerpo y retiene la humedad en mezclas en polvo y horneados blandos.","Adds body and retains moisture in powder mixes and soft baked goods."),
           [T("Mezclas en polvo","Powder mixes"),T("Horneados blandos","Soft baked goods"),T("Confitería blanda","Soft confectionery"),T("Rellenos","Fillings")]),
          ("ISOCAO",T("Eritritol · isomalt · stevia · taumatina","Erythritol · isomalt · stevia · thaumatin"),T("Sin efecto frío","No cooling"),T("Para chocolatería y coberturas: el isomalt reduce el efecto refrescante del eritritol.","For chocolate and coatings: isomalt reduces erythritol's cooling effect."),
           [T("Tabletas","Bars"),T("Coberturas","Coatings"),T("Grageas","Dragées"),T("Bombonería","Pralines")])]
    sbh = "".join(card('{} <em>SweetBlend™</em>'.format(n),c,t,apps,badge=b) for n,c,b,t,apps in sb)
    sbh += card(T("A la medida","Custom"),"",T("Diseñamos su propio sistema de dulzor para su matriz, su costo y su meta de sellos. La fórmula sigue siendo de Umbral; usted recibe el blend listo para pesar.","We design your own sweetness system for your matrix, your cost and your labeling target. The formula stays with Umbral; you receive the blend ready to weigh."),cls="dark")
    az = [(T("Azúcar blanca","White sugar"),T("De ingenio colombiano","From Colombian mills"),T("La base para la reducción parcial con SweetBlend™.","The base for partial reduction with SweetBlend™.")),
          (T("Azúcar pulverizada","Powdered sugar"),T("De ingenio colombiano","From Colombian mills"),T("Glaseados, rellenos, coberturas y confitería.","Glazes, fillings, coatings and confectionery.")),
          (T("Alulosa cristal","Crystalline allulose"),T("Azúcar raro","Rare sugar"),T("Dulzor y volumen cercanos al azúcar; dora y carameliza.","Sweetness and bulk close to sugar; browns and caramelizes.")),
          (T("Tagatosa","Tagatose"),T("Azúcar raro","Rare sugar"),T("Cuerpo similar al azúcar; realza notas lácteas y de chocolate.","Sugar-like body; enhances dairy and chocolate notes."))]
    azh = "".join(card(a,b,c,cls="soft" if i>1 else "") for i,(a,b,c) in enumerate(az))
    po = [(T("Maltitol polvo","Maltitol powder"),"INS 965(i)",T("El poliol más parecido al azúcar en horneo y chocolate.","The polyol closest to sugar in baking and chocolate.")),
          (T("Maltitol jarabe","Maltitol syrup"),"INS 965(ii)",T("Ligante y humectante para barras. En caneca y tambor.","Binder and humectant for bars. In pails and drums.")),
          (T("Eritritol","Erythritol"),"INS 968",T("Cristalino; ideal con stevia o monk fruit.","Crystalline; ideal with stevia or monk fruit.")),
          ("Isomalt","INS 953",T("Baja higroscopicidad: caramelo duro, grageas y coberturas.","Low hygroscopicity: hard candy, dragées and coatings.")),
          (T("Sorbitol polvo","Sorbitol powder"),"INS 420(i)",T("Humectante para confitería y horneados blandos.","Humectant for confectionery and soft baked goods."))]
    poh = "".join(card(a,b,c) for a,b,c in po)
    ai = [("Stevia Reb A 97 %",T("Dulzor limpio, con bajo amargor residual","Clean sweetness with low residual bitterness"),T("Bebidas, lácteos, endulzantes de mesa","Beverages, dairy, tabletop sweeteners")),
          ("Stevia Reb M 95 %",T("El perfil de stevia más cercano al azúcar","The stevia profile closest to sugar"),T("Bebidas y lácteos premium, chocolate","Premium beverages and dairy, chocolate")),
          (T("Monk fruit · mogrósido V 50 %","Monk fruit · mogroside V 50%"),T("Dulzor redondo, sinérgico con alulosa y eritritol","Rounded sweetness, synergistic with allulose and erythritol"),T("Bebidas, cereales, endulzantes 1:1","Beverages, cereals, 1:1 sweeteners")),
          (T("Monk fruit · mogrósido V 25 %","Monk fruit · mogroside V 25%"),T("La misma fruta, en menor concentración y costo","The same fruit, at lower concentration and cost"),T("Fórmulas sensibles al costo","Cost-sensitive formulas")),
          (T("Sucralosa · INS 955","Sucralose · INS 955"),T("Alta potencia y estabilidad al calor y al pH ácido","High potency, stable to heat and acid pH"),T("Bebidas, panadería, lácteos, salsas","Beverages, bakery, dairy, sauces")),
          (T("Taumatina","Thaumatin"),T("Enmascara amargor y prolonga el dulzor","Masks bitterness and extends sweetness"),T("Sistemas con stevia, bebidas, chocolate","Stevia systems, beverages, chocolate"))]
    aih = "".join("<tr><td>{}</td><td>{}</td><td>{}</td></tr>".format(a,b,c) for a,b,c in ai)
    fi = [(T("Polidextrosa","Polydextrose"),T("Fibra soluble · INS 1200","Soluble fiber · INS 1200"),T("Repone los sólidos y el cuerpo que se pierden al retirar el azúcar.","Restores the solids and body lost when sugar is removed.")),
          (T("Inulina","Inulin"),T("Fibra soluble de achicoria","Soluble chicory fiber"),T("Aporta fibra y cuerpo; reemplaza parte del azúcar y de la grasa.","Adds fiber and body; replaces part of the sugar and fat.")),
          (T("Dextrina resistente","Resistant dextrin"),T("Fibra soluble","Soluble fiber"),T("Enriquece en fibra sin cambiar sabor, color ni viscosidad.","Boosts fiber without changing taste, color or viscosity.")),
          (T("Maltodextrina","Maltodextrin"),T("Por grado de dextrosa equivalente","By dextrose-equivalent grade"),T("Sólidos, cuerpo y vehículo para mezclas en polvo.","Solids, body and carrier for powder mixes.")),
          (T("Fosfato tricálcico","Tricalcium phosphate"),T("Antiaglomerante · INS 341(iii)","Anti-caking agent · INS 341(iii)"),T("Mantiene los polvos sueltos y aporta calcio.","Keeps powders free-flowing and adds calcium.")),
          (T("Cloruro de potasio","Potassium chloride"),T("Sustituto de sal","Salt substitute"),T("Sustitución parcial de la sal para bajar el sodio.","Partial salt replacement to lower sodium."))]
    fih = "".join(card(a,b,c) for a,b,c in fi)
    pres = [(T("Especialidades SweetBlend™","SweetBlend™ specialties"),[("1 kg",T("Bolsa","Bag")),("10 kg",T("Bolsa","Bag")),("25 kg",T("Saco","Sack"))]),
            (T("Edulcorantes de alta intensidad","High-intensity sweeteners"),[("100 g",T("Frasco","Jar")),("500 g",T("Frasco","Jar"))]),
            (T("Materias primas","Raw materials"),[("1 kg",T("Bolsa","Bag")),("10 kg",T("Bolsa","Bag")),("20–25 kg",T("Empaque de fábrica","Factory pack"))]),
            (T("Proteína WPC 80","WPC 80 protein"),[("1 kg",T("Bolsa","Bag")),("10 kg",T("Bolsa","Bag")),("20 kg",T("Empaque original","Original pack"))]),
            (T("Maltitol jarabe","Maltitol syrup"),[(T("Caneca","Pail"),""),(T("Tambor","Drum"),"")]),
            (T("Azúcares","Sugars"),[(T("Industrial","Industrial"),T("Empaque del ingenio","Mill packaging"))]),
            (T("Cobertura de chocolate","Chocolate coating"),[("2 kg",T("Bolsa · caja de 4","Bag · case of 4"))])]
    presh = "".join("<tr><td>{}</td><td>{}</td></tr>".format(a,fmts(b)) for a,b in pres)
    body = phero(T("Ingredientes","Ingredients"),T("Ingredientes con respaldo técnico.","Ingredients with technical backing."),
        T("Especialidades propias SweetBlend™ y materias primas para edulcorar, dar textura, nutrir y bajar el sodio. Cada kilo llega con ficha técnica, certificado de análisis por lote y cálculo de sellos.",
          "Our own SweetBlend™ specialties and raw materials to sweeten, add texture, nourish and lower sodium. Every kilo ships with a data sheet, a certificate of analysis per lot and a warning-label calculation."),
        P["sb"],T("Ingredientes en polvo para la industria de alimentos","Powdered ingredients for the food industry"),
        btn("#contacto",T("Pedir una muestra técnica","Request a technical sample"))+btn("#presentaciones",T("Presentaciones","Pack sizes"),True),
        [("sweetblend","SweetBlend™"),("edulcoracion",T("Edulcoración","Sweeteners")),("alta-intensidad",T("Alta intensidad","High intensity")),
         ("fibra",T("Fibra, textura y sodio","Fiber, texture and sodium")),("proteina",T("Proteína","Protein")),("coberturas",T("Coberturas","Coatings")),("presentaciones",T("Presentaciones","Pack sizes"))])
    body += '''
<section class="tight">
  <div class="wrap">
    <div class="grid g4">
      {c1}{c2}{c3}{c4}
    </div>
  </div>
</section>

<section id="sweetblend" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{sb_e}</span><h2>{sb_h}</h2></div><p>{sb_p}</p></div>
    <div class="grid g3">{sbh}</div>
  </div>
</section>

<section id="edulcoracion">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{ed_e}</span><h2>{ed_h}</h2></div><p>{ed_p}</p></div>
    {spec}
    <p class="sublabel" style="margin-top:44px">{az_l}</p>
    <div class="grid g4">{azh}</div>
    <p class="sublabel">{po_l}</p>
    <div class="grid g5">{poh}</div>
  </div>
</section>

<section id="alta-intensidad" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{ai_e}</span><h2>{ai_h}</h2></div><p>{ai_p}</p></div>
    <div class="tbl-wrap"><table class="tbl"><thead><tr><th>{th1}</th><th>{th2}</th><th>{th3}</th></tr></thead><tbody>{aih}</tbody></table></div>
  </div>
</section>

<section id="fibra">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{fi_e}</span><h2>{fi_h}</h2></div><p>{fi_p}</p></div>
    <div class="grid g3">{fih}</div>
  </div>
</section>

<section id="proteina" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{pr_e}</span><h2>{pr_h}</h2></div><p>{pr_p}</p></div>
    <div class="feature">
      <div class="card"><span class="badge g">{pr_b}</span><h3>{pr_t}</h3><p class="comp">{pr_c}</p><p>{pr_d}</p>
        <ul class="apps">{pr_apps}</ul><p style="font-size:14px">{pr_al}</p></div>
      <div class="stats">
        <div class="stat"><b>80 %</b><span>{s1}</span></div><div class="stat"><b>≤ 10 %</b><span>{s2}</span></div>
        <div class="stat"><b>24</b><span>{s3}</span></div><div class="stat"><b>1 · 10 · 20 kg</b><span>{s4}</span></div>
      </div>
    </div>
    <div class="card soft" style="margin-top:16px;flex-direction:row;gap:24px;align-items:center;flex-wrap:wrap"><h3 style="font-size:24px">NutriBase™</h3><p style="flex:1;min-width:240px">{nb}</p></div>
  </div>
</section>

<section id="coberturas">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{co_e}</span><h2>{co_h}</h2></div><p>{co_p}</p></div>
    <div class="feature">
      <div class="card"><span class="badge">{co_b}</span><h3>{co_t}</h3><p>{co_d}</p>
        <ul class="apps">{co_apps}</ul><p style="font-size:14px">{co_pr}</p></div>
      <div class="stats">
        <div class="stat"><b>53 %</b><span>{cs1}</span></div><div class="stat"><b>0 g</b><span>{cs2}</span></div>
        <div class="stat"><b>19 g</b><span>{cs3}</span></div><div class="stat"><b>12</b><span>{cs4}</span></div>
      </div>
    </div>
    <div class="grid g2" style="margin-top:16px">
      {suc}
      {ch}
    </div>
  </div>
</section>

<section id="presentaciones" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{pe_e}</span><h2>{pe_h}</h2></div><p>{pe_p}</p></div>
    <div class="tbl-wrap"><table class="tbl"><thead><tr><th>{pt1}</th><th>{pt2}</th></tr></thead><tbody>{presh}</tbody></table></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{cp_e}</span><h2>{cp_h}</h2></div><p>{cp_p}</p></div>
    <ol class="nsteps">
      <li><b>1</b><h3>{p1}</h3><p>{p1d}</p></li><li><b>2</b><h3>{p2}</h3><p>{p2d}</p></li>
      <li><b>3</b><h3>{p3}</h3><p>{p3d}</p></li><li><b>4</b><h3>{p4}</h3><p>{p4d}</p></li>
    </ol>
    <p class="sublabel" style="margin-top:44px">{inc}</p>
    <ul class="checks"><li>{k1}</li><li>{k2}</li><li>{k3}</li></ul>
    <div style="margin-top:44px">{band}</div>
  </div>
</section>
'''.format(c1=card("SweetBlend™","",T("Especialidades propias, listas para usar.","Our own ready-to-use specialties."),k="05"),
        c2=card(T("Edulcoración","Sweeteners"),"",T("Azúcares, azúcares raros, polioles y alta intensidad.","Sugars, rare sugars, polyols and high intensity."),k="15"),
        c3=card(T("Fibra, textura, sodio y proteína","Fiber, texture, sodium and protein"),"",T("Fibras, funcionales, sustituto de sal y WPC 80.","Fibers, functional ingredients, salt substitute and WPC 80."),k="07"),
        c4=card(T("Coberturas","Coatings"),"",T("Chocolate real 53 % y cobertura sucedánea con reemplazo de azúcar.","Real 53% chocolate and compound coating with sugar replacement."),k="02",cls="dark"),
        sb_e=T("Especialidades · 1 kg · 10 kg · saco de 25 kg","Specialties · 1 kg · 10 kg · 25 kg sack"),sb_h=T("SweetBlend™: fórmulas propias de Umbral.","SweetBlend™: Umbral's own formulas."),
        sb_p=T("Sistemas de endulzado diseñados y validados por aplicación. Una sola pesada en vez de cinco: menos tiempo de planta y un lote igual al otro.","Sweetening systems designed and validated by application. One weighing instead of five: less plant time and consistent batches."),sbh=sbh,
        ed_e=T("Materias primas · Edulcoración","Raw materials · Sweeteners"),ed_h=T("Del azúcar a sus sustitutos.","From sugar to its substitutes."),
        ed_p=T("Para construir su propio sistema de dulzor, o para combinar con SweetBlend™.","To build your own sweetness system, or to combine with SweetBlend™."),spec=spectrum(),
        az_l=T("Azúcares y azúcares raros","Sugars and rare sugars"),azh=azh,po_l=T("Polioles","Polyols"),poh=poh,
        ai_e=T("Materias primas · Frasco de 100 g y 500 g","Raw materials · 100 g and 500 g jars"),ai_h=T("Edulcorantes de alta intensidad.","High-intensity sweeteners."),
        ai_p=T("Unos pocos gramos endulzan kilos de producto. Los combinamos para lograr un dulzor limpio y sin regusto.","A few grams sweeten kilos of product. We combine them for a clean sweetness with no aftertaste."),
        th1=T("Edulcorante","Sweetener"),th2=T("Qué aporta","What it brings"),th3=T("Uso típico","Typical use"),aih=aih,
        fi_e=T("Materias primas · 1 kg · 10 kg · granel","Raw materials · 1 kg · 10 kg · bulk"),fi_h=T("Fibra, textura y reducción de sodio.","Fiber, texture and sodium reduction."),
        fi_p=T("Lo que se pierde al quitar el azúcar o la sal también se puede recuperar.","What is lost when sugar or salt come out can be recovered."),fih=fih,
        pr_e=T("Materias primas · Proteína","Raw materials · Protein"),pr_h=T("Proteína para enriquecer su producto.","Protein to enrich your product."),
        pr_p=T("Para declarar más proteína en bebidas en polvo, barras, cereales y panadería.","To claim more protein in powdered drinks, bars, cereals and bakery."),
        pr_b=T("Láctea · origen Estados Unidos","Dairy · US origin"),pr_t=T("Proteína de suero WPC 80 instantánea","Instant WPC 80 whey protein"),
        pr_c=T("Concentrado de proteína de suero instantaneizado","Instantized whey protein concentrate"),
        pr_d=T("Se dispersa fácil en frío y en mezclas en polvo, sin grumos.","Disperses easily in cold liquids and powder mixes, without lumps."),
        pr_apps="".join("<li>{}</li>".format(x) for x in [T("Bebidas en polvo","Powdered drinks"),T("Barras","Bars"),T("Cereales","Cereals"),T("Panadería proteica","Protein bakery"),T("Lácteos","Dairy")]),
        pr_al=T("Contiene leche y soya (lecitina).","Contains milk and soy (lecithin)."),
        s1=T("Proteína mínima en base seca","Minimum protein, dry basis"),s2=T("Lactosa","Lactose"),s3=T("Meses de vida útil","Months of shelf life"),s4=T("Presentaciones","Pack sizes"),
        nb=T("Mezclas proteicas a la medida: combinamos proteínas lácteas y vegetales para su meta de proteína, textura y costo. Proteínas vegetales bajo pedido.","Custom protein blends: we combine dairy and plant proteins for your protein, texture and cost targets. Plant proteins on request."),
        co_e=T("Productos distribuidos · Chocolatería","Distributed products · Chocolate"),co_h=T("Coberturas con reemplazo de azúcar.","Coatings with sugar replacement."),
        co_p=T("Para bañar, moldear, cubrir y rellenar, en chocolatería, repostería y confitería.","To enrobe, mold, coat and fill, in chocolate, pastry and confectionery."),
        co_b=T("Marca Girones · fabricada en Colombia","Girones brand · made in Colombia"),co_t=T("Cobertura de chocolate 53 %","53% chocolate coating"),
        co_d=T("Cobertura semiamarga con 53 % de sólidos de cacao, endulzada con maltitol y stevia y enriquecida con fibra soluble.","Semi-bittersweet coating with 53% cocoa solids, sweetened with maltitol and stevia and enriched with soluble fiber."),
        co_apps="".join("<li>{}</li>".format(x) for x in [T("Chocolatería y bombonería","Chocolate and pralines"),T("Repostería y panadería","Pastry and bakery"),T("Confitería","Confectionery"),T("Gastronomía","Food service")]),
        co_pr=T("Presentación: bolsa de 2 kg · caja de 4 bolsas.","Pack size: 2 kg bag · case of 4 bags."),
        cs1=T("Sólidos de cacao","Cocoa solids"),cs2=T("Azúcares por 100 g","Sugars per 100 g"),cs3=T("Fibra por 100 g","Fiber per 100 g"),cs4=T("Meses de vida útil","Months of shelf life"),
        suc=card(T("Cobertura sucedánea","Compound coating"),T("Con reemplazo de azúcar","With sugar replacement"),T("Para baños y decoración donde se busca practicidad de uso y costo. Características técnicas y presentaciones a consultar.","For enrobing and decoration where ease of use and cost matter. Technical specs and pack sizes on request.")),
        ch=card(T("Chocolatería con su marca","Chocolate under your brand"),"",T("Tabletas, barras y grageas endulzadas con ISOCAO SweetBlend™, fabricadas con un aliado chocolatero.","Bars, tablets and dragées sweetened with ISOCAO SweetBlend™, made with a chocolate partner.")+' <a href="{}#chocolateria" style="color:var(--green);font-weight:700">{} →</a>'.format(R("marca"),T("Ver línea","See line")),cls="soft"),
        pe_e=T("Presentaciones","Pack sizes"),pe_h=T("Un formato para cada etapa.","A format for every stage."),
        pe_p=T("Del formato piloto para pruebas al granel de producción.","From pilot packs for trials to production bulk."),pt1=T("Línea","Line"),pt2=T("Formatos","Formats"),presh=presh,
        cp_e=T("Cómo pedir","How to order"),cp_h=T("De la muestra al despacho.","From sample to shipment."),
        cp_p=T("No publicamos precios: cotizamos por presentación y volumen, con la dosis sugerida para su producto.","We don't publish prices: we quote by pack size and volume, with the suggested dose for your product."),
        p1=T("Cuéntenos su producto","Tell us about your product"),p1d=T("Y su meta de sabor, costo y sellos.","And your taste, cost and labeling targets."),
        p2=T("Reciba la muestra técnica","Receive a technical sample"),p2d=T("Con ficha técnica y dosis sugerida.","With data sheet and suggested dose."),
        p3=T("Cotización por presentación","Quote by pack size"),p3d=T("Del formato piloto al granel.","From pilot pack to bulk."),
        p4=T("Despacho con COA","Shipment with CoA"),p4d=T("Y seguimiento en su producción.","And follow-up in your production."),
        inc=T("Incluido con cada compra","Included with every purchase"),
        k1=T("Ficha técnica y certificado de análisis por lote","Data sheet and certificate of analysis per lot"),
        k2=T("Cálculo de sellos con las Res. 810 de 2021 y 2492 de 2022","Warning-label calculation under Res. 810/2021 and 2492/2022"),
        k3=T("Acompañamiento en la primera producción","Support during the first production run"),
        band=cta_band(T("¿Prefiere el producto terminado?","Prefer the finished product?"),
            T("Tenemos líneas listas para su marca y desarrollamos productos nuevos a la medida.","We have lines ready for your brand and develop new products to measure."),
            btn(R("marca"),T("Productos listos para su marca","Ready for your brand"))+btn(R("des"),T("Desarrollo a la medida","Custom development"),True)))
    return page("ing", T("Ingredientes","Ingredients"),
        T("Especialidades SweetBlend™, azúcares, polioles, alulosa, stevia, monk fruit, sucralosa, fibras, cloruro de potasio, proteína WPC 80 y coberturas. Con ficha técnica y COA por lote.",
          "SweetBlend™ specialties, sugars, polyols, allulose, stevia, monk fruit, sucralose, fibers, potassium chloride, WPC 80 protein and coatings. With data sheet and CoA per lot."), body)

def marca():
    lines = [
     ("gomitas","01",T("Gomitas funcionales","Functional gummies"),
      T("Fórmulas desarrolladas y probadas en planta, en versión tradicional o con reemplazo de azúcar.","Formulas developed and proven in the plant, in a classic version or with sugar replacement."),P["confi"],
      [(T("Colágeno","Collagen"),T("Para canal farma, belleza y bienestar","For pharmacy, beauty and wellness channels")),(T("Multivitamínico","Multivitamin"),T("Para el consumo diario","For daily use")),
       (T("Magnesio","Magnesium"),T("Para canal bienestar y naturista","For wellness and natural channels")),(T("Vitamina C + zinc","Vitamin C + zinc"),T("Alta rotación en temporada","High turnover in season"))],
      [(T("Frasco","Jar"),T("× 30 y × 60 unidades","× 30 and × 60 units")),("Doypack",T("× 30 unidades","× 30 units")),(T("Formas","Shapes"),T("Sabores y colores a elección","Flavors and colors of your choice"))],
      T("Acompañamos el trámite sanitario y el rotulado. Las gomitas con vitaminas, minerales o colágeno suelen tramitarse como suplemento dietario, con un plazo de lanzamiento mayor.","We support the health registration and labeling. Gummies with vitamins, minerals or collagen are usually registered as dietary supplements, with a longer launch time.")),
     ("snacks","02",T("Snacks y barras","Snacks and bars"),
      T("Productos con trayectoria en el mercado, en versión tradicional o con menos azúcar.","Products with a track record in the market, in a classic version or with less sugar."),P["barras"],
      [(T("Barra de cereal","Cereal bar"),T("Para lonchera, oficina y canal institucional","For lunchboxes, offices and institutional channels")),(T("Barra de maní con ajonjolí","Peanut and sesame bar"),T("Snack tradicional de alta rotación","High-turnover traditional snack")),
       (T("Turrón","Nougat"),T("Para temporada y regalo corporativo","For the holiday season and corporate gifts")),(T("Versión con menos azúcar","Less-sugar version"),T("Con el sistema de edulcoración de Umbral","With Umbral's sweetening system"))],
      [(T("Unidad","Single"),T("Individual","Individual pack")),("Display",T("× 12 unidades","× 12 units")),(T("Caja","Box"),T("De temporada","Seasonal"))],
      T("Ideal para marcas propias de retail, tienda a tienda y canal institucional.","Ideal for retail private labels, traditional trade and institutional channels.")),
     ("polvos","03",T("Polvos: endulzantes y premezclas","Powders: sweeteners and premixes"),
      T("Fórmulas propias de Umbral, listas para la góndola con su marca.","Umbral's own formulas, ready for the shelf under your brand."),P["polvo"],
      [(T("Endulzantes de mesa","Tabletop sweeteners"),T("SweetBlend™ envasado para el consumidor final: café, bebidas y repostería","SweetBlend™ packed for consumers: coffee, drinks and baking")),(T("Premezcla de pancakes","Pancake premix"),T("Tradicional o con reemplazo de azúcar","Classic or with sugar replacement")),
       (T("Premezcla de tortas","Cake premix"),T("Tradicional o con reemplazo de azúcar","Classic or with sugar replacement")),(T("Galletas y brownies","Cookies and brownies"),T("Premezclas listas para hornear","Ready-to-bake premixes"))],
      [("Doypack",T("De 250 g a 1 kg","From 250 g to 1 kg")),(T("Frasco","Jar"),T("Para mesa","Tabletop")),(T("Sobres","Sachets"),T("Individuales","Single-serve"))],
      T("La fórmula sigue siendo de Umbral; usted pone la marca.","The formula stays with Umbral; you add the brand.")),
     ("liquidos","04",T("Líquidos: endulzante líquido","Liquids: liquid sweetener"),
      T("Endulzante líquido de fórmula propia, rendidor y fácil de dosificar.","Liquid sweetener with our own formula, high-yield and easy to dose."),P["bebidas"],
      [(T("Base stevia","Stevia base"),T("Sabor limpio para bebidas frías y calientes","Clean taste for cold and hot drinks")),(T("Con alulosa","With allulose"),T("Perfil de dulzor más cercano al azúcar","Sweetness profile closer to sugar")),
       (T("Saborizados","Flavored"),T("Vainilla, canela y otros a pedido","Vanilla, cinnamon and others on request")),(T("Para el canal","For the channel"),T("Retail, droguerías, cafeterías y hoteles","Retail, pharmacies, cafés and hotels"))],
      [("Squeezer","60 ml"),(T("Frasco","Bottle"),"125 ml"),(T("Frasco","Bottle"),"250 ml")],
      T("Etiqueta y caja con la marca del cliente.","Label and box with the client's brand.")),
     ("chocolateria","05",T("Chocolatería","Chocolate"),
      T("Chocolates con reemplazo de azúcar mediante nuestro sistema de edulcoración, fabricados con un aliado chocolatero de trayectoria.","Chocolates with sugar replacement through our sweetening system, made with an experienced chocolate partner."),P["chocol"],
      [(T("Tabletas y barras","Bars and tablets"),T("Para góndola, regalo y canal saludable","For the shelf, gifts and health channels")),(T("Grageas y bombones","Dragées and pralines"),T("Formatos de impulso y temporada","Impulse and seasonal formats")),
       (T("Endulzado con ISOCAO","Sweetened with ISOCAO"),T("Sin efecto frío en boca","No cooling effect")),(T("Cobertura 53 %","53% coating"),T("Para su propia chocolatería","For your own chocolate production"))],
      [(T("Tabletas","Bars"),T("De 40 a 100 g","40 to 100 g")),(T("Bolsas","Bags"),T("De 50 a 100 g","50 to 100 g")),(T("Especiales","Special"),T("Bajo consulta","On request"))],
      T("Formatos especiales bajo consulta.","Special formats on request.")),
    ]
    lh = ""
    for anchor,n,h,d,pid,items,fm,note in lines:
        it = "".join('<div class="card"><h4>{}</h4><p>{}</p></div>'.format(a,b) for a,b in items)
        lh += '''<article class="pline" id="{a}"><div><span class="num">{lbl} {n}</span><h3>{h}</h3><p class="desc">{d}</p><div class="ph">{im}</div></div>
<div><div class="items">{it}</div><p class="sublabel" style="margin-top:22px">{pl}</p>{fm}<p class="note">{note}</p></div></article>'''.format(
            a=anchor,lbl=T("Línea","Line"),n=n,h=h,d=d,im=img(pid,900,680,h),it=it,pl=T("Presentaciones","Pack sizes"),fm=fmts(fm),note=note)
    body = phero(T("Productos listos para su marca","Ready for your brand"),T("Un producto nuevo no tiene por qué empezar de cero.","A new product doesn't have to start from scratch."),
        T("Tenemos fórmulas probadas en planta y aliados de fabricación con experiencia en cada categoría. Usted elige el producto, pone su marca y llega al primer lote en semanas, no en meses.",
          "We have plant-proven formulas and manufacturing partners with experience in each category. You choose the product, add your brand and reach your first batch in weeks, not months."),
        P["barras"],T("Barras y snacks empacados","Packaged bars and snacks"),
        btn("#contacto",T("Quiero mi marca","I want my brand"))+btn("#catalogo",T("Ver el catálogo","See the catalog"),True),
        [("gomitas",T("Gomitas","Gummies")),("snacks",T("Snacks y barras","Snacks and bars")),("polvos",T("Polvos","Powders")),("liquidos",T("Líquidos","Liquids")),("chocolateria",T("Chocolatería","Chocolate"))])
    body += '''
<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e1}</span><h2>{h1}</h2></div><p>{p1}</p></div>
    <div class="compare">
      <div class="card off"><h3>{ca}</h3><ol>{cal}</ol></div>
      <div class="card on"><h3>{cb}</h3><ol>{cbl}</ol><p style="margin-top:8px">{cbp}</p></div>
    </div>
  </div>
</section>

<section id="catalogo" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e2}</span><h2>{h2}</h2></div><p>{p2}</p></div>
    {lh}
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e3}</span><h2>{h3}</h2></div><p>{p3}</p></div>
    <div class="ways">
      <div class="way"><span class="tag">{w1t}</span><h3>{w1}</h3><p>{w1p}</p></div>
      <div class="way"><span class="tag">{w2t}</span><h3>{w2}</h3><p>{w2p}</p></div>
      <div class="way"><span class="tag">{w3t}</span><h3>{w3}</h3><p>{w3p}</p></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e4}</span><h2>{h4}</h2></div></div>
    <div class="flow">
      <p class="flow-q">{fq}</p>
      <div class="lane yes"><small>{yes}</small><h3>{yh}</h3><ol><li><b>1</b>{y1}</li><li><b>2</b>{y2}</li><li><b>3</b>{y3}</li></ol><p>{yt}</p></div>
      <div class="lane no"><small>{no}</small><h3>{nh}</h3><ol><li><b>1</b>{n1}</li><li><b>2</b>{n2}</li><li><b>3</b>{n3}</li></ol><p>{nt}</p></div>
      <p class="flow-end">{fe}</p>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e5}</span><h2>{h5}</h2></div><p>{p5}</p></div>
    <ul class="checks"><li>{k1}</li><li>{k2}</li><li>{k3}</li><li>{k4}</li><li>{k5}</li><li>{k6}</li></ul>
    <p class="sublabel" style="margin-top:40px">{forw}</p>
    <ul class="chips">{chips}</ul>
  </div>
</section>
'''.format(e1=T("El atajo","The shortcut"),h1=T("El desarrollo ya está hecho.","The development is already done."),
        p1=T("Usted se salta los meses de fórmula, pruebas y búsqueda de planta.","You skip months of formulation, trials and plant search."),
        ca=T("Desarrollo desde cero","Development from scratch"),cal="".join("<li>{}</li>".format(x) for x in [T("Brief y concepto","Brief and concept"),T("Formulación y ensayos","Formulation and trials"),T("Escalamiento en planta","Plant scale-up"),T("Búsqueda de fabricante","Finding a manufacturer"),T("Ficha técnica, tabla nutricional y sellos","Data sheet, nutrition facts and warning labels"),T("Rotulado, trámite y producción","Labeling, registration and production")]),
        cb=T("Producto listo Umbral","Umbral ready product"),cbl="".join("<li>{}</li>".format(x) for x in [T("Elige el producto del catálogo","Choose a product from the catalog"),T("Pone su marca y su empaque","Add your brand and packaging"),T("Produce el primer lote","Produce the first batch")]),
        cbp=T("La fórmula, la planta, la ficha técnica y el cálculo de sellos ya están resueltos.","The formula, the plant, the data sheet and the warning-label calculation are already solved."),
        e2=T("Catálogo","Catalog"),h2=T("Cinco líneas listas para su marca.","Five lines ready for your brand."),
        p2=T("Cada producto se ofrece tal como está o con ajustes de sabor, presentación o perfil nutricional.","Each product is offered as is or with adjustments to flavor, format or nutrition profile."),lh=lh,
        e3=T("Tres niveles","Three levels"),h3=T("Usted decide cuánto cambiar.","You decide how much to change."),
        p3=T("Cuanto más cerca del catálogo, más rápido llega a la góndola.","The closer to the catalog, the faster you reach the shelf."),
        w1t=T("La vía más rápida","The fastest route"),w1=T("Listo","Ready"),w1p=T("El producto tal como está en el catálogo, con su marca y su empaque.","The product as it is in the catalog, with your brand and packaging."),
        w2t=T("Con su toque","With your touch"),w2=T("Ajustado","Adjusted"),w2p=T("Cambios de sabor, color, tamaño, edulcorante o nivel de activo sobre una fórmula probada.","Changes to flavor, color, size, sweetener or active level on a proven formula."),
        w3t=T("Desarrollo I+D","R&D development"),w3=T("A la medida","Custom"),w3p=T("Un producto nuevo, desarrollado por nuestro equipo desde la idea hasta el primer lote.","A new product, developed by our team from idea to first batch.")+' <a href="{}" style="color:var(--green);font-weight:700">{} →</a>'.format(R("des"),T("Desarrollo","Development")),
        e4=T("Cómo funciona","How it works"),h4=T("Dos caminos, un mismo final.","Two paths, one outcome."),fq=T("¿Su producto está en el catálogo?","Is your product in the catalog?"),
        yes=T("Sí","Yes"),yh=T("Producto listo","Ready product"),y1=T("Elige","Choose"),y2=T("Pone su marca","Add your brand"),y3=T("Producimos","We produce"),yt=T("En semanas.","In weeks."),
        no=T("No","No"),nh=T("Desarrollo a la medida","Custom development"),n1=T("Diagnóstico","Diagnosis"),n2=T("Fórmula","Formula"),n3=T("Escalado","Scale-up"),nt=T("Según el proyecto.","Depending on the project."),
        fe=T("Primer lote con su marca","First batch under your brand"),
        e5=T("Lo que recibe","What you get"),h5=T("Un solo responsable por el producto terminado.","One party accountable for the finished product."),
        p5=T("Conseguimos la planta, administramos la producción y respondemos por la calidad y los tiempos.","We find the plant, manage production and answer for quality and timing."),
        k1=T("Fórmula probada en planta","Plant-proven formula"),k2=T("Aliado de fabricación con experiencia en la categoría","Manufacturing partner experienced in the category"),
        k3=T("Ficha técnica y tabla nutricional","Data sheet and nutrition facts"),k4=T("Cálculo de sellos y acompañamiento en el rotulado","Warning-label calculation and labeling support"),
        k5=T("Certificado de análisis por lote","Certificate of analysis per lot"),k6=T("Confidencialidad sobre su marca y sus planes","Confidentiality about your brand and plans"),
        forw=T("Para quién","Who it's for"),
        chips="".join("<li>{}</li>".format(x) for x in [T("Marcas propias de retail","Retail private labels"),T("Tienda a tienda","Traditional trade"),T("Canal institucional","Institutional channel"),T("Droguerías y bienestar","Pharmacy and wellness"),T("Marcas nuevas","New brands"),T("Distribuidores y exportadores","Distributors and exporters")]))
    return page("marca", T("Productos listos para su marca","Ready for your brand"),
        T("Gomitas funcionales, snacks y barras, endulzantes y premezclas, endulzante líquido y chocolatería, listos para su marca. Primer lote en semanas.",
          "Functional gummies, snacks and bars, sweeteners and premixes, liquid sweetener and chocolate, ready for your brand. First batch in weeks."), body)

def desarrollo():
    cats = [T("Confitería y gomas","Confectionery and gummies"),T("Panadería y repostería","Bakery and pastry"),T("Chocolatería y coberturas","Chocolate and coatings"),T("Lácteos y postres","Dairy and desserts"),
            T("Bebidas y concentrados","Beverages and concentrates"),T("Snacks y barras","Snacks and bars"),T("Café","Coffee"),T("Salsas y untables","Sauces and spreads")]
    body = phero(T("Desarrollo de producto","Product development"),T("Somos su departamento de desarrollo.","We are your development department."),
        T("Muchas empresas tienen un producto pendiente: bajar el azúcar, quitar un sello, sumar proteína o bajar el costo. Montar un área de I+D para un solo proyecto no tiene sentido. Para eso estamos.",
          "Many companies have a pending product: cutting sugar, removing a warning label, adding protein or lowering cost. Building an R&D team for a single project makes no sense. That's what we're here for."),
        P["pipeta"],T("Científica formulando con pipeta en laboratorio","Scientist formulating with a pipette in the lab"),
        btn(R("brief"),T("Cuéntenos su producto","Tell us about your product"))+btn("#empezar",T("Formas de empezar","Ways to start"),True))
    body += '''
<section class="tight">
  <div class="wrap">
    <div class="grid g3">
      <div class="card"><span class="k">01</span><h3>{a1}</h3><p>{a1p}</p></div>
      <div class="card"><span class="k">02</span><h3>{a2}</h3><p>{a2p}</p></div>
      <div class="card dark"><span class="k" style="color:#7FD1A6">03</span><h3>{a3}</h3><p>{a3p}</p></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e1}</span><h2>{h1}</h2></div><p>{p1}</p></div>
    <div class="solve five">{fr}</div>
    <div style="margin-top:22px">{seal}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e2}</span><h2>{h2}</h2></div><p>{p2}</p></div>
    <ol class="nsteps">
      <li><b>1</b><h3>{s1}</h3><p>{s1p}</p></li><li><b>2</b><h3>{s2}</h3><p>{s2p}</p></li>
      <li><b>3</b><h3>{s3}</h3><p>{s3p}</p></li><li><b>4</b><h3>{s4}</h3><p>{s4p}</p></li>
    </ol>
    <div class="rail" aria-hidden="true" style="margin-top:28px"></div>
  </div>
</section>

<section id="empezar" class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e3}</span><h2>{h3}</h2></div><p>{p3}</p></div>
    <div class="ways">
      <div class="way"><span class="tag">{w1t}</span><h3>Sprint</h3><p>{w1p}</p></div>
      <div class="way"><span class="tag">{w2t}</span><h3>{w2}</h3><p>{w2p}</p></div>
      <div class="way"><span class="tag">{w3t}</span><h3>{w3}</h3><p>{w3p}</p></div>
    </div>
    <p class="ways-note">{wn}</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="grid g2" style="align-items:stretch">
      <div class="card" style="padding:32px"><span class="eyebrow">{e4}</span><h3 style="font-size:26px">{h4}</h3><p>{p4a}</p><p>{p4b}</p><p>{p4c}</p></div>
      <div class="card soft" style="padding:32px"><span class="eyebrow">{e5}</span><h3 style="font-size:26px">{h5}</h3><p>{p5a}</p><p>{p5b}</p></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e6}</span><h2>{h6}</h2></div><p>{p6}</p></div>
    <ul class="chips">{cats}</ul>
  </div>
</section>

<section>
  <div class="wrap people">
    <div class="pic"><div class="ph">{lab}</div></div>
    <div><p class="quote">{q}</p><div class="who"><div><b>Andrés Felipe Llano Mejía</b><span>{qw}</span></div></div></div>
  </div>
</section>

<section class="white tight">
  <div class="wrap">{band}</div>
</section>
'''.format(a1=T("Creamos el producto","We create the product"),a1p=T("Fórmula, costo y norma resueltos en paralelo, no uno después del otro.","Formula, cost and compliance solved in parallel, not one after another."),
        a2=T("Diseñamos la tecnología","We design the technology"),a2p=T("El sistema que lo hace posible: un blend SweetBlend™ o una mezcla funcional dosificada para su planta.","The system that makes it possible: a SweetBlend™ blend or a functional mix dosed for your plant."),
        a3=T("Respondemos por el resultado","We answer for the result"),a3p=T("Un solo responsable, de la idea al primer lote en la línea.","One party accountable, from idea to the first batch on the line."),
        e1=T("Qué resolvemos","What we solve"),h1=T("Cinco frentes dentro de su producto.","Five fronts inside your product."),
        p1=T("Casi nunca alcanza con una sola herramienta. Diseñamos el sistema completo.","One tool is rarely enough. We design the whole system."),fr=frentes(),seal=seal_band(),
        e2=T("Cómo lo hacemos","How we do it"),h2=T("De la idea al primer lote.","From idea to first batch."),
        p2=T("Cada fórmula se diseña pensando en la planta donde se va a producir: pesadas, orden de adición, humedad, tiempos de mezcla.","Every formula is designed for the plant where it will be made: weighings, order of addition, moisture, mixing times."),
        s1=T("Diagnóstico","Diagnosis"),s1p=T("Qué es posible, con números: sellos, costo por kilo y ruta.","What is possible, with numbers: labels, cost per kilo and roadmap."),
        s2=T("Desarrollo","Development"),s2p=T("La fórmula, probada en su matriz y con su consumidor en mente.","The formula, tested in your matrix with your consumer in mind."),
        s3=T("Tecnología aplicada","Applied technology"),s3p=T("El sistema SweetBlend™ dosificado: una sola pesada en planta.","The dosed SweetBlend™ system: a single weighing in the plant."),
        s4=T("Escalado a planta","Plant scale-up"),s4p=T("En la suya o en una que administramos, hasta el primer lote.","In yours or one we manage, up to the first batch."),
        e3=T("Formas de empezar","Ways to start"),h3=T("Tres formas de empezar.","Three ways to start."),
        p3=T("Los desarrollos se cotizan por proyecto, con precio cerrado por etapa.","Developments are quoted per project, with a fixed price per stage."),
        w1t=T("Para probar una idea","To test an idea"),w1p=T("Diagnóstico corto, a precio fijo, con una ruta clara antes de gastar en pruebas de planta.","A short, fixed-price diagnosis with a clear roadmap before spending on plant trials."),
        w2t=T("Para lanzar un producto","To launch a product"),w2=T("Desarrollo completo","Full development"),w2p=T("Fórmula, norma, costo, ficha técnica y primer lote.","Formula, compliance, cost, data sheet and first batch."),
        w3t=T("Si no tiene planta","If you don't have a plant"),w3=T("Maquila llave en mano","Turnkey manufacturing"),w3p=T("Conseguimos la planta, administramos la producción y respondemos por el producto terminado.","We find the plant, manage production and answer for the finished product."),
        wn=T("Usted aprueba cada etapa. Todo es confidencial.","You approve every stage. Everything is confidential."),
        e4=T("Por qué cobramos el desarrollo","Why we charge for development"),h4=T("Una recomendación sin interés.","An unbiased recommendation."),
        p4a=T("Muchos proveedores formulan gratis; ese laboratorio es parte de su costo de venta, y la fórmula termina usando los ingredientes de quien la hizo.","Many suppliers formulate for free; that lab is part of their cost of sale, and the formula ends up using their own ingredients."),
        p4b=T("Cuando el desarrollo se cobra, la recomendación es suya: si el mejor ingrediente para su producto es de otro proveedor, se lo decimos.","When development is paid for, the recommendation is yours: if the best ingredient for your product comes from another supplier, we tell you."),
        p4c=T("Y si su producto usa nuestras especialidades, abonamos parte del desarrollo a sus compras.","And if your product uses our specialties, part of the development fee is credited against your purchases."),
        e5=T("Confidencialidad","Confidentiality"),h5=T("Su producto es suyo.","Your product is yours."),
        p5a=T("Trabajamos con acuerdo de confidencialidad desde la primera conversación. Su marca, sus planes y sus datos no salen de la mesa.","We work under a confidentiality agreement from the first conversation. Your brand, plans and data stay at the table."),
        p5b=T("Lo que usted aporta, se queda con usted. Las tecnologías de Umbral (como los blends SweetBlend™) se entregan listas para usar.","What you bring stays with you. Umbral technologies (such as SweetBlend™ blends) are delivered ready to use."),
        e6=T("Dónde hemos trabajado","Where we have worked"),h6=T("Ocho categorías, ninguna fórmula copiada.","Eight categories, no copied formulas."),
        p6=T("Diseñamos para su producto, su proceso y el equipo que usted ya tiene.","We design for your product, your process and the equipment you already have."),
        cats="".join("<li>{}</li>".format(x) for x in cats),lab=img(P["lab"],1000,800,T("Ingeniero en laboratorio de desarrollo de alimentos","Engineer in a food development lab")),
        q=T("«Un producto no está listo cuando sale bien en el laboratorio. Está listo cuando sale igual en el lote mil.»","“A product isn't ready when it works in the lab. It's ready when batch one thousand comes out the same.”"),
        qw=T("Gerente de Umbral · más de 20 años en la industria de alimentos","CEO of Umbral · 20+ years in the food industry"),
        band=cta_band(T("¿Prefiere empezar con algo que ya existe?","Prefer to start with something that already exists?"),
            T("Revise el catálogo de productos listos para su marca o los ingredientes para su propia planta.","See the catalog of products ready for your brand or the ingredients for your own plant."),
            btn(R("marca"),T("Productos listos para su marca","Ready for your brand"))+btn(R("ing"),T("Ingredientes","Ingredients"),True)))
    return page("des", T("Desarrollo de producto","Product development"),
        T("Desarrollo y reformulación de alimentos: menos azúcar, menos sodio, más proteína y fibra, sellos calculados desde la primera prueba. Sprint, desarrollo completo y maquila llave en mano.",
          "Food product development and reformulation: less sugar, less sodium, more protein and fiber, warning labels calculated from the first trial. Sprint, full development and turnkey manufacturing."), body)

def maquiladores():
    form = A["form_es"] if L=="es" else A["form_en"]
    form = form.replace('href="#politica-de-datos"','href="{}" target="_blank" rel="noopener"'.format(R("pol"))).replace('href="#privacy-policy"','href="{}" target="_blank" rel="noopener"'.format(R("pol")))
    body = phero(T("Maquiladores","Manufacturers"),T("¿Tiene una planta? Fabrique con Umbral.","Have a plant? Manufacture with Umbral."),
        T("Buscamos maquiladores para fabricar los productos que desarrollamos con nuestros clientes. Usted pone la planta; nosotros llegamos con la fórmula lista, el cliente y el volumen.",
          "We are looking for contract manufacturers to produce the products we develop with our clients. You bring the plant; we bring the finished formula, the client and the volume."),
        P["planta"],T("Planta de producción de alimentos","Food production plant"),btn("#inscripcion",T("Inscribir mi planta","Register my plant")))
    body += '''
<section class="white">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e1}</span><h2>{h1}</h2></div><p>{p1}</p></div>
    <div class="grid g3">
      <div class="card"><span class="k">01</span><h3>{b1}</h3><p>{b1p}</p></div>
      <div class="card"><span class="k">02</span><h3>{b2}</h3><p>{b2p}</p></div>
      <div class="card"><span class="k">03</span><h3>{b3}</h3><p>{b3p}</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">{e2}</span><h2>{h2}</h2></div></div>
    <ol class="nsteps">
      <li><b>1</b><h3>{s1}</h3><p>{s1p}</p></li><li><b>2</b><h3>{s2}</h3><p>{s2p}</p></li>
      <li><b>3</b><h3>{s3}</h3><p>{s3p}</p></li><li><b>4</b><h3>{s4}</h3><p>{s4p}</p></li>
    </ol>
    <p class="sublabel" style="margin-top:40px">{wl}</p>
    <ul class="chips">{chips}</ul>
  </div>
</section>

<section id="inscripcion" class="maq">
  <div class="wrap">{form}</div>
</section>
'''.format(e1=T("Por qué con Umbral","Why Umbral"),h1=T("Más carga para su planta, sin salir a vender.","More volume for your plant, without going out to sell."),
        p1=T("Usted se concentra en producir bien; nosotros traemos los proyectos.","You focus on producing well; we bring the projects."),
        b1=T("Clientes y proyectos","Clients and projects"),b1p=T("Le llevamos marcas que nacen, empresas que prueban una categoría nueva y fabricantes que necesitan capacidad extra.","We bring you new brands, companies testing a new category and manufacturers that need extra capacity."),
        b2=T("Fórmulas listas para producir","Production-ready formulas"),b2p=T("Ficha técnica, especificaciones, orden de adición y acompañamiento en el primer lote.","Data sheet, specifications, order of addition and support in the first batch."),
        b3=T("Un solo interlocutor","One point of contact"),b3p=T("Umbral coordina al cliente, los insumos y la calidad. Las reglas quedan por escrito en un contrato.","Umbral coordinates the client, the inputs and quality. The rules are set in a written contract."),
        e2=T("Cómo trabajamos con las plantas","How we work with plants"),h2=T("De la inscripción al primer lote.","From registration to first batch."),
        s1=T("Inscripción","Registration"),s1p=T("Nos cuenta qué fabrica, su capacidad y sus certificaciones.","Tell us what you make, your capacity and your certifications."),
        s2=T("Visita y homologación","Visit and approval"),s2p=T("Conocemos la planta y revisamos buenas prácticas y equipos.","We visit the plant and review good practices and equipment."),
        s3=T("Proyecto","Project"),s3p=T("Le proponemos productos que encajan con su línea, con volumen estimado.","We propose products that fit your line, with estimated volume."),
        s4=T("Primer lote","First batch"),s4p=T("Producimos juntos el primer lote y liberamos con certificado de análisis.","We produce the first batch together and release it with a certificate of analysis."),
        wl=T("Líneas que buscamos","Lines we are looking for"),
        chips="".join("<li>{}</li>".format(x) for x in [T("Mezclas en polvo","Powder mixes"),T("Bebidas","Beverages"),T("Concentrados y jarabes","Concentrates and syrups"),T("Panadería y galletería","Bakery and cookies"),T("Confitería y gomas","Confectionery and gummies"),T("Chocolatería","Chocolate"),T("Snacks y barras","Snacks and bars"),T("Lácteos","Dairy"),T("Salsas y untables","Sauces and spreads"),T("Café","Coffee"),T("Sachets y empaque","Sachets and packing")]),
        form=form)
    return page("maq", T("Maquiladores","Manufacturers"),
        T("Inscriba su planta de alimentos en Umbral: le llevamos clientes y proyectos con la fórmula lista para producir.","Register your food plant with Umbral: we bring you clients and projects with production-ready formulas."), body)

def politica():
    pol = A["pol_es"] if L=="es" else A["pol_en"]
    pol = re.sub(r'<a class="pol-x"[^>]*>[^<]*</a>','',pol)
    body = '<section class="tight"><div class="wrap"><div class="pol polpage"><div class="pol-in">{}</div></div></div></section>'.format(pol)
    return page("pol", T("Política de tratamiento de datos","Personal data policy"),
        T("Política de tratamiento de datos personales de Grupo Umbral S.A.S. (Ley 1581 de 2012).","Personal data processing policy of Grupo Umbral S.A.S. (Colombian Law 1581 of 2012)."), body)

def brief():
    hero = phero(T("Brief de proyecto","Project brief"), T("Cuéntenos su producto.","Tell us about your product."),
        T("Con esta información evaluamos su proyecto y le proponemos el camino: fórmula, ingredientes, maquila y costo. Mientras más complete, más precisa es la propuesta.",
          "With this information we assess your project and propose the way forward: formula, ingredients, contract manufacturing and cost. The more you complete, the sharper the proposal."),
        P["lab"], T("Laboratorio de desarrollo de alimentos","Food development lab"))
    return page("brief", T("Brief de proyecto","Project brief"),
        T("Diligencie el brief de su proyecto de alimentos: Umbral lo evalúa y le propone fórmula, ingredientes, maquila y costo.","Fill in your food project brief: Umbral assesses it and proposes formula, ingredients, contract manufacturing and cost."),
        BR.body_html(L, R("pol"), hero))

BUILD = {"brief":brief,"home":home,"ing":ingredientes,"marca":marca,"des":desarrollo,"maq":maquiladores,"pol":politica}

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    for lang in ("es","en"):
        L = lang
        for k in PAGES:
            path = os.path.join(OUT, ROUTE[lang][k].strip("/"), "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path,"w").write(BUILD[k]())
    # sitemap + robots + redirects (enlaces viejos con #)
    urls = [ROUTE[l][k] for l in ("es","en") for k in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join("<url><loc>https://www.grupoumbral.co{}</loc></url>".format(u) for u in urls) + "</urlset>\n"
    open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
    open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nAllow: /\nSitemap: https://www.grupoumbral.co/sitemap.xml\n")
    for f in ("og-umbral.png","og-umbral-en.png"):
        shutil.copy(os.path.join(HERE,"img",f), os.path.join(OUT,f))
    print("ok", OUT)
