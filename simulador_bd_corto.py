<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Simulador de ejercicios de programación</title>
<style>
:root{
  --bg:#eef2f7; --grid:rgba(20,33,61,.06); --surf:#fff; --ink:#14213d; --mute:#55627a;
  --line:#c9d3e2; --hl:#ffd84d; --hl-soft:#fff3b8; --acc:#2f5bea; --err:#b3261e; --ok:#17663a;
  --mono:ui-monospace,"SF Mono","Cascadia Mono",Consolas,monospace;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  color-scheme:light dark;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#0f1420; --grid:rgba(255,255,255,.05); --surf:#171e2e; --ink:#eaf0fb; --mute:#9aa7bf;
  --line:#2a3550; --hl:#ffd84d; --hl-soft:#4a4217; --acc:#8fa8ff; --err:#ff8a80; --ok:#6fdc9a;}}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:var(--bg);
  background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);
  background-size:24px 24px;color:var(--ink);font-family:var(--sans);line-height:1.5}
.app{max-width:1180px;margin:0 auto;padding:32px 20px 48px;display:grid;grid-template-columns:230px 1fr;gap:28px}
header{grid-column:1/-1}
h1{margin:0;font-size:clamp(1.6rem,3.6vw,2.3rem);letter-spacing:-.03em;line-height:1.15}
header p{margin:6px 0 0;color:var(--mute);max-width:60ch}
nav{display:flex;flex-direction:column;gap:6px;align-self:start;position:sticky;top:20px}
nav button{display:grid;grid-template-columns:32px 1fr;gap:2px 10px;align-items:center;text-align:left;
  padding:10px 12px;border:1px solid transparent;border-radius:10px;background:transparent;color:var(--ink);
  font:inherit;cursor:pointer}
nav button:hover{background:var(--surf);border-color:var(--line)}
nav button[aria-selected=true]{background:var(--surf);border-color:var(--ink);box-shadow:3px 3px 0 var(--hl)}
nav .g{grid-row:span 2;width:32px;height:32px;display:grid;place-items:center;border-radius:8px;background:var(--hl);color:#14213d;font-weight:800}
nav b{font-size:.98rem}
nav small{color:var(--mute);font-size:.8rem}
button:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
main{min-width:0}
section[hidden]{display:none}
h2{margin:0 0 4px;font-size:1.5rem;letter-spacing:-.02em}
.lead{margin:0 0 18px;color:var(--mute);max-width:62ch}
.bench{display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:20px;align-items:start}
.panel{background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:18px}
.inputs{display:grid;gap:12px}
label{display:block;margin-bottom:3px;font-size:.88rem;font-weight:700}
label span{font-weight:400;color:var(--mute)}
input,select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:1rem var(--mono)}
select{font-family:var(--sans)}
.result{min-height:150px}
.big{margin:0;font:700 clamp(1.6rem,3.4vw,2.2rem)/1.2 var(--mono);word-break:break-all}
.msg{margin:0;font-weight:600}
.msg.err{color:var(--err)} .msg.hint{color:var(--mute);font-weight:400}
ol.steps{margin:14px 0 0;padding:0;list-style:none;counter-reset:s;display:grid;gap:8px}
ol.steps li{counter-increment:s;display:grid;grid-template-columns:24px 1fr;gap:10px;color:var(--mute)}
ol.steps li::before{content:counter(s);width:24px;height:24px;display:grid;place-items:center;border-radius:50%;
  background:var(--ink);color:var(--bg);font-size:.75rem;font-weight:800}
