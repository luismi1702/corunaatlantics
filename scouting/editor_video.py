"""Editor de clips: dibujar círculos, flechas y texto encima de un vídeo en momentos concretos
y bajar el vídeo ya dibujado (MP4) para mandarlo por WhatsApp.

Es la versión en vídeo de capturas-phoenix/pizarra.html. Los clips van incrustados en base64
porque, abierto desde file://, Chrome no deja grabar un lienzo con un vídeo de otro archivo.

Uso:  python scouting/editor_video.py partidos/clips-j1 "J1 Towers"
Lee los .mp4 de las subcarpetas (ataque/, defensa/...) y escribe editor.html en esa carpeta.
"""
import base64, json, sys
from pathlib import Path

carpeta = Path(__file__).parent / sys.argv[1]
nombre = sys.argv[2] if len(sys.argv) > 2 else carpeta.name
clips = []
for f in sorted(carpeta.rglob('*.mp4'), key=lambda p: (p.parent.name, p.name)):
    grupo = f.parent.name if f.parent != carpeta else ''
    clips.append({'g': grupo, 'n': f.stem,
                  'd': 'data:video/mp4;base64,' + base64.b64encode(f.read_bytes()).decode()})
if not clips:
    sys.exit('No hay clips en ' + str(carpeta))

HTML = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Editor de clips · __NOMBRE__</title>
<style>
  :root{--ink:#040d12;--teal:#4ECDC4;--gold:#D4A843}
  *{box-sizing:border-box}
  body{margin:0;background:var(--ink);color:#e8f1f2;font:15px/1.3 system-ui,sans-serif;display:flex;height:100vh}
  aside{width:210px;overflow-y:auto;border-right:1px solid #1d2b33;padding:8px}
  aside h3{margin:10px 8px 4px;font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--teal)}
  aside button{display:block;width:100%;text-align:left;background:none;border:0;color:#cfe;padding:5px 8px;border-radius:6px;cursor:pointer;font:inherit}
  aside button:hover{background:#12222b}
  aside button.on{background:var(--teal);color:var(--ink);font-weight:600}
  aside .hecho{color:var(--gold)}
  main{flex:1;display:flex;flex-direction:column;min-width:0}
  .bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:8px;border-bottom:1px solid #1d2b33}
  .bar button{background:#12222b;color:#e8f1f2;border:1px solid #24363f;border-radius:6px;padding:6px 10px;cursor:pointer;font:inherit}
  .bar button.on{background:var(--teal);color:var(--ink);border-color:var(--teal);font-weight:600}
  .bar .sep{width:1px;height:26px;background:#24363f;margin:0 4px}
  .col{width:26px;height:26px;border-radius:50%;border:2px solid #24363f;cursor:pointer;padding:0!important}
  .col.on{border-color:#fff;outline:2px solid var(--teal)}
  .bar input[type=text]{background:#0b1820;color:#fff;border:1px solid #24363f;border-radius:6px;padding:6px;width:140px;font:inherit}
  .bar input[type=number]{background:#0b1820;color:#fff;border:1px solid #24363f;border-radius:6px;padding:5px;width:58px;font:inherit}
  #bajar{background:var(--gold);color:var(--ink);border-color:var(--gold);font-weight:700}
  .lienzo{flex:1;overflow:auto;display:flex;align-items:flex-start;justify-content:center;padding:10px;min-height:0}
  canvas{max-width:100%;max-height:100%;cursor:crosshair;box-shadow:0 0 0 1px #24363f}
  .tl{padding:6px 10px 4px;border-top:1px solid #1d2b33}
  .ctrl{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
  .ctrl button{background:#12222b;color:#e8f1f2;border:1px solid #24363f;border-radius:6px;padding:6px 10px;cursor:pointer;font:inherit;min-width:40px}
  .ctrl button.on{background:var(--teal);color:var(--ink)}
  #tiempo{font-variant-numeric:tabular-nums;min-width:110px;color:var(--teal);font-weight:600}
  .pista{position:relative;height:34px;margin-top:6px;background:#0b1820;border:1px solid #24363f;border-radius:6px;cursor:pointer}
  .pista .cab{position:absolute;top:-3px;bottom:-3px;width:2px;background:#fff;pointer-events:none}
  .pista .seg{position:absolute;height:12px;border-radius:4px;opacity:.9;cursor:grab;box-shadow:inset 6px 0 0 #0004,inset -6px 0 0 #0004}
  .pista .pau{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(45deg,#ffffff33 0 4px,transparent 4px 8px);border-left:2px solid #fff}
  .marcas{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;min-height:28px}
  .marcas span{background:#12222b;border:1px solid #24363f;border-radius:14px;padding:3px 4px 3px 10px;font-size:13px;display:flex;gap:6px;align-items:center;cursor:pointer}
  .marcas span b{display:inline-block;width:10px;height:10px;border-radius:50%}
  .marcas span button{background:none;border:0;color:#f88;cursor:pointer;font-size:15px;padding:0 6px}
  .marcas span button.aqui{color:var(--teal);font-size:12px;border:1px solid #24363f;border-radius:10px;padding:1px 6px}
  .marcas span input{background:#0b1820;color:#fff;border:1px solid #24363f;border-radius:5px;padding:2px 4px;width:54px;font:inherit}
  .ayuda{font-size:13px;color:#8aa;padding:2px 10px 8px}
  #aviso{position:fixed;inset:0;background:#000c;display:none;align-items:center;justify-content:center;font-size:20px;z-index:9}
</style>
</head>
<body>
<aside id="lista"></aside>
<main>
  <div class="bar">
    <button data-t="circulo" class="on" title="Arrastra desde el centro">Círculo</button>
    <button data-t="flecha" title="Arrastra: flecha recta">Flecha</button>
    <button data-t="ruta" title="Trazo libre que acaba en flecha">Ruta</button>
    <button data-t="x" title="Clic: una X">X</button>
    <button data-t="texto" title="Escribe el texto y haz clic donde va">Texto</button>
    <input type="text" id="txt" placeholder="texto a poner">
    <span class="sep"></span>
    <span id="cols"></span>
    <span class="sep"></span>
    <label>Grosor <input type="range" id="gro" min="2" max="14" value="6"></label>
    <span class="sep"></span>
    <label title="Cuántos segundos se ve cada dibujo nuevo">Se ve <input type="number" id="dur" min="0.3" max="10" step="0.5" value="2"> s</label>
    <span class="sep"></span>
    <button id="congelar" title="En el vídeo bajado, la imagen se para aquí este tiempo">Congelar aquí</button>
    <label><input type="number" id="pdur" min="0.5" max="10" step="0.5" value="2"> s</label>
    <span class="sep"></span>
    <button id="deshacer" title="Ctrl+Z">Deshacer</button>
    <button id="bajar">Bajar vídeo</button>
  </div>
  <div class="lienzo"><canvas id="cv"></canvas></div>
  <div class="tl">
    <div class="ctrl">
      <button id="play" title="Espacio">▶</button>
      <button id="atras" title="← : un fotograma atrás">◀ 1</button>
      <button id="adel" title="→ : un fotograma adelante">1 ▶</button>
      <button id="lenta" title="Ver a media velocidad (el vídeo bajado va a velocidad normal)">Cámara lenta</button>
      <span id="tiempo">0,0 s</span>
      <span style="color:#8aa;font-size:13px">Cada dibujo tiene su barra: arrástrala para moverlo y tira de sus bordes para alargarlo o acortarlo. Abajo puedes escribir los segundos exactos</span>
    </div>
    <div class="pista" id="pista"><div class="cab" id="cab"></div></div>
    <div class="marcas" id="marcas"></div>
  </div>
  <div class="ayuda">Para el vídeo en el momento que quieras, elige herramienta y dibuja encima: el dibujo aparece en ese segundo y se ve el tiempo que pongas en «Se ve». «Congelar aquí» para la imagen unos segundos en el vídeo bajado, para que dé tiempo a verlo. Lo dibujado se queda guardado en este navegador. «Bajar vídeo» lo graba en tiempo real (tarda lo que dura el clip) y lo deja en Descargas.</div>
</main>
<div id="aviso"></div>
<video id="vid" muted playsinline preload="auto" style="display:none"></video>
<script>
const CLIPS=__CLIPS__;
const COLS=["#D4A843","#4ECDC4","#ff3b3b","#ffffff","#ffe600","#3b8bff"];
const cv=document.getElementById('cv'),cx=cv.getContext('2d'),vid=document.getElementById('vid');
let idx=0,ed={f:[],p:[]},tool='circulo',color=COLS[0],actual=null,grabando=false;
const clave=n=>'editor-video:'+n;
const cargar=n=>{try{const o=JSON.parse(localStorage.getItem(clave(n))||'null');return o&&o.f?o:{f:[],p:[]}}catch(e){return{f:[],p:[]}}};
const guardar=()=>{localStorage.setItem(clave(CLIPS[idx].n),JSON.stringify(ed));pintarLista();pintarPista()};
const fmt=t=>t.toFixed(1).replace('.',',')+' s';
const etiq=n=>{const m=n.match(/(\d+)_(\d+)s(\d)/);return m?`${m[1]}:${m[2]},${m[3]}`:n};

function pintarLista(){const l=document.getElementById('lista');l.innerHTML='';let g=null;
  CLIPS.forEach((c,i)=>{if(c.g!==g){g=c.g;if(g){const h=document.createElement('h3');h.textContent=g;l.appendChild(h)}}
    const b=document.createElement('button');const e=cargar(c.n);
    b.innerHTML=etiq(c.n)+(e.f.length||e.p.length?' <span class="hecho">●</span>':'');
    if(i==idx)b.className='on';b.onclick=()=>abrir(i);l.appendChild(b)})}
function abrir(i){if(grabando)return;idx=(i+CLIPS.length)%CLIPS.length;ed=cargar(CLIPS[idx].n);
  vid.pause();vid.src=CLIPS[idx].d;vid.onloadedmetadata=()=>{cv.width=vid.videoWidth;cv.height=vid.videoHeight;vid.currentTime=0;pintarPista()};
  pintarLista();document.querySelector('aside .on')?.scrollIntoView({block:'nearest'})}

function punta(a,b,w){const ang=Math.atan2(b[1]-a[1],b[0]-a[0]),L=w*4;cx.beginPath();cx.moveTo(b[0],b[1]);
  cx.lineTo(b[0]-L*Math.cos(ang-0.45),b[1]-L*Math.sin(ang-0.45));
  cx.lineTo(b[0]-L*Math.cos(ang+0.45),b[1]-L*Math.sin(ang+0.45));cx.closePath();cx.fill()}
function forma(f){cx.save();cx.shadowColor='rgba(0,0,0,.6)';cx.shadowBlur=f.w*1.5;
  cx.strokeStyle=cx.fillStyle=f.c;cx.lineWidth=f.w;cx.lineCap=cx.lineJoin='round';const p=f.p;
  if(f.t=='texto'){cx.font=`700 ${f.w*7}px system-ui`;cx.lineWidth=f.w*1.2;cx.strokeStyle='#000';
    cx.strokeText(f.s,p[0][0],p[0][1]);cx.fillText(f.s,p[0][0],p[0][1])}
  else if(f.t=='x'){const r=f.w*3,[x,y]=p[0];cx.beginPath();cx.moveTo(x-r,y-r);cx.lineTo(x+r,y+r);cx.moveTo(x+r,y-r);cx.lineTo(x-r,y+r);cx.stroke()}
  else if(p.length>1){
    if(f.t=='circulo'){const rx=Math.abs(p[1][0]-p[0][0])||1,ry=Math.abs(p[1][1]-p[0][1])||1;
      const r=Math.hypot(rx,ry);cx.beginPath();cx.ellipse(p[0][0],p[0][1],r,r*0.55,0,0,7);cx.stroke()}
    else{const pts=f.t=='flecha'?[p[0],p[p.length-1]]:p;cx.beginPath();cx.moveTo(...pts[0]);pts.slice(1).forEach(q=>cx.lineTo(...q));cx.stroke();
      let k=pts.length-2;const e=pts[pts.length-1];while(k>0&&Math.hypot(e[0]-pts[k][0],e[1]-pts[k][1])<f.w*4)k--;punta(pts[k],e,f.w)}}
  cx.restore()}
const visible=(f,t)=>t>=f.t0-0.02&&t<f.t0+f.d;
function dibujar(){if(!cv.width)return;cx.drawImage(vid,0,0,cv.width,cv.height);const t=vid.currentTime;
  ed.f.forEach(f=>{if(visible(f,t))forma(f)});if(actual)forma(actual);
  document.getElementById('tiempo').textContent=fmt(t)+' / '+fmt(vid.duration||0);
  document.getElementById('cab').style.left=(vid.duration?t/vid.duration*100:0)+'%'}
(function bucle(){dibujar();requestAnimationFrame(bucle)})();

const D=()=>vid.duration||8;
const nom={circulo:'Círculo',flecha:'Flecha',ruta:'Ruta',x:'X',texto:'Texto'};
const red=v=>Math.round(v*10)/10;
function guardarSolo(){localStorage.setItem(clave(CLIPS[idx].n),JSON.stringify(ed))}
// Barras de la pista: una fila por dibujo. Arrastrar el centro la mueve; los bordes cambian inicio o final.
function pintarSegs(){const pi=document.getElementById('pista');pi.querySelectorAll('.seg,.pau').forEach(e=>e.remove());
  const filas=ed.f.length;pi.style.height=Math.max(34,filas*16+8)+'px';
  ed.f.forEach((f,i)=>{const s=document.createElement('div');s.className='seg';s.style.background=f.c;
    const colocar=()=>{s.style.left=f.t0/D()*100+'%';s.style.width=Math.max(0.8,Math.min(f.d,D()-f.t0)/D()*100)+'%'};colocar();s.style.top=(4+i*16)+'px';
    s.title=nom[f.t]+': arrastra para moverlo, o tira de un borde para alargarlo o acortarlo';
    s.onpointerdown=e=>{e.stopPropagation();vid.pause();const r=pi.getBoundingClientRect(),sr=s.getBoundingClientRect();
      const modo=e.clientX-sr.left<8?'ini':sr.right-e.clientX<8?'fin':'mover';const x0=e.clientX,a0=f.t0,d0=f.d;
      s.setPointerCapture(e.pointerId);
      s.onpointermove=ev=>{const dt=(ev.clientX-x0)/r.width*D();
        if(modo=='mover'){f.t0=red(Math.max(0,Math.min(D()-0.1,a0+dt)));vid.currentTime=f.t0}
        else if(modo=='fin'){f.d=red(Math.max(0.1,d0+dt));vid.currentTime=Math.min(D(),f.t0+f.d)-0.01}
        else{const fin=a0+d0;f.t0=red(Math.max(0,Math.min(fin-0.1,a0+dt)));f.d=red(fin-f.t0);vid.currentTime=f.t0}
        colocar()};
      s.onpointerup=()=>{s.onpointermove=s.onpointerup=null;guardarSolo();pintarMarcas()}};
    pi.appendChild(s)});
  ed.p.forEach(p=>{const s=document.createElement('div');s.className='pau';s.style.left=p.t/D()*100+'%';s.style.width='8px';pi.appendChild(s)})}
// Fichas de abajo: inicio y duración se escriben a mano; «empieza aquí» / «acaba aquí» usan el punto donde está el vídeo.
function campo(val,fn,tit){const n=document.createElement('input');n.type='number';n.step='0.1';n.min='0';n.value=val;n.title=tit;
  n.onclick=e=>e.stopPropagation();n.onchange=()=>{const v=parseFloat(n.value);if(!isNaN(v)){fn(v);guardarSolo();pintarSegs()}};return n}
function boton(txt,tit,fn,cls){const b=document.createElement('button');b.textContent=txt;b.title=tit;if(cls)b.className=cls;
  b.onclick=e=>{e.stopPropagation();fn()};return b}
function pintarMarcas(){const m=document.getElementById('marcas');m.innerHTML='';
  ed.f.map((f,i)=>({f,i})).sort((a,b)=>a.f.t0-b.f.t0).forEach(({f,i})=>{const s=document.createElement('span');
    s.innerHTML=`<b style="background:${f.c}"></b>${nom[f.t]}${f.s?' «'+f.s+'»':''} · desde`;
    s.appendChild(campo(f.t0,v=>{f.t0=red(Math.max(0,Math.min(D(),v)))},'Segundo en que aparece'));
    s.append(' s · dura');
    s.appendChild(campo(f.d,v=>{f.d=red(Math.max(0.1,v))},'Segundos que se ve'));
    s.append(' s');
    s.appendChild(boton('⇤ aquí','Que empiece donde está ahora el vídeo (mantiene el final)',()=>{const fin=f.t0+f.d,t=red(vid.currentTime);
      f.t0=Math.min(t,fin-0.1);f.d=red(fin-f.t0);guardar()},'aqui'));
    s.appendChild(boton('aquí ⇥','Que acabe donde está ahora el vídeo',()=>{const t=vid.currentTime;
      if(t<=f.t0){f.t0=red(t);}f.d=red(Math.max(0.1,t-f.t0));guardar()},'aqui'));
    s.appendChild(boton('✕','Borrar',()=>{ed.f.splice(i,1);guardar()}));
    s.onclick=()=>{vid.pause();vid.currentTime=f.t0};m.appendChild(s)});
  ed.p.forEach((p,i)=>{const s=document.createElement('span');s.append('⏸ Congelar en ');
    s.appendChild(campo(p.t,v=>{p.t=red(Math.max(0,Math.min(D(),v)));ed.p.sort((a,b)=>a.t-b.t)},'Segundo en que se para'));
    s.append(' s · durante');s.appendChild(campo(p.d,v=>{p.d=red(Math.max(0.1,v))},'Segundos parado'));s.append(' s');
    s.appendChild(boton('✕','Borrar',()=>{ed.p.splice(i,1);guardar()}));
    s.onclick=()=>{vid.pause();vid.currentTime=p.t};m.appendChild(s)})}
function pintarPista(){pintarSegs();pintarMarcas()}

const pos=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)*cv.width/r.width,(e.clientY-r.top)*cv.height/r.height]};
const grosor=()=>+document.getElementById('gro').value*cv.width/1600;
const nueva=(t,p,s)=>({t,c:color,w:grosor(),p,s,t0:+vid.currentTime.toFixed(2),d:+document.getElementById('dur').value||2});
cv.onpointerdown=e=>{if(grabando)return;vid.pause();const p=pos(e);
  if(tool=='x'){ed.f.push(nueva('x',[p]));guardar();return}
  if(tool=='texto'){const s=document.getElementById('txt').value.trim();if(!s){document.getElementById('txt').focus();return}
    ed.f.push(nueva('texto',[p],s));guardar();return}
  actual=nueva(tool,[p]);cv.setPointerCapture(e.pointerId)};
cv.onpointermove=e=>{if(!actual)return;const p=pos(e);if(actual.t=='ruta')actual.p.push(p);else actual.p=[actual.p[0],p]};
cv.onpointerup=()=>{if(!actual)return;if(actual.p.length>1)ed.f.push(actual);actual=null;guardar()};

document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{tool=b.dataset.t;
  document.querySelectorAll('[data-t]').forEach(x=>x.classList.toggle('on',x==b))});
const cols=document.getElementById('cols');
COLS.forEach((c,i)=>{const b=document.createElement('button');b.className='col'+(i?'':' on');b.style.background=c;
  b.onclick=()=>{color=c;cols.querySelectorAll('.col').forEach(x=>x.classList.toggle('on',x==b))};cols.appendChild(b)});
const deshacer=()=>{ed.f.pop();guardar()};
document.getElementById('deshacer').onclick=deshacer;
document.getElementById('congelar').onclick=()=>{vid.pause();const t=+vid.currentTime.toFixed(2);
  ed.p=ed.p.filter(p=>Math.abs(p.t-t)>0.05);ed.p.push({t,d:+document.getElementById('pdur').value||2});ed.p.sort((a,b)=>a.t-b.t);guardar()};
const play=()=>{if(grabando)return;if(vid.paused){if(vid.ended||vid.currentTime>=vid.duration-0.05)vid.currentTime=0;vid.play()}else vid.pause()};
document.getElementById('play').onclick=play;
vid.onplay=vid.onpause=()=>document.getElementById('play').textContent=vid.paused?'▶':'❚❚';
const paso=d=>{vid.pause();vid.currentTime=Math.max(0,Math.min(vid.duration,vid.currentTime+d/30))};
document.getElementById('atras').onclick=()=>paso(-1);document.getElementById('adel').onclick=()=>paso(1);
document.getElementById('lenta').onclick=e=>{vid.playbackRate=vid.playbackRate==1?0.5:1;e.target.classList.toggle('on',vid.playbackRate<1)};
document.getElementById('pista').onpointerdown=e=>{const r=e.currentTarget.getBoundingClientRect();vid.pause();
  vid.currentTime=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))*vid.duration};
document.addEventListener('keydown',e=>{if(e.target.tagName=='INPUT')return;
  if(e.ctrlKey&&e.key=='z'){e.preventDefault();deshacer()}
  if(e.key==' '){e.preventDefault();play()}
  if(e.key=='ArrowRight')paso(1);if(e.key=='ArrowLeft')paso(-1);
  if(e.key=='ArrowDown'){e.preventDefault();abrir(idx+1)}if(e.key=='ArrowUp'){e.preventDefault();abrir(idx-1)}});

// Bajar: graba el lienzo en tiempo real, parando donde haya «Congelar aquí».
document.getElementById('bajar').onclick=async()=>{if(grabando)return;
  const tipos=['video/mp4;codecs=avc1.42E01E','video/mp4','video/webm;codecs=vp9','video/webm'];
  const tipo=tipos.find(t=>MediaRecorder.isTypeSupported(t));const ext=tipo.startsWith('video/mp4')?'mp4':'webm';
  grabando=true;const av=document.getElementById('aviso');av.style.display='flex';av.textContent='Grabando el vídeo… no toques nada';
  vid.pause();vid.playbackRate=1;document.getElementById('lenta').classList.remove('on');
  vid.currentTime=0;await new Promise(r=>vid.onseeked=()=>{vid.onseeked=null;r()});
  const st=cv.captureStream(30),rec=new MediaRecorder(st,{mimeType:tipo,videoBitsPerSecond:5e6}),trozos=[];
  rec.ondataavailable=e=>e.data.size&&trozos.push(e.data);
  const fin=new Promise(r=>rec.onstop=r);rec.start(200);
  const pend=ed.p.map(p=>({...p})).sort((a,b)=>a.t-b.t);
  await vid.play();
  let ult=-1,quieto=0;
  await new Promise(r=>{const vig=()=>{if(vid.ended){r();return}
      // a veces el vídeo se queda clavado en los últimos fotogramas sin llegar a «ended»
      if(!vid.paused){if(vid.currentTime===ult){if(++quieto>45&&vid.currentTime>vid.duration-0.6){r();return}}else{ult=vid.currentTime;quieto=0}}
      const p=pend[0];if(p&&vid.currentTime>=p.t-0.03){pend.shift();vid.pause();vid.currentTime=p.t;
        setTimeout(()=>{vid.play();requestAnimationFrame(vig)},p.d*1000);return}
      requestAnimationFrame(vig)};vig()});
  await new Promise(r=>setTimeout(r,300));rec.stop();await fin;
  const a=document.createElement('a');a.download=CLIPS[idx].n+'_dibujado.'+ext;a.href=URL.createObjectURL(new Blob(trozos,{type:tipo}));a.click();
  av.textContent='Hecho: '+a.download+' en Descargas'+(ext=='webm'?' (este Chrome no graba MP4: dímelo y lo paso a MP4)':'');
  setTimeout(()=>{av.style.display='none'},2500);grabando=false};
abrir(0);
</script>
</body>
</html>'''

out = carpeta / 'editor.html'
out.write_text(HTML.replace('__NOMBRE__', nombre).replace('__CLIPS__', json.dumps(clips)), encoding='utf-8')
print(out, len(clips), 'clips', round(out.stat().st_size / 1e6, 1), 'MB')