code{font-family:var(--mono);color:var(--ink)}
.viz{margin-top:20px}
.viz h3{margin:0 0 8px;font-size:1rem}
.triw{overflow:auto;padding:10px 4px;background:var(--surf);border:1px solid var(--line);border-radius:12px;max-height:420px}
.tri{display:grid;gap:4px;width:max-content;margin:0 auto}
.row{display:flex;justify-content:center;gap:4px}
.c{min-width:34px;padding:3px 6px;border-radius:6px;text-align:center;font:600 .9rem var(--mono);color:var(--mute)}
.c.par{background:var(--hl-soft);color:var(--ink)}
.c.sel{background:var(--hl);color:#14213d;outline:2px solid var(--ink);font-weight:800}
.leg{margin:8px 0 0;font-size:.85rem;color:var(--mute)}
.ohmbox{display:grid;grid-template-columns:minmax(180px,240px) 1fr;gap:20px;align-items:center}
.ohm path{fill:var(--surf);stroke:var(--ink);stroke-width:4;stroke-linejoin:round}
.ohm .d{fill:none}
.ohm circle{fill:var(--hl);opacity:0;transition:opacity .2s}
.ohm circle.on{opacity:1}
.ohm text{font:700 40px var(--sans);fill:var(--ink);text-anchor:middle}
.fm{display:flex;flex-wrap:wrap;gap:8px}
.fm span{padding:6px 10px;border:1px solid var(--line);border-radius:8px;font:600 .92rem var(--mono);background:var(--bg)}
.fm span.on{background:var(--hl);color:#14213d;border-color:var(--ink)}
.scale{position:relative;height:14px;margin:34px 8px 40px;border-radius:7px;background:linear-gradient(90deg,#4b7bec,#9ad0ff 35%,#ffd84d 65%,#e5533d)}
.mk{position:absolute;top:-6px;width:4px;height:26px;background:var(--ink);border-radius:2px;transition:left .25s}
.mk i{position:absolute;bottom:30px;left:50%;transform:translateX(-50%);padding:2px 8px;border-radius:6px;background:var(--ink);color:var(--bg);font:700 .82rem var(--mono);font-style:normal;white-space:nowrap}
.tk{position:absolute;top:20px;transform:translateX(-50%);font-size:.78rem;color:var(--mute);white-space:nowrap}
.conv{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.conv li{display:flex;justify-content:space-between;gap:10px;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);font-family:var(--mono)}
.conv b{font-size:1.15rem}
details{margin-top:28px;color:var(--mute);font-size:.9rem}
summary{cursor:pointer;font-weight:700;color:var(--ink)}
details li{margin-top:6px}
.row.wrap{flex-wrap:wrap;justify-content:flex-start}
.btn{padding:10px 14px;border:1px solid var(--ink);border-radius:10px;background:var(--surf);color:var(--ink);font:700 .95rem var(--sans);cursor:pointer;box-shadow:3px 3px 0 var(--hl)}
.btn:hover{background:var(--hl);color:#14213d}
.pl{display:grid;grid-template-columns:minmax(0,1fr) 84px 100px 40px;gap:8px;margin-bottom:8px;align-items:center}
.pl.hd{font-size:.82rem;font-weight:700;color:var(--mute);margin-bottom:4px}
.pl button{height:40px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font-size:1.1rem;cursor:pointer}
.pl button:hover{background:var(--hl-soft)}
#bg{margin-top:6px}
.emo{font-size:1.8rem;line-height:1.55;word-break:break-word;min-height:44px}
.emo:empty::before{content:"Sin resultados todavía";font:.95rem var(--sans);color:var(--mute)}
@media (max-width:820px){
  .app{grid-template-columns:1fr;gap:18px;padding:20px 14px 36px}
  nav{flex-direction:row;overflow-x:auto;position:static}
  nav button{flex:0 0 auto;grid-template-columns:32px auto}
  nav small{display:none} nav .g{grid-row:auto}
  .bench,.ohmbox{grid-template-columns:1fr}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<div class="app">
<header>
  <h1>Simulador de ejercicios de programación</h1>
  <p>Cambia los valores y el resultado se actualiza al instante, con el procedimiento y una representación visual.</p>
</header>

<nav role="tablist" aria-label="Ejercicios">
  <button role="tab" id="t-pascal" aria-controls="s-pascal" aria-selected="true"><span class="g">△</span><b>Triángulo de Pascal</b><small>Coeficiente C(n, k)</small></button>
  <button role="tab" id="t-ohm" aria-controls="s-ohm" aria-selected="false" tabindex="-1"><span class="g">ϟ</span><b>Ley de Ohm</b><small>Voltaje, corriente, resistencia</small></button>
  <button role="tab" id="t-temp" aria-controls="s-temp" aria-selected="false" tabindex="-1"><span class="g">°</span><b>Temperatura</b><small>°C, °F y K</small></button>
  <button role="tab" id="t-bum" aria-controls="s-bum" aria-selected="false" tabindex="-1"><span class="g">↶</span><b>Bumeranes</b><small>Patrones [a, b, a] en un array</small></button>
  <button role="tab" id="t-tt" aria-controls="s-tt" aria-selected="false" tabindex="-1"><span class="g">☽</span><b>Truco o Trato</b><small>Sustos y dulces de Halloween</small></button>
</nav>

<main>
<!-- PASCAL -->
<section id="s-pascal" role="tabpanel" aria-labelledby="t-pascal">
  <h2>Triángulo de Pascal</h2>
  <p class="lead">Cada número es la suma de los dos que tiene encima. El coeficiente de la fila n, posición k, es n! / (k!·(n − k)!).</p>
  <div class="bench">
    <div class="panel inputs">
      <div><label for="pn">Fila n <span>(0 a 30)</span></label><input id="pn" type="number" value="6" min="0" max="30" step="1"></div>
      <div><label for="pk">Posición k <span>(0 a n)</span></label><input id="pk" type="number" value="2" min="0" step="1"></div>
    </div>
    <div class="panel result" aria-live="polite" id="rp"></div>
  </div>
  <div class="viz"><h3>Triángulo hasta la fila n</h3><div class="triw"><div class="tri" id="tp"></div></div>
  <p class="leg">Amarillo fuerte: el coeficiente pedido. Amarillo suave: los dos números que se suman para obtenerlo.</p></div>
</section>

<!-- OHM -->
<section id="s-ohm" role="tabpanel" aria-labelledby="t-ohm" hidden>
  <h2>Ley de Ohm</h2>
  <p class="lead">Deja vacío el valor que quieras calcular y completa los otros dos.</p>
  <div class="bench">
    <div class="panel inputs">
      <div><label for="ov">Voltaje V <span>(voltios)</span></label><input id="ov" type="number" step="any" placeholder="vacío"></div>
      <div><label for="oi">Corriente I <span>(amperios)</span></label><input id="oi" type="number" step="any" value="2"></div>
      <div><label for="or">Resistencia R <span>(ohmios)</span></label><input id="or" type="number" step="any" value="6"></div>
    </div>
    <div class="panel result" aria-live="polite" id="ro"></div>
  </div>
  <div class="viz ohmbox">
    <svg class="ohm" viewBox="0 0 300 250" role="img" aria-label="Triángulo de Ohm: V arriba, I y R abajo">
      <path d="M150 14 L285 224 H15 Z"/>
      <path class="d" d="M73 135 H227 M150 135 V224"/>
      <circle id="h-V" cx="150" cy="88" r="38"/><circle id="h-I" cx="105" cy="178" r="32"/><circle id="h-R" cx="195" cy="178" r="32"/>
      <text x="150" y="104" style="font-size:52px">V</text><text x="105" y="193">I</text><text x="195" y="193">R</text>
    </svg>
    <div><h3>Fórmula que se usa</h3>
      <div class="fm"><span id="f-V">V = I · R</span><span id="f-I">I = V / R</span><span id="f-R">R = V / I</span></div>
      <p class="leg">La letra resaltada en el triángulo es la incógnita: tapa esa letra y lo que queda indica la operación.</p></div>
  </div>
</section>

<!-- TEMPERATURA -->
<section id="s-temp" role="tabpanel" aria-labelledby="t-temp" hidden>
  <h2>Temperatura</h2>
  <p class="lead">Las seis conversiones entre Celsius, Fahrenheit y Kelvin. Todo pasa primero por Celsius.</p>
  <div class="bench">
    <div class="panel inputs">
      <div><label for="tv">Valor</label><input id="tv" type="number" step="any" value="25"></div>
      <div><label for="tu">Unidad de origen</label><select id="tu"><option value="C">Celsius (°C)</option><option value="F">Fahrenheit (°F)</option><option value="K">Kelvin (K)</option></select></div>
    </div>
    <div class="panel result" aria-live="polite" id="rt"></div>
  </div>
  <div class="viz"><h3>Dónde cae en la escala de −50 a 150 °C</h3>
    <div class="panel"><div class="scale"><div class="mk" id="mk"><i id="mkl"></i></div>
      <span class="tk" style="left:25%">0 °C: el agua se congela</span><span class="tk" style="left:75%">100 °C: el agua hierve</span></div></div></div>
</section>

<!-- BUMERANES -->
<section id="s-bum" role="tabpanel" aria-labelledby="t-bum" hidden>
  <h2>Bumeranes</h2>
  <p class="lead">Un bumerán son 3 números seguidos donde el primero y el último son iguales y el segundo es diferente, como [2, 1, 2]. Se cuentan todos, incluso los que se solapan.</p>
  <div class="bench">
    <div class="panel inputs">
      <div><label for="ba">Array de enteros <span>(separados por comas)</span></label><input id="ba" type="text" value="2, 1, 2, 3, 3, 4, 2, 4" autocomplete="off" spellcheck="false"></div>
    </div>
    <div class="panel result" aria-live="polite" id="rb"></div>
  </div>
  <div class="viz"><h3>Array analizado</h3><div class="panel"><div class="row wrap" id="vb"></div>
  <p class="leg">Amarillo fuerte: el número del centro de cada bumerán. Amarillo suave: sus extremos.</p></div></div>
</section>

<!-- TRUCO O TRATO -->
<section id="s-tt" role="tabpanel" aria-labelledby="t-tt" hidden>
  <h2>Truco o Trato</h2>
  <p class="lead">Elige si piden truco o trato y agrega a las personas. El programa devuelve sustos o dulces aleatorios según las reglas del reto.</p>
  <div class="bench">
    <div class="panel inputs">
      <div><label for="tm">¿Qué piden?</label><select id="tm"><option value="truco">Truco (sustos)</option><option value="trato">Trato (dulces)</option></select></div>
      <button class="btn" id="bs" type="button">Sortear de nuevo</button>
      <div class="fm" id="rules"></div>
    </div>
    <div class="panel result" aria-live="polite" id="rtt"></div>
  </div>
  <div class="viz"><h3>Personas</h3><div class="panel">
    <div class="pl hd"><span>Nombre</span><span>Edad</span><span>Altura (cm)</span><span></span></div>
    <div id="gente"></div>
    <button class="btn" id="bg" type="button">+ Agregar persona</button></div></div>
  <div class="viz"><h3>Resultado</h3><div class="panel"><div class="emo" id="emo" role="img" aria-label="Sustos o dulces obtenidos"></div></div></div>
</section>

<details><summary>Errores de lógica corregidos respecto al código original</summary>
<ul>
<li>Pascal: se validan enteros no negativos y k ≤ n. Con factoriales normales el cálculo falla desde n ≈ 18; aquí se usa BigInt con producto incremental.</li>
<li>Ohm: se controla la división entre cero, las resistencias negativas y los casos con más o menos de un campo vacío.</li>
<li>Temperatura: solo existían 3 de las 6 conversiones. Ahora están todas y se rechaza lo que quede bajo el cero absoluto (−273.15 °C).</li>
</ul></details>
</main>
</div>

<script>
const $=id=>document.getElementById(id);
const fmt=x=>Number(x.toPrecision(10)).toString();
const steps=a=>'<ol class="steps">'+a.map(s=>'<li><span>'+s+'</span></li>').join('')+'</ol>';
const msg=(t,c)=>`<p class="msg ${c}">${t}</p>`;

/* Pestañas */
const tabs=[...document.querySelectorAll('[role=tab]')];
function show(t){tabs.forEach(b=>{const on=b===t;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;
  $(b.getAttribute('aria-controls')).hidden=!on;});t.focus();}
tabs.forEach((b,i)=>{b.onclick=()=>show(b);
  b.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
    if(d){e.preventDefault();show(tabs[(i+d+tabs.length)%tabs.length]);}};});

/* Pascal */
function fila(n){const f=[1n];for(let j=1;j<=n;j++)f.push(f[j-1]*BigInt(n-j+1)/BigInt(j));return f;}
function pascal(){
  const r=$('rp'),t=$('tp');t.innerHTML='';
  const nv=$('pn').value.trim(),kv=$('pk').value.trim(),n=Number(nv),k=Number(kv);
  if(nv===''||kv===''){r.innerHTML=msg('Escribe n y k.','hint');return;}
  if(!Number.isInteger(n)||!Number.isInteger(k)||n<0||k<0){r.innerHTML=msg('n y k deben ser enteros no negativos.','err');return;}
  if(n>30){r.innerHTML=msg('Usa n hasta 30 para poder mostrar el triángulo.','err');return;}
  if(k>n){r.innerHTML=msg(`k no puede ser mayor que n (k = ${k}, n = ${n}).`,'err');return;}
  const c=fila(n)[k];
  r.innerHTML=`<p class="big">C(${n}, ${k}) = ${c}</p>`+steps([
    `Identificar n = ${n} y k = ${k}.`,
    `Aplicar la fórmula: <code>${n}! / (${k}! · ${n-k}!)</code>.`,
    `Calcular el resultado: <code>${c}</code>.`]);
  for(let i=0;i<=n;i++){const d=document.createElement('div');d.className='row';
    fila(i).forEach((v,j)=>{const s=document.createElement('span');s.className='c';
      if(i===n&&j===k)s.classList.add('sel');
      else if(i===n-1&&(j===k-1||j===k))s.classList.add('par');
      s.textContent=v;d.appendChild(s);});t.appendChild(d);}
}
['pn','pk'].forEach(id=>$(id).oninput=pascal);

/* Ohm */
function ohm(){
  const r=$('ro');
  ['V','I','R'].forEach(x=>{$('h-'+x).classList.remove('on');$('f-'+x).classList.remove('on');});
  const raw=['ov','oi','or'].map(id=>$(id).value.trim());
  const vac=raw.filter(x=>x==='').length;
  if(vac===0){r.innerHTML=msg('Vacía el campo que quieras calcular.','hint');return;}
  if(vac>1){r.innerHTML=msg('Completa dos valores para calcular el tercero.','hint');return;}
  const [V,I,R]=raw.map(x=>x===''?null:Number(x));
  if([V,I,R].some(x=>x!==null&&!Number.isFinite(x))){r.innerHTML=msg('Hay un valor no válido.','err');return;}
  if(R!==null&&R<0){r.innerHTML=msg('La resistencia no puede ser negativa.','err');return;}
  let u,out,form,sub,unit;
  if(V===null){u='V';out=I*R;form='V = I · R';sub=`V = ${I} · ${R}`;unit='V';}
  else if(I===null){u='I';
    if(R===0){r.innerHTML=msg('No se puede dividir entre R = 0.','err');return;}
    out=V/R;form='I = V / R';sub=`I = ${V} / ${R}`;unit='A';}
  else{u='R';
    if(I===0){r.innerHTML=msg('No se puede dividir entre I = 0.','err');return;}
    out=V/I;
    if(out<0){r.innerHTML=msg('V e I tienen signos opuestos: la resistencia sería negativa.','err');return;}
    form='R = V / I';sub=`R = ${V} / ${I}`;unit='Ω';}
  $('h-'+u).classList.add('on');$('f-'+u).classList.add('on');
  r.innerHTML=`<p class="big">${u} = ${fmt(out)} ${unit}</p>`+steps([
    `Buscas ${u}: <code>${form}</code>.`,`Sustituir: <code>${sub}</code>.`,`Calcular: <code>${fmt(out)} ${unit}</code>.`]);
}
['ov','oi','or'].forEach(id=>$(id).oninput=ohm);

/* Temperatura */
const aC=(v,u)=>u==='C'?v:u==='F'?(v-32)*5/9:v-273.15;
const deC=(c,u)=>u==='C'?c:u==='F'?c*9/5+32:c+273.15;
const nom={C:'°C',F:'°F',K:'K'};
function temp(){
  const r=$('rt'),raw=$('tv').value.trim(),u=$('tu').value,v=Number(raw);
  if(raw===''||!Number.isFinite(v)){r.innerHTML=msg('Escribe un valor numérico.','hint');return;}
  const c=aC(v,u);
  if(c<-273.15-1e-9){r.innerHTML=msg('Eso está por debajo del cero absoluto (−273.15 °C).','err');return;}
  const dest=['C','F','K'].filter(x=>x!==u);
  r.innerHTML='<ul class="conv">'+dest.map(x=>`<li><span>${fmt(v)} ${nom[u]} →</span><b>${fmt(deC(c,x))} ${nom[x]}</b></li>`).join('')+'</ul>'
   +steps([`Convertir a Celsius: <code>${fmt(c)} °C</code>.`,'Aplicar la fórmula del destino.']);
  const p=Math.max(0,Math.min(100,(c+50)/200*100));
  $('mk').style.left=`calc(${p}% - 2px)`;$('mkl').textContent=fmt(c)+' °C'+(c<-50||c>150?' (fuera de escala)':'');
}
['tv','tu'].forEach(id=>$(id).oninput=temp);


/* Bumeranes */
function bum(){
  const r=$('rb'),v=$('vb');v.innerHTML='';
  const raw=$('ba').value.trim();
  if(raw===''){r.innerHTML=msg('Escribe algunos números separados por comas.','hint');return;}
  const a=raw.split(/[\s,;]+/).filter(Boolean).map(Number);
  if(a.some(x=>!Number.isInteger(x))){r.innerHTML=msg('Usa solo números enteros separados por comas.','err');return;}
  if(a.length>200){r.innerHTML=msg('Usa hasta 200 números.','err');return;}
  const hits=[];
  for(let i=0;i+2<a.length;i++) if(a[i]===a[i+2]&&a[i]!==a[i+1]) hits.push(i);
  const n=hits.length,mid=new Set(hits.map(i=>i+1)),ext=new Set(hits.flatMap(i=>[i,i+2]));
  a.forEach((x,i)=>{const c=document.createElement('span');c.className='c';
    if(mid.has(i))c.classList.add('sel');else if(ext.has(i))c.classList.add('par');
    c.textContent=x;c.title='Posición '+(i+1);v.appendChild(c);});
  r.innerHTML=`<p class="big">${n} ${n===1?'bumerán':'bumeranes'}</p>`
   +(n?'<ul class="conv" style="margin-top:12px">'+hits.map(i=>`<li><span>Posiciones ${i+1} a ${i+3}</span><b>[${a[i]}, ${a[i+1]}, ${a[i+2]}]</b></li>`).join('')+'</ul>':'')
   +steps(['Recorrer el array en ventanas de 3 números seguidos.','Comprobar que el primero y el último son iguales y el del medio es distinto.',`Contar los que cumplen: <code>${n}</code>.`]);
}
$('ba').oninput=bum;

/* Truco o Trato */
const esc=t=>t.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const SUSTOS=['🎃','👻','💀','🕷️','🕸️','🦇'],DULCES=['🍰','🍓','🍬','🍭','🍪','🍫','🧁','🍩'];
const letras=n=>(n.match(/\p{L}/gu)||[]).length;
let gente=[{n:'Ana',e:'8',a:'140'},{n:'Luis',e:'12',a:'160'}];
function filas(){
  const g=$('gente');g.innerHTML='';
  gente.forEach((p,i)=>{
    const d=document.createElement('div');d.className='pl';
    [['n','text','Nombre'],['e','number','Edad'],['a','number','Altura en cm']].forEach(([k,t,l])=>{
      const inp=document.createElement('input');inp.type=t;inp.value=p[k];inp.setAttribute('aria-label',l+' de la persona '+(i+1));
      if(t==='number'){inp.min=0;inp.step=1;}
      inp.oninput=()=>{p[k]=inp.value;truco();};d.appendChild(inp);});
    const b=document.createElement('button');b.type='button';b.textContent='×';b.setAttribute('aria-label','Quitar persona '+(i+1));
    b.onclick=()=>{gente.splice(i,1);filas();truco();};d.appendChild(b);g.appendChild(d);});
}
function truco(){
  const r=$('rtt'),emo=$('emo'),modo=$('tm').value,sus=modo==='truco';
  $('rules').innerHTML=(sus?['1 susto cada 2 letras del nombre','2 sustos si la edad es par','3 sustos cada 100 cm de altura entre todos']
    :['1 dulce por letra del nombre','1 dulce cada 3 años (máx. 10 años)','2 dulces cada 50 cm (máx. 150 cm)']).map(t=>`<span>${t}</span>`).join('');
  emo.textContent='';
  const err=t=>{r.innerHTML=msg(t,'err');};
  if(!gente.length){r.innerHTML=msg('Agrega al menos una persona.','hint');return;}
  const ps=[];
  for(const [i,p] of gente.entries()){
    const nom=p.n.trim(),e=Number(p.e),a=Number(p.a);
    if(letras(nom)===0)return err(`Persona ${i+1}: escribe un nombre con letras.`);
    if(p.e.trim()===''||!Number.isInteger(e)||e<0)return err(`Persona ${i+1}: la edad debe ser un entero no negativo.`);
    if(p.a.trim()===''||!Number.isFinite(a)||a<=0)return err(`Persona ${i+1}: la altura debe ser un número mayor que 0.`);
    ps.push({nom,l:letras(nom),e,a});
  }
  let det,total;
  if(sus){
    const alt=Math.floor(ps.reduce((t,p)=>t+p.a,0)/100)*3;
    det=ps.map(p=>({nom:p.nom,c:Math.floor(p.l/2)+(p.e%2===0?2:0)}));
    total=det.reduce((t,d)=>t+d.c,0)+alt;
    if(alt)det.push({nom:'Altura de todos',c:alt});
  }else{
    det=ps.map(p=>({nom:p.nom,c:p.l+Math.floor(Math.min(p.e,10)/3)+2*Math.floor(Math.min(p.a,150)/50)}));
    total=det.reduce((t,d)=>t+d.c,0);
  }
  const pool=sus?SUSTOS:DULCES;
  emo.textContent=Array.from({length:total},()=>pool[Math.floor(Math.random()*pool.length)]).join(' ');
  const un=sus?['susto','sustos']:['dulce','dulces'];
  r.innerHTML=`<p class="big">${total} ${total===1?un[0]:un[1]}</p><ul class="conv" style="margin-top:12px">`
   +det.map(d=>`<li><span>${esc(d.nom)}</span><b>${d.c}</b></li>`).join('')+'</ul>'
   +steps(['Aplicar las reglas de '+(sus?'truco':'trato')+' a cada persona.','Sumar lo de todas (en truco, la altura se suma entre todos).',`Sortear ${total} ${total===1?un[0]:un[1]} al azar: <code>${total}</code>.`]);
}
$('tm').onchange=truco;$('bs').onclick=truco;
$('bg').onclick=()=>{gente.push({n:'',e:'',a:''});filas();truco();};

pascal();ohm();temp();bum();filas();truco();
</script>
</body>
</html>
