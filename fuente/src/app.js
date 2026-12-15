/* Estudio CAR · CNSC — motor de la app (vanilla JS, sin dependencias) */
(function(){
'use strict';
const DATA = window.__DATA__;
const APPV = DATA.meta.version;

/* ---------- utilidades ---------- */
const $ = (s, r=document) => r.querySelector(s);
const esc = s => String(s==null?'':s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad = n => String(n).padStart(2,'0');
const dstr = d => d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
const today = () => dstr(new Date());
const parseD = s => { const [y,m,d] = s.split('-').map(Number); return new Date(y, m-1, d); };
const addDays = (s, n) => { const d = parseD(s); d.setDate(d.getDate()+n); return dstr(d); };
const diffDays = (a, b) => Math.round((parseD(b) - parseD(a)) / 86400000);
const now = () => Date.now();
const clamp = (x,a,b) => Math.max(a, Math.min(b, x));
const shuffle = a => { a = a.slice(); for (let i=a.length-1;i>0;i--){ const j = Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; };
const pct = (a,b) => b ? Math.round(100*a/b) : 0;
const fmtMin = s => { const m = Math.round(s/60); return m < 60 ? m+' min' : Math.floor(m/60)+' h '+(m%60)+' min'; };
const MESES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const fmtFecha = s => { const d = parseD(s); return d.getDate()+' de '+MESES[d.getMonth()]+' de '+d.getFullYear(); };

/* mini markdown: párrafos, **negrita**, *cursiva*, listas "- ", tablas "|", ### títulos, > recuerda, ! trampa */
function md(src){
  if(!src) return '';
  const lines = String(src).split('\n'); let out = '', i = 0;
  const inl = t => esc(t).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\*(.+?)\*/g,'<i>$1</i>').replace(/`(.+?)`/g,'<span class="kbd">$1</span>');
  const subl = () => { let x = ''; while(i<lines.length && /^\s{2,}- /.test(lines[i])){ x += '<li>'+inl(lines[i].replace(/^\s+- /,''))+'</li>'; i++; } return x ? '<ul>'+x+'</ul>' : ''; };
  while(i < lines.length){
    let l = lines[i];
    if(!l.trim()){ i++; continue; }
    if(l.startsWith('### ')){ out += '<h3>'+inl(l.slice(4))+'</h3>'; i++; continue; }
    if(l.startsWith('## ')){ out += '<h2>'+inl(l.slice(3))+'</h2>'; i++; continue; }
    if(/^\d+\. /.test(l)){ out += '<ol>'; while(i<lines.length && /^\d+\. /.test(lines[i])){ const it = inl(lines[i].replace(/^\d+\. /,'')); i++; out += '<li>'+it+subl()+'</li>'; } out += '</ol>'; continue; }
    if(l.startsWith('> ')){ out += '<div class="recuerda">'+inl(l.slice(2).replace(/^Para recordarlo:\s*/i,''))+'</div>'; i++; continue; }
    if(l.startsWith('! ')){ out += '<div class="trampa">'+inl(l.slice(2))+'</div>'; i++; continue; }
    if(l.startsWith('- ')){ out += '<ul>'; while(i<lines.length && lines[i].startsWith('- ')){ const it = inl(lines[i].slice(2)); i++; out += '<li>'+it+subl()+'</li>'; } out += '</ul>'; continue; }
    if(l.startsWith('|')){
      const rows = []; while(i<lines.length && lines[i].startsWith('|')){ rows.push(lines[i]); i++; }
      const cells = r => r.replace(/^\||\|$/g,'').split('|').map(c=>c.trim());
      let t = '<div class="tbl"><table><thead><tr>'+cells(rows[0]).map(c=>'<th>'+inl(c)+'</th>').join('')+'</tr></thead><tbody>';
      rows.slice(rows[1] && /^\|?\s*-/.test(rows[1]) ? 2 : 1).forEach(r => { t += '<tr>'+cells(r).map(c=>'<td>'+inl(c)+'</td>').join('')+'</tr>'; });
      out += t+'</tbody></table></div>'; continue;
    }
    let p = []; while(i<lines.length && lines[i].trim() && !/^(### |## |> |! |- |\||\d+\. )/.test(lines[i])){ p.push(lines[i]); i++; }
    out += '<p>'+inl(p.join(' '))+'</p>';
  }
  return out;
}

/* ---------- almacenamiento: IndexedDB con respaldo ---------- */
const Store = (() => {
  let db = null; const mem = {};
  function open(){
    return new Promise(res => {
      try{
        const r = indexedDB.open('estudio-car-cnsc', 1);
        r.onupgradeneeded = () => { const d = r.result; d.createObjectStore('kv'); d.createObjectStore('blobs'); };
        r.onsuccess = () => { db = r.result; res(true); };
        r.onerror = () => res(false);
      }catch(e){ res(false); }
    });
  }
  function tx(store, mode, fn){
    return new Promise((res, rej) => {
      if(!db){ return res(fn(null)); }
      try{ const t = db.transaction(store, mode); const s = t.objectStore(store); const r = fn(s); t.oncomplete = () => res(r && r.result); t.onerror = () => rej(t.error); }catch(e){ rej(e); }
    });
  }
  async function get(k, store='kv'){
    if(!db){ try{ const v = localStorage.getItem('ecar:'+k); return v ? JSON.parse(v) : mem[k]; }catch(e){ return mem[k]; } }
    return new Promise(res => { try{ const r = db.transaction(store).objectStore(store).get(k); r.onsuccess = () => res(r.result); r.onerror = () => res(undefined); }catch(e){ res(undefined); } });
  }
  async function set(k, v, store='kv'){
    if(!db){ mem[k] = v; try{ localStorage.setItem('ecar:'+k, JSON.stringify(v)); }catch(e){} return; }
    return tx(store, 'readwrite', s => s.put(v, k));
  }
  async function del(k, store='kv'){ if(!db){ delete mem[k]; try{ localStorage.removeItem('ecar:'+k); }catch(e){} return; } return tx(store, 'readwrite', s => s.delete(k)); }
  return { open, get, set, del, ok: () => !!db };
})();

/* ---------- estado ---------- */
const DEF_SETTINGS = { theme:'auto', fs:16, focus:'250015', goalMin:90, examDate:'', startDate:'', banco360:false, rate:1, voice:'', ai:{prov:'gemini', key:'', model:'gemini-flash-latest', base:'https://openrouter.ai/api/v1', omodel:''}, simN:40, simMin:60, sound:true, name:'' };
const S = { settings:{...DEF_SETTINGS}, qs:{}, cards:{}, lessons:{}, sims:[], days:{}, xp:0, imports:[], badges:{}, last:{}, audios:[], pyr:{} };
const KEYS = ['settings','qs','cards','lessons','sims','days','xp','imports','badges','last','audios','pyr'];
const dirty = new Set(); let saveT = null;
function save(k){ dirty.add(k); clearTimeout(saveT); saveT = setTimeout(flush, 400); }
async function flush(){ const ks = [...dirty]; dirty.clear(); for(const k of ks){ try{ await Store.set(k, S[k]); }catch(e){ console.warn('save', k, e); } } }
window.addEventListener('pagehide', flush);
document.addEventListener('visibilitychange', () => { if(document.hidden){ flush(); if(typeof sesStore === 'function' && route === 'quiz') sesStore(); } });

/* ---------- catálogo de preguntas activas ---------- */
let QS = [], QMAP = {}, CARDS = [], CMAP = {};
const MODS = DATA.mods, MMAP = Object.fromEntries(MODS.map(m => [m.id, m]));
const GRUPOS = (DATA.grupos || []).map(([id, t, mods]) => ({ id, t, mods }));
const ENS = DATA.ensayos || [], ENSMAP = Object.fromEntries(ENS.map(e => [e.id, e]));
const ensOf = mid => ENS.filter(e => e.mods.includes(mid));
const GEN = DATA.genially || [], GTEMAS = DATA.gtemas || [];
const NOTAS = DATA.notas || [], NOTMAP = Object.fromEntries(NOTAS.map(n => [n.id, n])), GNOTAS = DATA.gnotas || [];
const notasOf = mid => NOTAS.filter(n => n.mods.includes(mid));
const LIB = DATA.lib, LMAP = Object.fromEntries(LIB.map(l => [l.id, l]));
function rebuildCatalog(){
  QS = DATA.qs.filter(q => q.src !== 'banco-360' || S.settings.banco360);
  CARDS = DATA.cards.slice();
  S.imports.forEach(b => { if(b.on){ QS = QS.concat(b.qs || []); CARDS = CARDS.concat(b.cards || []); } });
  QMAP = Object.fromEntries(QS.map(q => [q.id, q]));
  CMAP = Object.fromEntries(CARDS.map(c => [c.id, c]));
}
const inFocus = q => { const f = S.settings.focus; if(f === 'ambas') return true; return !q.opec || !q.opec.length || q.opec.includes(f) || q.opec.includes('T'); };
const modInFocus = m => { const f = S.settings.focus; return f === 'ambas' || m.opec.includes(f) || m.opec.includes('T'); };

/* ---------- registro diario, XP, racha ---------- */
function day(d=today()){ if(!S.days[d]) S.days[d] = { sec:0, xp:0, q:0, ok:0, cards:0, les:0, done:false }; return S.days[d]; }
function addXP(n, why){
  if(!n) return; S.xp += n; day().xp += n; save('xp'); save('days');
  const el = document.createElement('div'); el.className = 'xp'; el.textContent = '+'+n+' XP'; document.body.appendChild(el); setTimeout(() => el.remove(), 1200);
  checkBadges();
}
const LEVELS = ['Aspirante','Inscrito','Visitador de campo','Analista','Evaluador','Profesional','Especializado','Elegible','Primer lugar'];
function level(){ const lv = Math.floor(Math.sqrt(S.xp/120)); const name = LEVELS[Math.min(lv, LEVELS.length-1)]; const cur = 120*lv*lv, nxt = 120*(lv+1)*(lv+1); return { lv: lv+1, name, prog: (S.xp-cur)/(nxt-cur), falta: nxt - S.xp }; }
function streak(){
  let s = 0, d = today(); const act = x => S.days[x] && (S.days[x].q > 0 || S.days[x].cards > 0 || S.days[x].les > 0);
  if(!act(d)) d = addDays(d, -1);
  while(act(d)){ s++; d = addDays(d, -1); }
  return s;
}
/* tiempo de estudio activo */
let lastAct = now();
['pointerdown','keydown','scroll','touchstart'].forEach(ev => window.addEventListener(ev, () => { lastAct = now(); }, {passive:true}));
setInterval(() => { if(!document.hidden && (now() - lastAct < 120000 || Audio_.playing)){ day().sec += 15; save('days'); const d = day(); if(!d.done && d.sec >= S.settings.goalMin*60){ d.done = true; toast('Meta de hoy cumplida. Bien hecho.'); addXP(40,'meta'); } } }, 15000);

/* ---------- logros ---------- */
const BADGES = [
  { id:'primer', t:'Primer paso', d:'Responder la primera pregunta', ok: () => answeredCount() >= 1 },
  { id:'cien', t:'Cien casos', d:'Responder 100 preguntas', ok: () => answeredCount() >= 100 },
  { id:'quinientos', t:'Quinientos casos', d:'Responder 500 preguntas', ok: () => answeredCount() >= 500 },
  { id:'racha7', t:'Semana firme', d:'7 días seguidos estudiando', ok: () => streak() >= 7 },
  { id:'racha21', t:'Turno completo', d:'21 días seguidos estudiando', ok: () => streak() >= 21 },
  { id:'sim80', t:'Zona de elegible', d:'Simulacro con 80 % o más', ok: () => S.sims.some(s => s.n >= 20 && s.ok/s.n >= .8) },
  { id:'sim90', t:'Primer lugar a la vista', d:'Simulacro de 40 o más con 90 % o más', ok: () => S.sims.some(s => s.n >= 40 && s.ok/s.n >= .9) },
  { id:'flagrancia', t:'Acta en sitio', d:'Dominar el módulo de medidas preventivas y flagrancia', ok: () => modMastery('M07').m >= .8 },
  { id:'agua', t:'Guardián del caudal', d:'Dominar concesiones y vertimientos', ok: () => modMastery('M02').m >= .8 && modMastery('M03').m >= .8 },
  { id:'teoria', t:'Lector de norma', d:'Estudiar todas las microlecciones', ok: () => Object.keys(S.lessons).length >= totalLessons() },
  { id:'fichas', t:'Memoria de campo', d:'Repasar 300 fichas', ok: () => Object.values(S.days).reduce((a,d)=>a+(d.cards||0),0) >= 300 },
  { id:'calibrado', t:'Bien calibrado', d:'90 % de acierto en respuestas marcadas «seguro» (mín. 50)', ok: () => { const c = confStats().seguro; return c.n >= 50 && c.ok/c.n >= .9; } }
];
function checkBadges(){ BADGES.forEach(b => { if(!S.badges[b.id] && b.ok()){ S.badges[b.id] = today(); save('badges'); setTimeout(() => toast('Logro: '+b.t), 900); } }); }

/* ---------- maestría y scheduling de preguntas ---------- */
const BOX = [0,1,3,7,14,30];
function qs_(id){ return S.qs[id] || null; }
function answeredCount(){ return Object.values(S.qs).reduce((a,s)=>a+(s.n||0),0); }
function recordAnswer(q, sel, conf, ok, mode){
  const s = S.qs[q.id] || (S.qs[q.id] = { n:0, ok:0, box:0, due:today(), streak:0, fail:false, hist:[] });
  s.n++; if(ok) s.ok++;
  s.hist.push([now(), ok?1:0, conf||'']); if(s.hist.length > 12) s.hist.shift();
  s.last = { ok, conf, sel, ts: now() };
  if(ok && conf !== 'adivine'){ s.streak++; s.box = conf === 'seguro' ? Math.min(5, s.box+1) : s.box; }
  else { s.streak = 0; s.box = 0; s.fail = true; }
  if(s.fail && s.streak >= 2) s.fail = false;
  s.due = addDays(today(), ok ? (conf === 'dudoso' ? 1 : BOX[s.box]) : 0);
  save('qs');
  const d = day(); d.q++; if(ok) d.ok++; save('days');
}
function qScore(q){
  const v = !q.lastWeight ? 1 : 1; const s = S.qs[q.id];
  if(!s || !s.last) return 0;
  if(!s.last.ok) return 0;
  return s.last.conf === 'seguro' ? 1 : s.last.conf === 'dudoso' ? .6 : .3;
}
const _mmCache = {}; let _mmStamp = 0;
function modMastery(mid){
  const qs = QS.filter(q => q.m === mid && inFocus(q));
  if(!qs.length) return { m:0, seen:0, tot:0, acc:0 };
  let seen = 0, sc = 0, n = 0, ok = 0;
  qs.forEach(q => { const s = S.qs[q.id]; if(s && s.last){ seen++; sc += qScore(q); n += s.n; ok += s.ok; } });
  const cover = seen / qs.length;
  const m = seen ? (sc/seen) * (0.4 + 0.6*cover) : 0;
  return { m, seen, tot: qs.length, acc: n ? ok/n : 0 };
}
function isPriority(q){ const s = S.qs[q.id]; return s && s.last && (!s.last.ok || s.last.conf === 'adivine' || s.fail); }
function isDue(q){ const s = S.qs[q.id]; return s && s.due && s.due <= today(); }
function adaptivePick(n, pool){
  pool = (pool || QS).filter(inFocus);
  const mm = {}; MODS.forEach(m => mm[m.id] = modMastery(m.id).m);
  const scored = pool.map(q => {
    const s = S.qs[q.id]; const mast = mm[q.m] ?? .5;
    let sc;
    if(!s || !s.last) sc = 40 + (1-mast)*30;
    else if(!s.last.ok || s.last.conf === 'adivine') sc = 100 + Math.min(30, diffDays(s.due||today(), today()));
    else if(s.due <= today()) sc = 60 + (s.last.conf === 'dudoso' ? 10 : 0);
    else sc = 5;
    const pref = mast < .45 ? 1 : mast < .75 ? 2 : 3;
    if((q.d||2) === pref) sc += 10;
    if(q.v === false) sc -= 8;
    return { q, sc: sc + Math.random()*12 };
  }).sort((a,b) => b.sc - a.sc);
  // intercalar módulos
  const out = [], perMod = {};
  for(const x of scored){ if(out.length >= n) break; const c = perMod[x.q.m] || 0; if(c >= Math.ceil(n/3)) continue; perMod[x.q.m] = c+1; out.push(x.q.id); }
  for(const x of scored){ if(out.length >= n) break; if(!out.includes(x.q.id)) out.push(x.q.id); }
  return shuffle(out);
}

/* ---------- fichas: SM-2 ---------- */
function cardState(id){ return S.cards[id] || null; }
function gradeCard(id, g){
  const c = S.cards[id] || (S.cards[id] = { ef:2.5, int:0, reps:0, due:today(), lapses:0 });
  if(g < 3){ c.reps = 0; c.int = 0; c.lapses++; c.due = today(); }
  else{
    c.reps++; c.int = c.reps === 1 ? 1 : c.reps === 2 ? (g === 5 ? 4 : 3) : Math.round(c.int * c.ef * (g === 3 ? .8 : g === 5 ? 1.25 : 1));
    c.ef = Math.max(1.3, c.ef + (0.1 - (5-g)*(0.08 + (5-g)*0.02)));
    c.due = addDays(today(), c.int);
  }
  save('cards'); const d = day(); d.cards++; save('days'); addXP(g >= 4 ? 3 : 1, 'ficha');
}
const cardsDue = (filter) => CARDS.filter(c => (!filter || filter(c)) && modInFocus(MMAP[c.m] || {opec:['T']})).filter(c => { const s = S.cards[c.id]; return !s || s.due <= today(); });

/* ---------- estadísticas ---------- */
function confStats(){
  const r = { seguro:{n:0,ok:0}, dudoso:{n:0,ok:0}, adivine:{n:0,ok:0} };
  Object.values(S.qs).forEach(s => (s.hist||[]).forEach(h => { if(r[h[2]]){ r[h[2]].n++; r[h[2]].ok += h[1]; } }));
  return r;
}
function totalLessons(){ return MODS.reduce((a,m)=>a+m.micro.length,0); }

/* ---------- UI base ---------- */
function toast(t){ const el = document.createElement('div'); el.className = 'toast'; el.textContent = t; document.body.appendChild(el); setTimeout(() => el.remove(), 2600); }
function modal(html){ closeModal(); const m = document.createElement('div'); m.className = 'modal'; m.id = 'modal'; m.innerHTML = '<div class="sheet">'+html+'</div>'; m.addEventListener('click', e => { if(e.target === m) closeModal(); }); document.body.appendChild(m); }
function closeModal(){ const m = $('#modal'); if(m) m.remove(); }
const ICON = {
  inicio:'<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
  ruta:'<path d="M4 19c4 0 4-6 8-6s4 6 8 6M4 5c4 0 4 6 8 6s4-6 8-6"/>',
  practica:'<circle cx="12" cy="12" r="9"/><path d="M9 12l2 2 4-4"/>',
  fichas:'<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v11"/>',
  leer:'<path d="M4 5a2 2 0 0 1 2-2h5v17H6a2 2 0 0 0-2 2z"/><path d="M20 5a2 2 0 0 0-2-2h-5v17h5a2 2 0 0 1 2 2z"/>',
  mas:'<circle cx="5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="12" r="1.8"/>'
};
const svgI = (p, w=24) => '<svg viewBox="0 0 24 24" width="'+w+'" height="'+w+'" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>';
const SHAPES = [
  { c:'#FFC93C', s:'<svg class="shape" viewBox="0 0 24 24"><path d="M12 3l10 18H2z" fill="#111536"/></svg>' },
  { c:'#4B9BF0', s:'<svg class="shape" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="#111536"/></svg>' },
  { c:'#2FB86E', s:'<svg class="shape" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" fill="#111536"/></svg>' },
  { c:'#F2545B', s:'<svg class="shape" viewBox="0 0 24 24"><path d="M12 2l10 10-10 10L2 12z" fill="#111536"/></svg>' }
];
function applyTheme(){
  const t = S.settings.theme; const dark = t === 'oscuro' || (t === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.documentElement.style.setProperty('--fs', (S.settings.fs||16)+'px');
  const mc = $('meta[name=theme-color]'); if(mc) mc.content = dark ? '#0C1230' : '#2F7FD1';
}
matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', applyTheme);

let route = 'inicio', routeArg = '';
function go(r){ location.hash = r; }
function parseHash(){ const h = decodeURIComponent(location.hash.replace(/^#/, '')) || 'inicio'; const i = h.indexOf('-'); route = i > 0 ? h.slice(0, i) : h; routeArg = i > 0 ? h.slice(i+1) : ''; }
function stopAllAudio(){ try{ stopSpeak(); }catch(e){} document.querySelectorAll('audio').forEach(a => { try{ a.pause(); }catch(e){} }); }
window.addEventListener('hashchange', () => { const prev = route; parseHash(); if(prev === 'quiz' && route !== 'quiz' && SES && !SES.done) pauseSession(); if(prev !== route && ['audio','mod','ens','guion'].includes(prev)) stopAllAudio(); render(); window.scrollTo(0,0); });

const TITLES = { sims:'Mis simulacros', rev:'Repaso del simulacro', inicio:'Estudio CAR · CNSC', ruta:'Ruta de aprendizaje', mod:'Módulo', lec:'Microlección', practica:'Practicar', quiz:'Pregunta', res:'Resultados', fichas:'Fichas', mas:'Más herramientas', biblio:'Biblioteca normativa', ley:'Norma', terminos:'Tabla de términos', stats:'Estadísticas', cal:'Calendario', audio:'Escuchar',leer:'Leer y aprender',notas:'Notas clave',nota:'Nota clave',ens:'Lectura',guion:'Guion de la audioclase', ia:'Tutor IA', datos:'Importar y exportar', ajustes:'Ajustes', info:'OPEC y ejes', mapa:'Mapa conceptual', logros:'Logros', banco:'Banco de preguntas', pyr:'Preguntas y respuestas', genially:'Presentaciones ANLA' };
const TABOF = { sims:'practica', rev:'practica', inicio:'inicio', ruta:'ruta', mod:'ruta', lec:'ruta', mapa:'ruta', practica:'practica', quiz:'practica', res:'practica', fichas:'practica', banco:'practica', pyr:'practica', leer:'leer', notas:'leer', nota:'leer', ens:'leer', guion:'leer', audio:'leer', genially:'leer' };

function render(){
  const tab = TABOF[route] || 'mas';
  const back = !['inicio','ruta','practica','leer','mas'].includes(route);
  $('#top').innerHTML = '<div class="wrap">'+(back ? '<button class="iconbtn" data-act="back" aria-label="Volver">'+svgI('<path d="M15 18l-6-6 6-6"/>')+'</button>' : '')+
    '<div class="ttl">'+esc(TITLES[route]||'')+'</div><span class="pill" title="Racha">'+svgI('<path d="M12 2c2 4 6 5 6 10a6 6 0 0 1-12 0c0-3 2-4 2-7 2 1 3 2 4 4 0-3 0-5 0-7z"/>',16)+streak()+'</span><span class="pill">Nv '+level().lv+'</span><span class="net'+(navigator.onLine?'':' off')+'" title="'+(navigator.onLine?'Con conexión':'Sin conexión')+'"></span></div>';
  $('#tabs').innerHTML = ['inicio','ruta','leer','practica','mas'].map(t => '<button class="'+(t===tab?'on':'')+'" data-go="'+t+'">'+svgI(ICON[t])+({inicio:'Inicio',ruta:'Estudiar',leer:'Leer',practica:'Practicar',mas:'Más'})[t]+'</button>').join('');
  const V = VIEWS[route] || VIEWS.inicio;
  $('#main').innerHTML = '<div class="wrap">'+V(routeArg)+'</div>';
  if(AFTER[route]) AFTER[route](routeArg);
  if(route === 'quiz' && SES && !SES.done) sesStore();
  if(!['quiz'].includes(route)){ S.last.route = route+(routeArg?'-'+routeArg:''); save('last'); }
}
const AFTER = {};

/* ---------- vistas ---------- */
const VIEWS = {};
const focusName = () => S.settings.focus === 'ambas' ? 'ambas OPEC' : 'OPEC '+S.settings.focus;

VIEWS.inicio = () => {
  const lv = level(), d = day(), st = streak();
  const due = Object.values(S.qs).filter(s => s.due && s.due <= today()).length;
  const pr = QS.filter(q => inFocus(q) && isPriority(q)).length;
  const cd = cardsDue().length;
  const exam = S.settings.examDate;
  const dleft = exam ? diffDays(today(), exam) : null;
  const plan = planFor(today());
  const lastR = S.last.route && S.last.route !== 'inicio' ? S.last.route : '';
  const lastLabel = lastR.startsWith('lec-') ? 'Seguir en la microlección' : lastR.startsWith('mod-') ? 'Volver al módulo' : 'Continuar donde ibas';
  const goalP = clamp(d.sec/(S.settings.goalMin*60), 0, 1);
  return `
  <div class="card sky hero">
    <div><h1>${S.settings.name ? 'Hola, '+esc(S.settings.name)+'.' : 'A estudiar con casos.'}</h1>
      <div class="small"><b>${esc(focusName())}</b> · ${esc(lv.name)} · ${S.xp} XP</div>
      <div class="bar y" style="margin-top:8px"><i style="width:${Math.round(lv.prog*100)}%"></i></div>
      <div class="tiny">Faltan ${lv.falta} XP para el nivel ${lv.lv+1}</div></div>
    <svg class="drop" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 6C50 6 18 44 18 64a32 32 0 0 0 64 0C82 44 50 6 50 6z" fill="#2F7FD1" stroke="#111536" stroke-width="5"/><path d="M34 64a16 16 0 0 0 16 16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M14 92h72" stroke="#111536" stroke-width="5" stroke-linecap="round"/></svg>
  </div>
  <div class="grid3">
    <div class="stat"><b>${st}</b><span>días de racha</span></div>
    <div class="stat"><b>${Math.round(d.sec/60)}<small>/${S.settings.goalMin}</small></b><span>min hoy</span></div>
    <div class="stat"><b>${dleft==null?'—':dleft}</b><span>${dleft==null?'fija la fecha':'días al examen'}</span></div>
  </div>
  <div class="bar g" style="margin:10px 0 4px"><i style="width:${Math.round(goalP*100)}%"></i></div>
  ${pausedCard()}
  ${lastR ? `<button class="btn pri full" style="margin-top:12px" data-go="${esc(lastR)}">${svgI('<path d="M5 12h14M13 6l6 6-6 6"/>')} ${lastLabel}</button>` : ''}
  <div class="card"><h2>Tu sesión de hoy, en 3 pasos</h2>
    <ol class="steps">
      ${(() => { const e = ENS.find(x => !S.lessons[x.id] && x.mods.some(mid => MMAP[mid] && modInFocus(MMAP[mid]))) || ENS.find(x => !S.lessons[x.id]); return e ? `<li data-go="ens-${e.id}"><b>Lee:</b> ${esc(e.t)} <span class="tiny muted">· ${e.min} min</span></li>` : `<li class="done" data-go="leer"><b>Lecturas al día.</b> Repasa la que quieras.</li>`; })()}
      <li data-go="fichas" class="${cd?'':'done'}"><b>Repasa fichas</b> <span class="tiny muted">· ${cd} tocan hoy</span></li>
      <li data-act="startAdaptive"><b>Resuelve 15 casos</b> <span class="tiny muted">· prioriza tus errores</span></li>
    </ol></div>
  <div class="card">
    <div class="between"><h2>Plan de hoy</h2><button class="btn sm ghost" data-go="cal">Calendario</button></div>
    ${plan ? planHtml(plan) : '<p class="muted">Fija la fecha del examen en Calendario y la app reparte los módulos por días.</p>'}
  </div>
  <div class="grid2">
    <button class="btn yel" data-act="startAdaptive">${svgI('<path d="M4 12h4l3-8 4 16 3-8h2"/>')}Sesión adaptativa</button>
    <button class="btn" data-go="fichas">Fichas que tocan <span class="chip">${cd}</span></button>
    <button class="btn" data-act="startErrors" ${pr?'':'disabled'}>Repasar errores <span class="chip">${pr}</span></button>
    <button class="btn" data-go="practica">Simulacro</button>
  </div>
  <div class="card tight">
    <div class="between"><b>Repaso espaciado pendiente</b><span class="chip">${due} preguntas</span></div>
    <p class="small muted">La sesión adaptativa prioriza lo fallado, lo adivinado y lo que toca repasar hoy, y alterna módulos.</p>
  </div>
  <div class="card tight">
    <div class="between"><h3 style="margin:0">Dominio por módulo</h3><button class="btn sm ghost" data-go="stats">Ver todo</button></div>
    ${MODS.filter(modInFocus).slice(0,6).map(m => { const x = modMastery(m.id); return `<div style="margin:8px 0"><div class="between small"><span>${esc(m.n)}. ${esc(m.t)}</span><b>${Math.round(x.m*100)}%</b></div><div class="bar ${x.m>=.8?'g':x.m>=.65?'y':x.seen?'r':''}"><i style="width:${Math.round(x.m*100)}%"></i></div></div>`; }).join('')}
  </div>`;
};

VIEWS.ruta = () => {
  const f = S.settings.focus;
  return `<div class="card yel tight small">Organizado por competencias y funciones de la OPEC. <span class="chip of">Oficial</span> = sale de la OPEC o del manual de funciones; <span class="chip inf">Inferido</span> = lo deduzco de las funciones para cubrir lo que el examen puede preguntar.</div>
  <div class="seg" style="margin:10px 0">${['250015','250013','ambas'].map(x => `<button class="${f===x?'on':''}" data-act="focus" data-v="${x}">${x==='ambas'?'Ambas':x}</button>`).join('')}</div>
  ${GRUPOS.map(g => `<h2 class="grp">${esc(g.t)}</h2>` + g.mods.map(id => MMAP[id]).filter(Boolean).map(m => { const x = modMastery(m.id); const les = m.micro.filter(l => S.lessons[l.id]).length; const dim = !modInFocus(m);
    return `<div class="card mod" data-go="mod-${m.id}" style="${dim?'opacity:.55':''}">
      <div class="ic" style="background:${m.color}">${esc(m.n)}</div>
      <div><div class="baloo" style="font-size:1.05rem">${esc(m.t)}</div>
      <div class="row tiny" style="margin:3px 0 6px"><span class="chip ${m.tipo==='inferido'?'inf':'of'}">${m.tipo==='inferido'?'Inferido':m.tipo==='mixto'?'Oficial + inferido':'Oficial'}</span>${m.opec.map(o=>`<span class="chip">${o==='T'?'Transversal':o}</span>`).join('')}<span class="muted">${les}/${m.micro.length} lecciones</span></div>
      <div class="bar ${x.m>=.8?'g':x.m>=.65?'y':x.seen?'r':''}"><i style="width:${Math.round(x.m*100)}%"></i></div></div></div>`; }).join('')).join('')}`;
};

VIEWS.mod = id => {
  const m = MMAP[id]; if(!m) return '<p>Módulo no encontrado.</p>';
  const x = modMastery(id); const qn = QS.filter(q => q.m === id).length; const cn = CARDS.filter(c => c.m === id).length;
  const fun = Object.entries(m.fun||{}).map(([o, arr]) => { const op = DATA.meta.opecs.find(z => z.id === o); return arr.map(n => { const fx = op && op.funciones.find(f => f.n === n); return fx ? `<li><b>${o} · F${n}.</b> ${esc(fx.t)}</li>` : ''; }).join(''); }).join('');
  return `<div class="card" style="background:${m.color};color:#111536">
    <div class="row tiny" style="margin-bottom:6px"><span class="chip ${m.tipo==='inferido'?'inf':'of'}">${m.tipo==='inferido'?'Eje inferido':m.tipo==='mixto'?'Oficial + inferido':'Eje oficial'}</span>${m.opec.map(o=>`<span class="chip">${o==='T'?'Transversal':o}</span>`).join('')}</div>
    <h1>${esc(m.n)}. ${esc(m.t)}</h1><p style="margin:0">${esc(m.s)}</p></div>
  <div class="grid3">
    <div class="stat"><b>${Math.round(x.m*100)}%</b><span>dominio</span></div>
    <div class="stat"><b>${x.seen}/${x.tot}</b><span>casos vistos</span></div>
    <div class="stat"><b>${cn}</b><span>fichas</span></div></div>
  <div class="card"><h2>Ruta de estudio</h2><p class="tiny muted">Sigue los pasos en orden. Cada paso que completas queda marcado.</p>
    <ol class="steps">
      ${ensOf(id).map(e => `<li class="${S.lessons[e.id]?'done':''}" data-go="ens-${e.id}"><b>Leer:</b> ${esc(e.t)} <span class="tiny muted">· ${e.min} min</span></li>`).join('')}
      <li class="${m.micro.every(l => S.lessons[l.id])?'done':''}" data-go="lec-${(m.micro.find(l => !S.lessons[l.id])||m.micro[0]).id}"><b>Estudiar las microlecciones</b> <span class="tiny muted">· ${m.micro.filter(l => S.lessons[l.id]).length} de ${m.micro.length}</span></li>
      <li data-go="mapa-${id}"><b>Repasar el mapa conceptual</b></li>
      ${notasOf(id).map(n => `<li class="${S.lessons[n.id]?'done':''}" data-go="nota-${n.id}"><b>Nota clave:</b> ${esc(n.t)}</li>`).join('')}
      ${id==='M23' ? `<li data-go="pyr"><b>Preguntas y respuestas</b> <span class="tiny muted">· ${PYR.filter(p => S.pyr[p.id] && S.pyr[p.id].k).length} de ${PYR.length} sabidas</span></li>` : ''}
      <li data-act="cardsMod" data-m="${id}"><b>Fichas del tema</b> <span class="tiny muted">· ${cn}</span></li>
      <li data-act="startMod" data-m="${id}"><b>Practicar casos</b> <span class="tiny muted">· ${qn} preguntas</span></li>
      ${qn>=8 ? `<li data-act="startModSim" data-m="${id}"><b>Mini simulacro cronometrado</b> <span class="tiny muted">· 15 preguntas</span></li>` : ''}
    </ol>
    ${m.audio ? `<div class="grid2" style="margin-top:8px"><button class="btn" data-act="playMod" data-m="${id}">▶ Escuchar audioclase</button><button class="btn" data-go="guion-${id}">Leer el guion</button></div>` : ''}
  </div>
  ${genHtml(id)}
  <div class="card"><h2>Microlecciones</h2><ul class="list">${m.micro.map((l,i) => `<li><button class="li-btn" data-go="lec-${l.id}"><span class="dot ${S.lessons[l.id]?'done':''}"></span><span><b>${i+1}. ${esc(l.t)}</b>${l.v===false?' <span class="chip pend">verificar</span>':''}</span></button></li>`).join('')}</ul></div>
  ${fun ? `<div class="card"><h3>Funciones de la OPEC que entrena</h3><ul class="small" style="padding-left:1.1em">${fun}</ul></div>` : ''}
  ${podHtml([id])}
  ${m.comp && m.comp.length ? `<div class="card tight small"><b>Competencias:</b> ${m.comp.map(esc).join(' · ')}</div>` : ''}`;
};

VIEWS.lec = id => {
  let m, idx; MODS.some(mm => { const i = mm.micro.findIndex(l => l.id === id); if(i >= 0){ m = mm; idx = i; return true; } });
  if(!m) return '<p>Lección no encontrada.</p>';
  const l = m.micro[idx], prev = m.micro[idx-1], next = m.micro[idx+1];
  S.last.mod = m.id; S.last.lesson = id;
  const fu = (l.fuentes||[]).map(f => LMAP[f]).filter(Boolean);
  return `<div class="tiny muted">${esc(m.n)}. ${esc(m.t)} · ${idx+1} de ${m.micro.length}</div>
  <div class="card lesson"><h2>${esc(l.t)}</h2>
    <div class="row tiny" style="margin-bottom:6px">${l.v===false?'<span class="chip pend">Contiene datos por verificar</span>':'<span class="chip ver">Verificado en fuente oficial</span>'}${l.tipo==='inferido'?'<span class="chip inf">Inferido</span>':''}</div>
    ${md(l.md)}
    ${l.rec ? `<div class="recuerda">${esc(l.rec)}</div>` : ''}
    ${l.trampa ? `<div class="trampa">${esc(l.trampa)}</div>` : ''}
    ${fu.length ? `<div class="src"><b>Fuentes:</b> ${fu.map(f => `<a href="#ley-${f.id}">${esc(f.norma)}</a>`).join(' · ')}</div>` : ''}
  </div>
  <div class="grid2">
    <button class="btn" data-act="speakLesson" data-id="${l.id}">Escuchar</button>
    <button class="btn ${S.lessons[l.id]?'':'ok'}" data-act="lessonDone" data-id="${l.id}">${S.lessons[l.id]?'Estudiada ✓':'Marcar estudiada'}</button>
  </div>
  <div class="grid2" style="margin-top:10px">
    ${prev ? `<button class="btn ghost" data-go="lec-${prev.id}">← Anterior</button>` : `<button class="btn ghost" data-go="mod-${m.id}">← Módulo</button>`}
    ${next ? `<button class="btn pri" data-go="lec-${next.id}">Siguiente →</button>` : `<button class="btn yel" data-act="startMod" data-m="${m.id}">Practicar casos</button>`}
  </div>`;
};

VIEWS.mapa = id => {
  const m = MMAP[id]; if(!m || !m.mapa) return '<p>Sin mapa.</p>';
  const node = (n, d) => `<li class="${n.k?'k':''}">${n.c && n.c.length ? `<details ${d<2?'open':''}><summary><span>${esc(n.t)}</span></summary><ul>${n.c.map(x=>node(x,d+1)).join('')}</ul></details>` : `<span>${esc(n.t)}</span>`}</li>`;
  return `<div class="tiny muted">${esc(m.n)}. ${esc(m.t)}</div><div class="card mm"><ul>${node(m.mapa,0)}</ul></div>
  <p class="small muted">Toca un nodo para plegar o desplegar. Los nodos amarillos son reglas que suelen decidir la respuesta.</p>
  <button class="btn full" data-go="mod-${id}">Volver al módulo</button>`;
};

/* ---------- mezcla de dificultades del simulacro ---------- */
const MIXP = [['libre','Como venga del banco (sin elegir)',null],['d3','Solo dificultad 3',[0,0,100]],['d23','Dificultad 2 y 3, mitad y mitad',[0,50,50]],['p3','Predomina la 3 (10 % · 30 % · 60 %)',[10,30,60]],['p2','Predomina la 2 (20 % · 60 % · 20 %)',[20,60,20]],['eq','Un tercio de cada nivel',[34,33,33]],['d2','Solo dificultad 2',[0,100,0]],['d1','Solo dificultad 1',[100,0,0]],['custom','Personalizada (escriba los porcentajes)',null]];
const dlev = q => Math.min(3, Math.max(1, q.d||2));
function mixSel(){ const m = S.settings.simMix; return m && m.p && Array.isArray(m.w) ? m : { p:'libre', w:[20,50,30] }; }
function mixCounts(n, w){ const t = w[0]+w[1]+w[2]; if(!t) return null; const raw = w.map(x => n*x/t), c = raw.map(Math.floor); let r = n - c[0]-c[1]-c[2];
  raw.map((x,i) => [x-c[i], i]).sort((a,b) => b[0]-a[0]).forEach(([,i]) => { if(r > 0 && w[i] > 0){ c[i]++; r--; } }); return c; }
function simForm(){ return { n: +$('#simN').value, min: +$('#simMin').value, fb: ($('#simFb')||{}).value === 'inm', fmt: $('#simFmt').value, mods: [...document.querySelectorAll('#simMods input:checked')].map(i => i.value), p: $('#simMix').value, w: [1,2,3].map(d => Math.max(0, Math.min(100, Math.round(+$('#simW'+d).value || 0)))) }; }
function simPool(n, fmt, mods, quiet){ let pool = QS.filter(q => mods.includes(q.m) && inFocus(q));
  if(fmt === 'mm'){ const mm = pool.filter(q => q.est === 'mm'); if(mm.length >= Math.min(n, 20)) pool = mm; else if(!quiet) toast('Hay pocas preguntas estilo examen en esos ejes: se completan con las demás.'); }
  return pool; }
// muestreo estratificado por módulo, ponderado por peso
function stratPick(pool, k, mods){ if(k <= 0) return []; const W = mods.reduce((a,m) => a+((MMAP[m]||{}).peso||1), 0); let ids = [];
  mods.forEach(m => { const kk = Math.max(1, Math.round(k*((MMAP[m]||{}).peso||1)/W)); ids = ids.concat(shuffle(pool.filter(q => q.m === m).map(q => q.id)).slice(0, kk)); });
  ids = shuffle(ids).slice(0, k); if(ids.length < k){ const rest = shuffle(pool.map(q => q.id).filter(x => !ids.includes(x))); ids = ids.concat(rest.slice(0, k-ids.length)); } return ids; }
function runMixSim(f, c, fill){
  const pool = simPool(f.n, f.fmt, f.mods, true), by = [1,2,3].map(d => pool.filter(q => dlev(q) === d));
  let ids = []; const short = [0,0,0];
  [0,1,2].forEach(i => { const got = stratPick(by[i], Math.min(c[i], by[i].length), f.mods); ids = ids.concat(got); short[i] = c[i] - got.length; });
  if(fill){ const near = [[1,2],[2,0],[1,0]];
    [0,1,2].forEach(i => { let need = short[i]; near[i].forEach(j => { if(need <= 0) return; const extra = shuffle(by[j].map(q => q.id).filter(x => !ids.includes(x))).slice(0, need); ids = ids.concat(extra); need -= extra.length; }); }); }
  if(!ids.length) return toast('No hay preguntas para esa selección.');
  if(ids.length < f.n) toast(`El simulacro quedó de ${ids.length} preguntas: no hay más en esos ejes.`);
  startSession(shuffle(ids), 'sim', { limit: f.min*60, mix: f.w.slice(), fb: f.fb });
}
function updMix(){
  const el = $('#simMixInfo'); if(!el) return; const f = simForm(), P = MIXP.find(x => x[0] === f.p);
  if(P && P[2]){ [1,2,3].forEach((d,i) => { $('#simW'+d).value = P[2][i]; }); f.w = P[2].slice(); }
  $('#simMixW').style.display = f.p === 'libre' ? 'none' : 'grid';
  const pool = simPool(f.n, f.fmt, f.mods, true), disp = [1,2,3].map(d => pool.filter(q => dlev(q) === d).length);
  el.style.color = '';
  if(f.p === 'libre'){ el.innerHTML = `Disponibles en los ejes elegidos: ${disp[0]} de dif. 1 · ${disp[1]} de dif. 2 · ${disp[2]} de dif. 3. Salen en la proporción del banco.`; return; }
  const c = mixCounts(f.n, f.w); if(!c){ el.textContent = 'Escriba al menos un porcentaje mayor que cero.'; el.style.color = 'var(--bad)'; return; }
  const sum = f.w[0]+f.w[1]+f.w[2], falta = [0,1,2].filter(i => c[i] > disp[i]);
  el.innerHTML = `De ${f.n} preguntas saldrán <b>${c[0]}</b> de dif. 1, <b>${c[1]}</b> de dif. 2 y <b>${c[2]}</b> de dif. 3.` + (sum !== 100 ? ` Los porcentajes suman ${sum} %: se reparten en esa proporción.` : '') + `<br>Disponibles en los ejes elegidos: ${disp[0]} · ${disp[1]} · ${disp[2]}.` + (falta.length ? ` <b>No alcanzan las de dificultad ${falta.map(i => i+1).join(' y ')}</b>: al empezar podrá completar con el nivel más cercano.` : '');
  if(falta.length) el.style.color = 'var(--warn)';
}
AFTER.practica = () => {
  ['simN','simFmt','simMix'].forEach(id => { const e = $('#'+id); if(e) e.addEventListener('change', updMix); });
  [1,2,3].forEach(d => { const e = $('#simW'+d); if(e) e.addEventListener('input', () => { $('#simMix').value = 'custom'; updMix(); }); });
  document.querySelectorAll('#simMods input').forEach(e => e.addEventListener('change', updMix));
  updMix();
};
VIEWS.practica = () => {
  const sims = S.sims.map((s, i) => [s, i]).slice(-5).reverse();
  return pausedCard() + `<div class="card sky"><h2>Simulacro cronometrado</h2>
    <p class="small">Solo casos y ejes mezclados. Elija si quiere la retroalimentación al final, como en el examen, o inmediata, pregunta por pregunta. Marca la confianza de cada respuesta. Puede pausarlo y retomarlo después; para uno por capítulo, deje marcado un solo eje.</p>
    <div class="grid2"><div><label class="f">Preguntas</label><select id="simN">${[5,10,15,20,30,40,60,80,100].map(n=>`<option ${n==S.settings.simN?'selected':''}>${n}</option>`).join('')}</select></div>
    <div><label class="f">Minutos</label><select id="simMin">${[5,10,15,20,30,45,60,90,120,180].map(n=>`<option ${n==S.settings.simMin?'selected':''}>${n}</option>`).join('')}<option value="0" ${S.settings.simMin===0?'selected':''}>Sin límite</option></select></div></div>
    <label class="f">Retroalimentación</label><select id="simFb"><option value="fin" ${S.settings.simFb?'':'selected'}>Al final, como en el examen</option><option value="inm" ${S.settings.simFb?'selected':''}>Inmediata, pregunta por pregunta</option></select>
    <label class="f">Formato de preguntas</label><select id="simFmt"><option value="mm" ${S.settings.simFmt!=='all'?'selected':''}>Estilo examen (caso + 4 opciones que completan el enunciado)</option><option value="all" ${S.settings.simFmt==='all'?'selected':''}>Todas las preguntas</option></select>
    <label class="f">Ejes</label><div class="row small" id="simMods">${MODS.filter(modInFocus).map(m => `<label class="chip"><input type="checkbox" value="${m.id}" checked style="width:auto"> ${esc(m.n)}</label>`).join('')}</div>
    <label class="f">Dificultad de las preguntas</label><select id="simMix">${MIXP.map(([k,t]) => `<option value="${k}" ${mixSel().p===k?'selected':''}>${t}</option>`).join('')}</select>
    <div id="simMixW" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:8px">${[1,2,3].map((d,i) => `<div><label class="tiny" for="simW${d}"><span class="diff">${'●'.repeat(d)}${'○'.repeat(3-d)}</span> dif. ${d} (%)</label><input type="number" min="0" max="100" step="5" inputmode="numeric" id="simW${d}" value="${mixSel().w[i]}"></div>`).join('')}</div>
    <p class="tiny muted" id="simMixInfo" style="margin:6px 0 0"></p>
    <button class="btn pri full" style="margin-top:12px" data-act="startSim">Empezar simulacro</button></div>
  <div class="grid2">
    <button class="btn yel" data-act="startMM">Ronda estilo examen (20)</button>
    <button class="btn" data-go="fichas">Fichas que tocan hoy <span class="chip">${cardsDue().length}</span></button>
    <button class="btn" data-act="startAdaptive">Sesión adaptativa (15)</button>
    <button class="btn" data-act="startErrors">Repasar mis errores</button>
    <button class="btn" data-act="startDue">Lo que toca hoy</button>
    <button class="btn" data-go="banco">Ver banco completo <span class="chip">${QS.length}</span></button>
    <button class="btn ok" data-go="pyr">Preguntas y respuestas del sector ambiente <span class="chip">${PYR.length}</span></button></div>
  <div class="card"><h3>Últimos simulacros</h3>${sims.length ? sims.map(([s, i]) => simRow(s, i)).join('') + `<button class="btn sm full" style="margin-top:8px" data-go="sims">Ver todos y repasarlos <span class="chip">${S.sims.length}</span></button>` : '<p class="muted small">Aún no hay simulacros.</p>'}</div>`;
};

/* resumen del banco: todo se cuenta a partir de los datos, nada se escribe a mano */
function bancoResumen(){
  const all = DATA.qs, ext = all.filter(q => q.src === 'banco-360').length;
  const impN = S.imports.filter(b => b.on).reduce((a,b) => a + (b.qs||[]).length, 0);
  const act = id => QS.filter(q => q.m === id).length, tot = id => all.filter(q => q.m === id).length;
  const fila = (t, a, b) => `<div class="between small" style="padding:4px 0;border-top:2px dashed rgba(0,0,0,.08)"><span>${esc(t)}</span><b>${a}${b !== a ? ` <span class="tiny muted">de ${b}</span>` : ''}</b></div>`;
  const grupos = GRUPOS.map(g => { const ms = g.mods.filter(id => MMAP[id]); if(!ms.length) return ''; return fila(g.t + ` (${ms.length} ${ms.length===1?'módulo':'módulos'})`, ms.reduce((x,id)=>x+act(id),0), ms.reduce((x,id)=>x+tot(id),0)); }).join('');
  const sueltos = MODS.filter(m => !GRUPOS.some(g => g.mods.includes(m.id)));
  const otros = sueltos.length ? fila((sueltos.length===1?'Módulo ':'Módulos ') + sueltos.map(m => m.n).join(', ') + ' (' + sueltos.map(m => m.t).join(', ') + ')', sueltos.reduce((x,m)=>x+act(m.id),0), sueltos.reduce((x,m)=>x+tot(m.id),0)) : '';
  const src = {}; QS.forEach(q => { const k = SRCN[q.src] || 'Otras'; src[k] = (src[k]||0) + 1; });
  const fun = QS.filter(q => q.k !== 'comp').length, comp = QS.length - fun;
  const dif = [1,2,3].map(d => [d, QS.filter(q => Math.min(3, q.d||2) === d).length]);
  const casos = QS.filter(q => q.est === 'mm').length;
  const notas = [ext ? (S.settings.banco360 ? `Incluye las ${ext} del banco externo, activadas en Ajustes.` : `Las ${ext} del banco externo están apagadas; se activan en Ajustes.`) : '', impN ? `Incluye ${impN} importadas.` : '', PYR.length ? `Además hay ${PYR.length} preguntas abiertas en «Preguntas y respuestas».` : ''].filter(Boolean).join(' ');
  return `<div class="card sky"><h2>¿Cuántas preguntas hay?</h2>
    <div class="grid3"><div class="stat"><b>${all.length + impN}</b><span>en la app</span></div><div class="stat"><b>${QS.length}</b><span>activas ahora</span></div><div class="stat"><b>${casos}</b><span>estilo examen</span></div></div>
    ${notas ? `<p class="tiny muted" style="margin-top:8px">${notas}</p>` : ''}</div>
  <div class="card"><h3>Por bloque temático</h3>${grupos}${otros}${QS.length !== all.length + impN ? '<p class="tiny muted" style="margin-top:6px">Primera cifra: activas ahora. «de N»: total con el banco externo.</p>' : ''}</div>
  <div class="card"><h3>Por tipo, origen y dificultad</h3>${fila('Competencias funcionales', fun, fun)}${fila('Competencias comportamentales', comp, comp)}
    ${Object.keys(src).length > 1 ? Object.entries(src).sort((a,b)=>b[1]-a[1]).map(([k,v]) => fila(k, v, v)).join('') : ''}
    <div class="grid3" style="margin-top:10px">${dif.map(([d,n]) => `<div class="stat"><b>${n}</b><span>${'●'.repeat(d)} dif. ${d}</span></div>`).join('')}</div></div>`;
}
VIEWS.banco = () => {
  const mods = MODS.map(m => { const qs = QS.filter(q => q.m === m.id); return `<details class="card tight"><summary><b>${esc(m.n)}. ${esc(m.t)}</b> <span class="chip">${qs.length}${QS===DATA.qs||qs.length===DATA.qs.filter(q=>q.m===m.id).length?'':' de '+DATA.qs.filter(q=>q.m===m.id).length}</span></summary>${qs.map(q => { const s = S.qs[q.id]; return `<div style="padding:8px 0;border-top:2px dashed rgba(0,0,0,.1)" class="small"><div class="row tiny">${s&&s.last?(s.last.ok?'<span class="chip of">acertada</span>':'<span class="chip pend">fallada</span>'):'<span class="chip">nueva</span>'}<span class="diff">${'●'.repeat(Math.min(3,q.d||2))}${'○'.repeat(3-Math.min(3,q.d||2))}</span><span class="muted">${esc(q.n||'')}</span>${q.v===false?'<span class="chip pend">sin verificar</span>':''}</div>${esc((q.p||'').slice(0,140))}<br><button class="btn sm" style="margin-top:6px" data-act="startOne" data-id="${q.id}">Responder</button></div>`; }).join('')}</details>`; }).join('');
  const imp = S.imports.filter(b => b.on).map(b => `<div class="card tight small"><b>${esc(b.name)}</b> · ${b.qs.length} preguntas importadas</div>`).join('');
  return bancoResumen() + `<h2 class="grp">Por módulo</h2><p class="tiny muted">Toque un módulo para ver sus preguntas.</p>${mods}${imp}`;
};

/* ---------- motor de preguntas ---------- */
let SES = null;
/* pausar y retomar: la sesión en curso se guarda sola (cada respuesta, cada 10 s con cronómetro, al salir de la pantalla o cerrar la app) */
let PAUSED = null; const SESKEY = 'ses';
function sesStore(){ if(!SES || SES.done || SES.ids.length < 2) return; const o = JSON.parse(JSON.stringify(SES)); o.el = Math.max(0, Math.floor((now()-SES.start)/1000)); o.saved = now(); delete o.start; PAUSED = o; try{ Store.set(SESKEY, o); }catch(e){} }
function sesClear(){ PAUSED = null; try{ Store.del(SESKEY); }catch(e){} }
function pauseSession(quiet){ if(!SES || SES.done) return; clearInterval(window.__tm); sesStore(); SES = null; if(!quiet && PAUSED) toast('Quedó en pausa. Lo retoma en Practicar o en Inicio.'); }
function resumeSession(){ const p = PAUSED; if(!p) return; closeModal(); SES = JSON.parse(JSON.stringify(p)); SES.start = now() - (p.el||0)*1000; delete SES.el; delete SES.saved; SES.done = false; go('quiz'); if(route === 'quiz') render(); }
function pausedInfo(p){ const r = Object.values(p.ans||{}).filter(a => a && a.sel != null).length; const rest = p.limit ? Math.max(0, p.limit - (p.el||0)) : 0;
  return `${p.mode === 'sim' ? (p.fb ? 'Simulacro con retroalimentación' : 'Simulacro') : 'Práctica'}${p.title ? ' «'+esc(p.title)+'»' : ''} de ${p.ids.length} preguntas: ${r} respondidas${p.limit ? `, quedan ${Math.floor(rest/60)}:${pad(rest%60)} de tiempo` : ''}. Va en la pregunta ${(p.i||0)+1}.`; }
function pausedCard(){ if(!PAUSED || SES) return ''; const d = new Date(PAUSED.saved || now());
  return `<div class="card" style="border-color:var(--warn)"><h3>Tiene una sesión en pausa</h3><p class="small">${pausedInfo(PAUSED)}</p><p class="tiny muted">Guardada el ${d.getDate()} de ${MESES[d.getMonth()]} a las ${d.getHours()}:${pad(d.getMinutes())}. El cronómetro queda detenido mientras está en pausa.</p><div class="grid2"><button class="btn pri" data-act="resumeSes">Retomar</button><button class="btn ghost" data-act="discardSes">Descartar</button></div></div>`; }
function startSession(ids, mode, opts={}){
  ids = ids.filter(id => QMAP[id]);
  if(!ids.length){ toast('No hay preguntas para esa selección.'); return; }
  if(PAUSED && !SES && ids.length > 1 && !opts.force){ window.__pendSes = [ids, mode, Object.assign({}, opts, { force:true })];
    modal(`<h3>Tiene una sesión en pausa</h3><p class="small">${pausedInfo(PAUSED)}</p><p class="small">Si empieza una nueva, la que está en pausa se pierde.</p><div class="grid2"><button class="btn pri" data-act="resumeSes">Retomar la pausada</button><button class="btn" data-act="discardStart">Descartarla y empezar</button></div>`); return; }
  SES = { mode, ids, i:0, ans:{}, perm:{}, start: now(), limit: opts.limit||0, flags:{}, title: opts.title||'', done:false, mix: opts.mix||null, fb: !!opts.fb };
  ids.forEach(id => { const q = QMAP[id]; SES.perm[id] = shuffle(q.o.map((_, k) => k)); });
  go('quiz');
  if(route === 'quiz') render();
}
VIEWS.quiz = () => {
  if(!SES) return PAUSED ? pausedCard() : '<p>No hay sesión activa.</p><button class="btn" data-go="practica">Ir a practicar</button>';
  const id = SES.ids[SES.i], q = QMAP[id], a = SES.ans[id] || {};
  const sim = SES.mode === 'sim', fbm = sim && SES.fb;
  const revealed = (!sim || fbm) && a.revealed;
  const perm = SES.perm[id];
  const m = MMAP[q.m] || { n:'?', t:'Importada' };
  const opts = perm.map((k, j) => {
    const o = q.o[k]; const shp = SHAPES[j % 4];
    let cls = 'opt'; if(a.sel === k) cls += ' sel';
    if(revealed){ if(o.ok) cls += ' right'; else if(a.sel === k) cls += ' wrong'; }
    return `<button class="${cls}" data-act="pick" data-k="${k}" ${revealed?'disabled':''}><span class="sh" style="background:${shp.c}">${shp.s}</span><span>${esc(o.t)}</span>${revealed && (o.ok || a.sel === k || a.showAll) && o.fb ? `<span class="fb">${o.ok?'<b>Correcta.</b> ':'<b>Por qué no.</b> '}${esc(o.fb)}</span>` : ''}</button>`;
  }).join('');
  const conf = a.sel != null && !revealed && !(sim && !fbm && a.conf) ? `<div class="small"><b>¿Qué tan seguro estás?</b></div><div class="conf">${[['seguro','Seguro'],['dudoso','Dudoso'],['adivine','Adiviné']].map(([v,t]) => `<button data-act="conf" data-v="${v}" style="${a.conf===v?'background:var(--yellow);color:#111536':''}">${t}</button>`).join('')}</div>` : '';
  const fund = revealed ? fundHtml(q) : '';
  const head = `<div class="between small"><span><b>${SES.i+1}</b> / ${SES.ids.length} · ${esc(m.n)}. ${esc(m.t)}${fbm ? ' · <span class="chip">con retroalimentación</span>' : ''}</span>${SES.limit ? `<span class="timer" id="timer"></span>` : ''}</div>
    <div class="bar" style="margin:6px 0 4px"><i style="width:${Math.round(100*(SES.i)/SES.ids.length)}%"></i></div>`;
  const nav = sim ? `<details class="card tight"><summary class="small"><b>Navegador</b> · ${Object.keys(SES.ans).filter(k=>SES.ans[k].sel!=null).length} respondidas${fbm ? ` · ${SES.ids.filter(x => SES.ans[x] && SES.ans[x].revealed && SES.ans[x].ok).length} correctas` : ''}</summary><div class="navq" style="margin-top:8px">${SES.ids.map((x,i)=>{ const ax = SES.ans[x]; const st = fbm && ax && ax.revealed ? (ax.ok ? 'background:var(--okbg);border-color:var(--ok)' : 'background:var(--badbg);border-color:var(--bad)') : ''; return `<button class="${ax&&ax.sel!=null?'a':''} ${SES.flags[x]?'f':''} ${i===SES.i?'cur':''}" ${st?`style="${st}"`:''} data-act="jump" data-i="${i}">${i+1}</button>`; }).join('')}</div></details>` : '';
  const fbx = fbm && revealed ? `<div class="grid2" style="margin-bottom:8px"><button class="btn" data-act="showAll">Ver todas las razones</button><button class="btn" data-act="askAI">Preguntar al tutor</button></div>` : fbm && a.sel == null ? '<p class="tiny muted" style="margin:0 0 8px">Elija una opción y diga qué tan seguro está: enseguida verá si acertó y por qué.</p>' : '';
  const btns = sim
    ? fbx + `<div class="grid2"><button class="btn ghost" data-act="prevQ" ${SES.i?'':'disabled'}>← Anterior</button>${SES.i < SES.ids.length-1 ? `<button class="btn pri" data-act="nextQ">Siguiente →</button>` : `<button class="btn red" data-act="finish">Entregar</button>`}</div><div class="grid2" style="margin-top:8px"><button class="btn sm" data-act="flag">${SES.flags[id]?'Quitar marca':'Marcar para revisar'}</button><button class="btn sm red" data-act="finish">Entregar ya</button></div><button class="btn ghost full" style="margin-top:8px" data-act="pauseSes">Pausar y guardar</button>`
    : revealed ? `<div class="grid2"><button class="btn" data-act="showAll">Ver todas las razones</button><button class="btn" data-act="askAI">Preguntar al tutor</button></div><button class="btn pri full" style="margin-top:10px" data-act="${SES.i < SES.ids.length-1 ? 'nextQ' : 'finish'}">${SES.i < SES.ids.length-1 ? 'Siguiente caso →' : 'Ver resultados'}</button>`
    : `<button class="btn pri full" data-act="check" ${a.sel!=null && a.conf ? '' : 'disabled'}>Comprobar</button><div class="grid2" style="margin-top:8px"><button class="btn ghost" data-act="pauseSes">Pausar y guardar</button><button class="btn ghost" data-act="finish">Terminar sesión</button></div>`;
  return head + nav + `<div class="card">${q.est === 'mm' ? `<div class="qtext stem">${esc(q.c)} ${esc(q.p)}…</div>` : `${q.c ? `<div class="caso">${esc(q.c)}</div>` : ''}<div class="qtext">${esc(q.p)}</div>`}${opts}${conf}${fund}</div>` + btns;
};
function fundHtml(q){
  const lib = q.lib && LMAP[q.lib];
  const url = q.url || (lib && lib.url);
  return `${q.ex ? `<div class="lesson exp"><h3>Explicación ampliada</h3>${md(q.ex)}</div>` : ''}<div class="fund"><dl>
    <dt>Fundamento</dt><dd><b>${esc(q.n||'—')}</b>${q.art ? ' · '+esc(q.art) : ''}</dd>
    <dt>Fuente oficial</dt><dd>${url ? `<a href="${esc(url)}" target="_blank" rel="noopener">${esc(lib ? lib.ent : 'Abrir fuente')}</a>` : esc(lib ? lib.ent : (q.fuente || 'Conocimiento técnico (no normativo)'))}${lib ? ` · <a href="#ley-${lib.id}">en la biblioteca</a>` : ''}</dd>
    <dt>Dificultad · Bloom · Familia</dt><dd><span class="diff">${'●'.repeat(Math.min(3,q.d||2))}${'○'.repeat(3-Math.min(3,q.d||2))}</span> · nivel ${q.b||3} · ${esc(FAM[q.f]||q.f||'—')}</dd>
    <dt>Estado</dt><dd>${q.v===false ? '<span class="chip pend">Banco externo sin verificar: contrasta con la norma</span>' : '<span class="chip ver">Verificada</span>'} <span class="tiny muted">${esc(SRCN[q.src]||q.src||'')}</span></dd>
  </dl>${q.r ? `<div class="recuerda" style="margin-bottom:0">${esc(q.r)}</div>` : ''}</div>`;
}
const FAM = { quien:'¿Quién es competente?', quesigue:'¿Qué sigue?', cuando:'¿Cuándo? (plazos)', quepasa:'¿Qué pasa si…?', mejor:'¿Qué es lo mejor?', contrastado:'Caso contrastado', comprension:'Comprensión situada', calculo:'Cálculo aplicado' };
const SRCN = { 'claude-2026-12':'Banco nuevo (dic. 2026)', 'simulador-car':'Simulador CAR (días 1-4)', 'banco-360':'Banco externo 360', 'import':'Importada', 'banco-2026-12':'Banco ampliado (v2.1 a 2.5)', 'mision-merito':'Banco privado importado', 'estilo-examen':'Estilo examen' };

AFTER.quiz = () => {
  clearInterval(window.__tm);
  if(SES && SES.limit){
    const tick = () => { const el = $('#timer'); if(!el){ clearInterval(window.__tm); return; } const rest = SES.limit - Math.floor((now()-SES.start)/1000); if(rest <= 0){ clearInterval(window.__tm); toast('Se acabó el tiempo.'); finishSession(); return; } el.textContent = Math.floor(rest/60)+':'+pad(rest%60); el.classList.toggle('low', rest < Math.min(300, Math.ceil(SES.limit/5))); if(rest % 10 === 0) sesStore(); };
    tick(); window.__tm = setInterval(tick, 1000);
  }
};
function finishSession(){
  if(!SES) return;
  clearInterval(window.__tm);
  const sim = SES.mode === 'sim';
  if(sim){
    // registrar todas las respuestas al final
    let ok = 0, n = 0, xp = 0;
    SES.ids.forEach(id => { const a = SES.ans[id]; const q = QMAP[id]; if(!a || a.sel == null){ return; } n++; const good = !!q.o[a.sel].ok; a.ok = good; if(good){ ok++; xp += 4*(q.d||2); } recordAnswer(q, a.sel, a.conf || 'dudoso', good, 'sim'); });
    const res = { date: today(), n: SES.ids.length, ok, sec: Math.floor((now()-SES.start)/1000), por:{}, dif:[[0,0],[0,0],[0,0]] }; if(SES.mix) res.mix = SES.mix;
    SES.ids.forEach(id => { const q = QMAP[id], a = SES.ans[id], b = res.dif[dlev(q)-1]; b[1]++; if(a && a.ok) b[0]++; });
    SES.ids.forEach(id => { const q = QMAP[id]; const a = SES.ans[id]; const p = res.por[q.m] || (res.por[q.m] = [0,0]); p[1]++; if(a && a.ok) p[0]++; });
    res.q = SES.ids.map(id => { const a = SES.ans[id] || {}; return [id, a.sel == null ? -1 : a.sel, a.conf || '', SES.flags[id] ? 1 : 0]; }); if(SES.fb) res.fb = 1;
    S.sims.push(res); SES.simIdx = S.sims.length - 1; save('sims'); addXP(xp + 50 + (res.ok/res.n >= .8 ? 60 : 0), 'simulacro');
  }
  SES.done = true; SES.end = now(); sesClear();
  go('res'); if(route === 'res') render();
}
const CONFN = { seguro:'dijo «seguro»', dudoso:'dijo «dudoso»', adivine:'dijo «adiviné»' };
function revItem(q, sel, conf, flag, num){
  if(sel != null && sel < 0) sel = null;
  const ok = sel != null && q.o[sel] && q.o[sel].ok;
  const st = sel == null ? '<span class="chip pend">sin responder</span>' : ok ? '<span class="chip of">acertada</span>' : '<span class="chip pend">fallada</span>';
  const opts = q.o.map((o, k) => { const sh = SHAPES[k % 4]; return `<div class="opt ${o.ok ? 'right' : k === sel ? 'wrong' : ''}" style="cursor:default"><span class="sh" style="background:${sh.c}">${sh.s}</span><span>${k === sel ? '<b>Su respuesta:</b> ' : ''}${esc(o.t)}</span>${o.fb ? `<span class="fb">${o.ok ? '<b>Correcta.</b> ' : '<b>Por qué no.</b> '}${esc(o.fb)}</span>` : ''}</div>`; }).join('');
  return `<details style="border-top:2px dashed rgba(0,0,0,.12);padding:8px 0"><summary class="small"><b>${num}.</b> ${st}${flag ? ' <span class="chip">marcada</span>' : ''}${conf ? ` <span class="tiny muted">${esc(CONFN[conf] || conf)}</span>` : ''}<br><b>${esc(q.est === 'mm' ? (q.c||'').slice(0,110)+'…' : q.p)}</b></summary><div style="margin-top:8px">${q.est === 'mm' ? `<div class="qtext stem">${esc(q.c)} ${esc(q.p)}…</div>` : `${q.c ? `<div class="caso small">${esc(q.c)}</div>` : ''}<div class="qtext">${esc(q.p)}</div>`}${opts}${fundHtml(q)}</div></details>`;
}
function simRow(s, i){ return `<div class="between small" style="padding:6px 0;gap:8px"><span>${esc(s.date)} · ${s.n} preguntas · ${fmtMin(s.sec)}${s.mix ? ` · dif. ${s.mix.join('/')} %` : ''}${s.fb ? ' · con retroalimentación' : ''}</span><span class="row" style="gap:6px;flex-wrap:nowrap;align-items:center"><b style="color:${s.ok/s.n>=.8?'var(--ok)':s.ok/s.n>=.65?'var(--warn)':'var(--bad)'}">${pct(s.ok,s.n)}%</b>${Array.isArray(s.q) ? `<button class="btn sm" data-go="rev-${i}">Repasar</button>` : ''}</span></div>`; }
VIEWS.sims = () => { const L = S.sims.map((s, i) => [s, i]).reverse();
  return L.length ? `<p class="small">Toque «Repasar» para ver cada pregunta con su retroalimentación.</p><div class="card">${L.map(([s, i]) => simRow(s, i)).join('')}</div>${L.some(([s]) => !Array.isArray(s.q)) ? '<p class="tiny muted">Los simulacros sin botón se hicieron antes de esta actualización y no guardaron el detalle de cada pregunta.</p>' : ''}` : '<p class="muted">Aún no hay simulacros.</p><button class="btn pri" data-go="practica">Ir a practicar</button>'; };
VIEWS.rev = arg => {
  const [si, fl] = String(arg || '').split('-'); const i = +si, s = S.sims[i];
  if(!s) return '<p>No se encontró ese simulacro.</p><button class="btn" data-go="sims">Ver mis simulacros</button>';
  const p = pct(s.ok, s.n);
  const head = `<div class="card sky"><div class="between"><div><h2 style="margin:0">${p}%</h2><div class="small">${s.ok} de ${s.n} correctas · ${esc(s.date)} · ${fmtMin(s.sec)}</div></div><div class="big">${p>=80?'★':p>=65?'◆':'▲'}</div></div><p class="tiny" style="margin:6px 0 0">${s.fb ? 'Hecho con retroalimentación inmediata' : 'Hecho con retroalimentación al final'}${s.mix ? ` · dif. ${s.mix.join('/')} %` : ''}</p></div>`;
  if(!Array.isArray(s.q)) return head + '<div class="card"><p class="small">Este simulacro se hizo antes de esta actualización y no guardó el detalle de cada pregunta, así que no se puede repasar. Los simulacros que haga desde ahora quedan guardados para repasarlos.</p></div><button class="btn pri full" data-go="practica">Ir a practicar</button>';
  const items = s.q.map((r, k) => ({ k, id: r[0], sel: r[1] < 0 ? null : r[1], conf: r[2], flag: !!r[3], q: QMAP[r[0]] }));
  const bad = it => it.sel == null || !it.q || !it.q.o[it.sel] || !it.q.o[it.sel].ok;
  const F = { t:['Todas', () => true], f:['Falladas', bad], d:['Acertadas con duda', it => !bad(it) && it.conf && it.conf !== 'seguro'], m:['Marcadas', it => it.flag] };
  const cur = F[fl] ? fl : 't', list = items.filter(F[cur][1]);
  const tabs = `<div class="row" style="margin:8px 0;gap:6px">${Object.entries(F).map(([k, [t, fn]]) => `<button class="btn sm ${k === cur ? 'pri' : ''}" data-go="rev-${i}-${k}">${t} <span class="chip">${items.filter(fn).length}</span></button>`).join('')}</div>`;
  const miss = list.filter(it => !it.q).length;
  const body = list.filter(it => it.q).map(it => revItem(it.q, it.sel, it.conf, it.flag, it.k + 1)).join('') || '<p class="muted small">No hay preguntas en este filtro.</p>';
  const nWrong = items.filter(it => it.q && bad(it)).length;
  return head + tabs + `<p class="tiny muted">Toque cada pregunta para ver el caso, las cuatro opciones con la razón de cada una y el fundamento.</p><div class="card">${body}${miss ? `<p class="tiny muted">${miss} de estas preguntas ya no están en el banco (por ejemplo, de un banco importado que se desactivó).</p>` : ''}</div>
  <div class="grid2"><button class="btn yel" data-act="revRetry" data-i="${i}" ${nWrong ? '' : 'disabled'}>Practicar las falladas</button><button class="btn" data-act="revAgain" data-i="${i}">Repetirlo con retroalimentación</button></div><button class="btn ghost full" style="margin-top:8px" data-go="sims">Todos mis simulacros</button>`;
};
function difCard(){ const b = [[0,0],[0,0],[0,0]]; SES.ids.forEach(id => { const q = QMAP[id], a = SES.ans[id], x = b[dlev(q)-1]; x[1]++; if(a && a.sel != null && q.o[a.sel].ok) x[0]++; });
  return `<div class="card"><h3>Por dificultad</h3>${b.map((x,i) => x[1] ? `<div class="between small" style="margin:6px 0"><span><span class="diff">${'●'.repeat(i+1)}${'○'.repeat(2-i)}</span> Dificultad ${i+1}</span><b>${x[0]}/${x[1]}</b></div><div class="bar ${x[0]/x[1]>=.8?'g':x[0]/x[1]>=.65?'y':'r'}"><i style="width:${pct(x[0],x[1])}%"></i></div>` : '').join('')}</div>`; }
VIEWS.res = () => {
  if(!SES) return '<p>Sin resultados.</p>';
  const n = SES.ids.length; let ok = 0, ans = 0; const byM = {};
  SES.ids.forEach(id => { const a = SES.ans[id]; const q = QMAP[id]; const b = byM[q.m] || (byM[q.m] = [0,0]); b[1]++; if(a && a.sel != null){ ans++; if(q.o[a.sel].ok){ ok++; b[0]++; } } });
  const p = pct(ok, n);
  const msg = p >= 90 ? 'Nivel de primer lugar. Sostenlo con simulacros largos.' : p >= 80 ? 'Zona de elegible. Ataca los ejes en rojo.' : p >= 65 ? 'Por encima del mínimo de 65, pero lejos de la meta: refuerza lo fallado.' : 'Por debajo del mínimo aprobatorio de 65: vuelve a la teoría de los módulos en rojo.';
  const wrong = SES.ids.filter(id => { const a = SES.ans[id]; return !a || a.sel == null || !QMAP[id].o[a.sel].ok; });
  return `<div class="card sky"><div class="between"><div><h1>${p}%</h1><div>${ok} de ${n} correctas · ${fmtMin((SES.end-SES.start)/1000)}</div></div><div class="big">${p>=80?'★':p>=65?'◆':'▲'}</div></div><p class="small" style="margin:6px 0 0">${msg}</p></div>
  ${difCard()}
  <div class="card"><h3>Por módulo</h3>${Object.entries(byM).map(([mid, b]) => `<div class="between small" style="margin:6px 0"><span>${esc((MMAP[mid]||{}).t||mid)}</span><b>${b[0]}/${b[1]}</b></div><div class="bar ${b[0]/b[1]>=.8?'g':b[0]/b[1]>=.65?'y':'r'}"><i style="width:${pct(b[0],b[1])}%"></i></div>`).join('')}</div>
  <div class="card"><h3>Revisión de lo fallado (${wrong.length})</h3>${wrong.map(id => { const a = SES.ans[id] || {}; return revItem(QMAP[id], a.sel, a.conf, SES.flags[id], SES.ids.indexOf(id)+1); }).join('') || '<p class="muted">Nada que revisar.</p>'}</div>
  <div class="grid2"><button class="btn yel" data-act="retryWrong" ${wrong.length?'':'disabled'}>Repetir falladas</button><button class="btn pri" data-go="practica">Nueva práctica</button></div>${SES.simIdx != null ? `<button class="btn full" style="margin-top:8px" data-go="rev-${SES.simIdx}">Repasar todas las preguntas con su retroalimentación</button>` : ''}`;
};

/* ---------- fichas ---------- */
let FL = null;
VIEWS.fichas = () => {
  const due = cardsDue();
  const tot = CARDS.filter(c => modInFocus(MMAP[c.m]||{opec:['T']})).length;
  const learned = CARDS.filter(c => S.cards[c.id] && S.cards[c.id].reps > 0).length;
  if(FL && FL.list.length && FL.i < FL.list.length) return flashHtml();
  return `<div class="card sky"><h2>Repetición espaciada</h2><p class="small">Cada ficha es un mini caso: lee la situación, responde en voz alta o mentalmente y luego voltea. Califica con honestidad; el algoritmo (SM-2) decide cuándo vuelve.</p>
    <div class="grid3"><div class="stat"><b>${due.length}</b><span>tocan hoy</span></div><div class="stat"><b>${learned}</b><span>en memoria</span></div><div class="stat"><b>${tot}</b><span>total</span></div></div>
    <button class="btn pri full" style="margin-top:12px" data-act="flashStart" ${due.length?'':'disabled'}>Repasar las que tocan (${Math.min(due.length, 40)})</button></div>
  <div class="card"><h3>Por módulo</h3>${MODS.map(m => { const cs = CARDS.filter(c => c.m === m.id); if(!cs.length) return ''; const d = cs.filter(c => { const s = S.cards[c.id]; return !s || s.due <= today(); }).length; return `<div class="between" style="padding:6px 0"><span class="small"><b>${esc(m.n)}.</b> ${esc(m.t)}</span><button class="btn sm" data-act="cardsMod" data-m="${m.id}">${d}/${cs.length}</button></div>`; }).join('')}</div>`;
};
function flashHtml(){
  const c = CMAP[FL.list[FL.i]]; const m = MMAP[c.m] || { t:'' };
  return `<div class="between small"><span>${FL.i+1} / ${FL.list.length} · ${esc(m.t)}</span><button class="btn sm ghost" data-act="flashStop">Salir</button></div>
  <div class="flash ${FL.flip?'flip':''}" data-act="flip"><div class="in">
    <div class="face"><div class="k">Situación</div><div style="font-size:1.12rem;font-weight:700;margin-top:6px">${esc(c.f)}</div><div class="tiny muted" style="margin-top:auto">Toca para voltear</div></div>
    <div class="face back"><div class="k">Decisión y norma</div><div style="font-weight:700;margin-top:6px">${esc(c.r)}</div>${c.ref?`<div class="tiny muted" style="margin-top:8px">${esc(c.ref)}</div>`:''}</div>
  </div></div>
  ${FL.flip ? `<div class="grades">${[[0,'Otra vez','<1 min','red'],[3,'Difícil','','yel'],[4,'Bien','','ok'],[5,'Fácil','','pri']].map(([g,t,s,cl]) => `<button class="btn ${cl}" data-act="grade" data-g="${g}">${t}<small>${s || nextIntLabel(c.id, g)}</small></button>`).join('')}</div>` : `<button class="btn pri full" data-act="flip">Mostrar respuesta</button>`}`;
}
function nextIntLabel(id, g){ const c = S.cards[id] || { ef:2.5, int:0, reps:0 }; const reps = c.reps+1; const i = reps === 1 ? 1 : reps === 2 ? (g===5?4:3) : Math.round(c.int*c.ef*(g===3?.8:g===5?1.25:1)); return i+' d'; }


/* ---------- preguntas y respuestas (M23) ---------- */
const PYR = DATA.pyr || [], PYRMAP = Object.fromEntries(PYR.map(p => [p.id, p])), EJES = DATA.ejes || [];
const PYSUB = Object.fromEntries(EJES.flatMap(([e, t, c, subs]) => subs.map(([s, st]) => [s, st])));
const pySabe = id => !!(S.pyr[id] && S.pyr[id].k);
let PY = null;
VIEWS.pyr = () => {
  if(PY && PY.list.length && PY.i < PY.list.length) return pyItemHtml();
  const known = PYR.filter(p => pySabe(p.id)).length;
  return `<div class="card sky"><h2>Preguntas y respuestas del sector ambiente</h2><p class="small">Lee la pregunta y respóndela en voz alta o mentalmente antes de ver la respuesta. Después marca <b>Lo sabía</b> o <b>Repasar</b>: las que marques para repasar vuelven primero.</p>
    <div class="grid3"><div class="stat"><b>${known}</b><span>sabidas</span></div><div class="stat"><b>${PYR.length-known}</b><span>pendientes</span></div><div class="stat"><b>${PYR.length}</b><span>total</span></div></div>
    <div class="grid2" style="margin-top:12px"><button class="btn pri" data-act="pyStart" data-s="*">Repasar pendientes</button><button class="btn" data-act="pyStart" data-s="?">10 al azar</button></div></div>
  ${EJES.map(([e, t, c, subs]) => `<h2 class="grp">${esc(t)}</h2><div class="card tight" style="background:${c};color:#111536">${subs.map(([s, st]) => { const ps = PYR.filter(p => p.s === s); const k = ps.filter(p => pySabe(p.id)).length; return `<div class="between" style="padding:6px 0"><span class="small"><b>${esc(st)}</b> · ${k} de ${ps.length} sabidas</span><button class="btn sm" data-act="pyStart" data-s="${s}">Repasar</button></div>`; }).join('')}</div>`).join('')}
  <button class="btn full" data-go="mod-M23">Módulo 23: lecciones en cifras y casos estilo examen</button>`;
};
function pyItemHtml(){
  const p = PYRMAP[PY.list[PY.i]];
  return `<div class="between small"><span>${PY.i+1} / ${PY.list.length} · ${esc(PYSUB[p.s]||'')}</span><button class="btn sm ghost" data-act="pyStop">Salir</button></div>
  <div class="card"><div class="tiny muted">Pregunta ${PYR.indexOf(p)+1}${p.v===false?' · <span class="chip pend">verificar</span>':''}</div><h2 style="margin-top:6px">${esc(p.q)}</h2></div>
  ${PY.show ? `<div class="card lesson"><div class="tiny muted">Respuesta</div>${md(p.a + (p.r ? '\n\n> ' + p.r : ''))}<p class="tiny muted" style="margin-top:8px">${esc(p.n)}</p></div>
  <div class="grid2"><button class="btn yel" data-act="pyGrade" data-k="0">Repasar</button><button class="btn ok" data-act="pyGrade" data-k="1">Lo sabía</button></div>`
  : `<button class="btn pri full" data-act="pyShow">Ver respuesta</button>`}`;
}
function pyOrder(arr){ const rep = arr.filter(p => S.pyr[p.id] && !S.pyr[p.id].k), nuevas = arr.filter(p => !S.pyr[p.id]); return rep.concat(shuffle(nuevas)).map(p => p.id); }

/* ---------- más ---------- */
VIEWS.mas = () => {
  const items = [['notas','Notas clave','Plazos, órdenes, Excel, Power BI, calidad del agua y más'],['info','OPEC, ejes y prueba','Qué se evalúa, oficial vs inferido'],['biblio','Biblioteca normativa','Normas con artículos clave y enlaces'],['terminos','Tabla de términos','Todos los plazos en un solo lugar'],['cal','Calendario','Plan por días hasta el examen'],['banco','Banco de preguntas','Cuántas hay en total, por bloque y por módulo'],['stats','Estadísticas','Acierto por eje, dificultad y confianza'],['audio','Audioclases','Guiones con voz del teléfono y tus audios'],['ia','Tutor IA','Dudas puntuales cuando haya señal'],['logros','Logros','Insignias y niveles'],['datos','Importar y exportar','Bancos JSON y copia de seguridad'],['ajustes','Ajustes','Tema oscuro, letra, OPEC, meta']];
  return items.map(([r,t,d]) => `<div class="card tight" data-go="${r}" style="cursor:pointer"><div class="between"><div><b class="baloo" style="font-size:1.1rem">${t}</b><div class="small muted">${d}</div></div>${svgI('<path d="M9 6l6 6-6 6"/>')}</div></div>`).join('') + `<a class="card tight" href="https://ingeogeek.github.io/estudio-car-cnsc/descargas/" target="_blank" rel="noopener" style="display:block;color:inherit;text-decoration:none"><div class="between"><div><b class="baloo" style="font-size:1.1rem">Descargas y código</b><div class="small muted">Respaldo en un archivo, pódcast, LEEME y código fuente (abre la página web)</div></div>${svgI('<path d="M9 6l6 6-6 6"/>')}</div></a>` + `<p class="tiny muted" style="text-align:center">Versión ${esc(APPV)} · datos guardados en este teléfono (${Store.ok()?'IndexedDB':'almacenamiento local'})</p>`;
};
VIEWS.info = () => {
  const M = DATA.meta;
  return M.opecs.map(o => `<div class="card"><div class="row tiny"><span class="chip of">Oficial</span><span class="chip">OPEC ${o.id}</span><span class="chip">${o.vacantes} vacantes</span></div>
    <h2>${esc(o.nombre)}</h2><p class="small">${esc(o.proposito)}</p>
    <p class="small"><b>Sedes:</b> ${o.sedes.map(esc).join(' · ')}</p>
    <details><summary><b>Funciones esenciales (${o.funciones.length})</b></summary><ol class="small">${o.funciones.map(f => `<li>${esc(f.t)}</li>`).join('')}</ol></details>
    <details><summary><b>Conocimientos básicos</b></summary><ul class="small">${o.conocimientos.map(k => `<li>${esc(k)}</li>`).join('')}</ul></details>
    <p class="tiny muted">${esc(o.fuente)}</p></div>`).join('') +
  `<div class="card"><h2>Cómo se califica</h2>${md(M.prueba)}</div>
   <div class="card"><h2>Ejes oficiales e inferidos</h2>${md(M.ejesNota)}<div class="tbl"><table class="lesson"><thead><tr><th>Módulo</th><th>Tipo</th><th>Base</th></tr></thead><tbody>${MODS.map(m => `<tr><td>${esc(m.n)}. ${esc(m.t)}</td><td>${m.tipo}</td><td class="small">${esc(m.base||'')}</td></tr>`).join('')}</tbody></table></div></div>`;
};
VIEWS.biblio = () => {
  return `<input id="libq" placeholder="Buscar norma, artículo o tema" style="margin:8px 0"><div id="libl">${libList('')}</div>`;
};
function libList(qq){
  qq = qq.toLowerCase();
  return LIB.filter(l => !qq || (l.norma+' '+l.titulo+' '+(l.arts||[]).map(a=>a.a+' '+a.r).join(' ')).toLowerCase().includes(qq))
    .map(l => `<div class="card tight" data-go="ley-${l.id}" style="cursor:pointer"><b>${esc(l.norma)}</b> ${l.v===false?'<span class="chip pend">verificar</span>':''}<div class="small muted">${esc(l.titulo)}</div></div>`).join('') || '<p class="muted">Sin resultados.</p>';
}
AFTER.biblio = () => { const i = $('#libq'); if(i) i.addEventListener('input', () => { $('#libl').innerHTML = libList(i.value); }); };
VIEWS.ley = id => {
  const l = LMAP[id]; if(!l) return '<p>No encontrada.</p>';
  const qs = QS.filter(q => q.lib === id).length;
  return `<div class="card"><h2>${esc(l.norma)}</h2><p class="small">${esc(l.titulo)}</p>
    <p class="small"><b>Entidad o compilación:</b> ${esc(l.ent)}${l.url?` · <a href="${esc(l.url)}" target="_blank" rel="noopener">abrir fuente oficial</a>`:''}</p>
    ${l.vig?`<div class="recuerda">${esc(l.vig)}</div>`:''}${l.nota?`<p class="small muted">${esc(l.nota)}</p>`:''}</div>
  <div class="card lesson"><h3>Artículos clave</h3><div class="tbl"><table><thead><tr><th>Artículo</th><th>Qué dice (en mis palabras)</th></tr></thead><tbody>${(l.arts||[]).map(a => `<tr><td><b>${esc(a.a)}</b></td><td>${esc(a.r)}</td></tr>`).join('')}</tbody></table></div></div>
  ${qs ? `<button class="btn yel full" data-act="startLib" data-id="${id}">Practicar ${qs} casos con esta norma</button>` : ''}`;
};
VIEWS.terminos = () => `<div class="card lesson">${md(DATA.terminos)}</div>`;

/* estadísticas */
VIEWS.stats = () => {
  const all = Object.values(S.qs); const n = all.reduce((a,s)=>a+s.n,0), ok = all.reduce((a,s)=>a+s.ok,0);
  const cs = confStats();
  const byD = [1,2,3].map(d => { let a=0,b=0; QS.filter(q=>(q.d||2)===d).forEach(q=>{ const s=S.qs[q.id]; if(s){ a+=s.ok; b+=s.n; } }); return [d,a,b]; });
  const byB = {}; QS.forEach(q => { const s = S.qs[q.id]; if(!s) return; const k = q.b||3; const x = byB[k] || (byB[k]=[0,0]); x[0]+=s.ok; x[1]+=s.n; });
  const tipo = { oficial:[0,0], inferido:[0,0] }; QS.forEach(q => { const s = S.qs[q.id]; if(!s) return; const m = MMAP[q.m]; const t = m && m.tipo === 'inferido' ? 'inferido' : 'oficial'; tipo[t][0]+=s.ok; tipo[t][1]+=s.n; });
  const days = []; for(let i=13;i>=0;i--){ const d = addDays(today(), -i); days.push([d, S.days[d] ? S.days[d].sec : 0]); }
  const maxS = Math.max(1, ...days.map(x=>x[1]));
  const sims = S.sims.slice(-12);
  const weak = MODS.filter(modInFocus).map(m => [m, modMastery(m.id)]).filter(([,x]) => x.seen && x.acc < .8).sort((a,b) => a[1].acc - b[1].acc);
  const totSec = Object.values(S.days).reduce((a,d)=>a+d.sec,0);
  return `<div class="grid3"><div class="stat"><b>${pct(ok,n)}%</b><span>acierto global</span></div><div class="stat"><b>${n}</b><span>respuestas</span></div><div class="stat"><b>${fmtMin(totSec)}</b><span>de estudio</span></div></div>
  <div class="card"><h3>Acierto por módulo</h3><p class="tiny muted">Verde ≥ 80 % · ámbar 65-79 % · rojo &lt; 65 %</p>${MODS.map(m => { const x = modMastery(m.id); return `<div style="margin:7px 0"><div class="between small"><span>${esc(m.n)}. ${esc(m.t)}</span><b>${x.seen?Math.round(x.acc*100)+'%':'—'}</b></div><div class="bar ${x.acc>=.8?'g':x.acc>=.65?'y':x.seen?'r':''}"><i style="width:${Math.round(x.acc*100)}%"></i></div></div>`; }).join('')}</div>
  ${weak.length ? `<div class="card yel"><h3>Estudia más</h3>${weak.map(([m,x]) => `<div class="between small" style="padding:4px 0"><span>${esc(m.t)} · ${Math.round(x.acc*100)}%</span><button class="btn sm" data-act="startMod" data-m="${m.id}">Practicar</button></div>`).join('')}</div>` : ''}
  <div class="card"><h3>Calibración de la confianza</h3><p class="small muted">Si aciertas poco cuando dices «seguro», tienes conceptos mal aprendidos: esos van primero.</p>${Object.entries(cs).map(([k,v]) => `<div class="between small" style="margin:5px 0"><span>${({seguro:'Seguro',dudoso:'Dudoso',adivine:'Adiviné'})[k]} (${v.n})</span><b>${v.n?pct(v.ok,v.n)+'%':'—'}</b></div><div class="bar ${k==='seguro'?'g':k==='dudoso'?'y':'r'}"><i style="width:${pct(v.ok,v.n)}%"></i></div>`).join('')}</div>
  <div class="card"><h3>Por dificultad, Bloom y tipo de eje</h3><div class="grid3">${byD.map(([d,a,b]) => `<div class="stat"><b>${b?pct(a,b)+'%':'—'}</b><span>${'●'.repeat(d)} dif. ${d}</span></div>`).join('')}</div>
    <div class="row small" style="margin-top:10px">${Object.entries(byB).sort().map(([k,v]) => `<span class="chip">Bloom ${k}: ${pct(v[0],v[1])}%</span>`).join('')}</div>
    <div class="row small" style="margin-top:8px"><span class="chip of">Oficiales: ${tipo.oficial[1]?pct(tipo.oficial[0],tipo.oficial[1])+'%':'—'}</span><span class="chip inf">Inferidos: ${tipo.inferido[1]?pct(tipo.inferido[0],tipo.inferido[1])+'%':'—'}</span></div></div>
  <div class="card"><h3>Minutos de estudio (14 días)</h3><svg viewBox="0 0 280 110" width="100%" role="img" aria-label="Minutos por día">${days.map(([d,s],i) => { const h = Math.round(80*s/maxS); return `<rect x="${i*20+3}" y="${92-h}" width="14" height="${h}" rx="3" fill="var(--water)" stroke="var(--line)" stroke-width="1.5"/><text x="${i*20+10}" y="106" font-size="8" text-anchor="middle" fill="currentColor">${parseD(d).getDate()}</text>`; }).join('')}<line x1="0" x2="280" y1="${92-Math.round(80*S.settings.goalMin*60/maxS)}" y2="${92-Math.round(80*S.settings.goalMin*60/maxS)}" stroke="var(--red)" stroke-dasharray="4 3" stroke-width="1.5" ${S.settings.goalMin*60>maxS?'opacity="0"':''}/></svg></div>
  <div class="card"><h3>Simulacros</h3>${sims.length ? `<svg viewBox="0 0 280 120" width="100%" role="img" aria-label="Evolución de simulacros"><line x1="0" x2="280" y1="${110-0.65*100}" y2="${110-0.65*100}" stroke="var(--red)" stroke-dasharray="4 3"/><line x1="0" x2="280" y1="${110-0.8*100}" y2="${110-0.8*100}" stroke="var(--ok)" stroke-dasharray="4 3"/><polyline fill="none" stroke="var(--water)" stroke-width="3" points="${sims.map((s,i)=>`${10+i*(260/Math.max(1,sims.length-1))},${110-100*s.ok/s.n}`).join(' ')}"/>${sims.map((s,i)=>`<circle cx="${10+i*(260/Math.max(1,sims.length-1))}" cy="${110-100*s.ok/s.n}" r="4" fill="var(--yellow)" stroke="var(--line)" stroke-width="1.5"/>`).join('')}</svg><p class="tiny muted">Línea roja: mínimo aprobatorio (65). Verde: meta (80).</p>` : '<p class="muted small">Sin simulacros todavía.</p>'}</div>
  <button class="btn full" data-act="copyReport">Copiar retroalimentación para pegar en el chat</button>`;
};

/* logros */
VIEWS.logros = () => { const lv = level(); return `<div class="card sky"><h2>Nivel ${lv.lv}: ${esc(lv.name)}</h2><div class="bar y"><i style="width:${Math.round(lv.prog*100)}%"></i></div><p class="small">${S.xp} XP · faltan ${lv.falta} para subir.</p><p class="tiny">XP: caso correcto = 4 × dificultad (más en simulacro), error = 1 por el esfuerzo, lección = 15, ficha = 1-3, meta diaria = 40.</p></div>` + BADGES.map(b => `<div class="card tight" style="${S.badges[b.id]?'':'opacity:.55'}"><div class="between"><div><b>${esc(b.t)}</b><div class="small muted">${esc(b.d)}</div></div><span class="chip ${S.badges[b.id]?'of':''}">${S.badges[b.id]?fmtFecha(S.badges[b.id]):'pendiente'}</span></div></div>`).join(''); };

/* ---------- calendario y plan ---------- */
function planDays(){
  const st = S.settings.startDate || today();
  const ex = S.settings.examDate; const end = ex ? addDays(ex, -1) : addDays(st, 59);
  const n = Math.max(1, diffDays(st, end) + 1);
  const ordered = DATA.orden[S.settings.focus] || DATA.orden['250015'];
  const mods = ordered.filter(id => MMAP[id]);
  const plan = {}; const weights = mods.map(id => MMAP[id].peso || 1); const W = weights.reduce((a,b)=>a+b,0);
  const studyDays = []; for(let i=0;i<n;i++){ const d = addDays(st, i); const left = n - i; if(left <= 2) plan[d] = { tipo:'final', t: left === 1 ? 'Víspera: solo fichas de prioritarios y descanso' : 'Simulacro completo + repaso de errores' }; else if((i+1) % 7 === 0) plan[d] = { tipo:'sim', t:'Simulacro cronometrado + clasificar errores' }; else studyDays.push(d); }
  let k = 0; mods.forEach((id, j) => { const cnt = Math.max(1, Math.round(studyDays.length * weights[j] / W)); for(let c=0; c<cnt && k<studyDays.length; c++, k++) plan[studyDays[k]] = { tipo:'mod', m:id, t:MMAP[id].t, part:c+1, of:cnt }; });
  while(k < studyDays.length){ plan[studyDays[k]] = { tipo:'mix', t:'Sesión adaptativa intercalada + fichas' }; k++; }
  return plan;
}
let _plan = null, _planKey = '';
function planFor(d){ const key = [S.settings.startDate, S.settings.examDate, S.settings.focus].join('|'); if(key !== _planKey){ _plan = planDays(); _planKey = key; } return _plan[d]; }
function planHtml(p){
  if(p.tipo === 'mod'){ const m = MMAP[p.m]; const ls = m.micro; const per = Math.ceil(ls.length / p.of); const sl = ls.slice((p.part-1)*per, p.part*per); return `<p><b>${esc(m.n)}. ${esc(m.t)}</b> <span class="chip">parte ${p.part} de ${p.of}</span></p><ol class="small">${sl.map(l => `<li><a href="#lec-${l.id}">${esc(l.t)}</a>${S.lessons[l.id]?' ✓':''}</li>`).join('')}<li>Casos del módulo (15-20) con confianza</li><li>Fichas que tocan hoy</li><li>Audioclase en traslados</li></ol><div class="grid2"><button class="btn sm pri" data-go="lec-${(sl[0]||ls[0]).id}">Teoría</button><button class="btn sm yel" data-act="startMod" data-m="${m.id}">Casos</button></div>`; }
  if(p.tipo === 'sim') return `<p><b>${esc(p.t)}</b></p><p class="small">40 preguntas en 60 minutos. Después, en Estadísticas, revisa la calibración y repite las falladas.</p><button class="btn sm pri" data-go="practica">Ir al simulacro</button>`;
  return `<p><b>${esc(p.t)}</b></p><button class="btn sm yel" data-act="startAdaptive">Empezar</button>`;
}
let calMonth = null;
VIEWS.cal = () => {
  const base = calMonth || today().slice(0,7);
  const [y, mo] = base.split('-').map(Number); const first = new Date(y, mo-1, 1); const startW = (first.getDay()+6)%7; const dim = new Date(y, mo, 0).getDate();
  let cells = ''; for(let i=0;i<startW;i++) cells += '<div class="d o"></div>';
  for(let d=1; d<=dim; d++){ const ds = y+'-'+pad(mo)+'-'+pad(d); const D = S.days[ds]; const p = planFor(ds); const isEx = ds === S.settings.examDate; const past = ds < today();
    const cls = ['d', ds===today()?'today':'', isEx?'exam':D&&D.done?'done':(past && p && (!D || D.sec < 300))?'miss':''].join(' ');
    cells += `<button class="${cls}" data-act="calDay" data-d="${ds}">${d}${p&&!isEx?`<i style="background:${p.tipo==='mod'?MMAP[p.m].color:p.tipo==='sim'?'var(--red)':'var(--yellow)'}"></i>`:''}</button>`; }
  return `<div class="card"><div class="between"><button class="btn sm" data-act="calNav" data-n="-1">←</button><h2 style="margin:0">${MESES[mo-1]} ${y}</h2><button class="btn sm" data-act="calNav" data-n="1">→</button></div>
    <div class="cal" style="margin-top:10px">${['L','M','M','J','V','S','D'].map(x=>`<div class="h">${x}</div>`).join('')}${cells}</div>
    <p class="tiny muted">Verde: meta cumplida · rojo: día planeado sin estudio · punto: módulo del día · borde amarillo: hoy.</p></div>
  <div class="card"><h3>Configurar el plan</h3>
    <label class="f">Fecha del examen (cuando salga la citación)</label><input type="date" id="exD" value="${esc(S.settings.examDate)}">
    <label class="f">Inicio del plan</label><input type="date" id="stD" value="${esc(S.settings.startDate||today())}">
    <label class="f">Meta diaria (minutos)</label><input type="number" id="goal" min="15" max="600" value="${S.settings.goalMin}">
    <button class="btn pri full" style="margin-top:12px" data-act="savePlan">Guardar y recalcular</button>
    <p class="tiny muted">Sin fecha de examen, el plan se arma a 60 días. Cada 7.º día es simulacro; los dos últimos, simulacro final y víspera liviana.</p></div>`;
};

/* ---------- audio (TTS + archivos) ---------- */
const Audio_ = { playing:false, queue:[], idx:0, title:'', paras:[], cur:null };
function voices(){ try{ return speechSynthesis.getVoices().filter(v => /^es/i.test(v.lang)); }catch(e){ return []; } }
function speakText(title, text){
  if(!('speechSynthesis' in window)){ toast('Este navegador no tiene voz sintética.'); return; }
  stopSpeak();
  const paras = text.split(/\n+/).map(s => s.trim()).filter(Boolean);
  const chunks = []; paras.forEach((p, pi) => { (p.match(/[^.!?;:]+[.!?;:]*/g) || [p]).forEach(s => { s = s.trim(); if(s) chunks.push({ s, pi }); }); });
  Object.assign(Audio_, { playing:true, queue:chunks, idx:0, title, paras });
  if(route !== 'audio') go('audio'); else render();
  setTimeout(speakNext, 250);
}
function speakNext(){
  if(!Audio_.playing) return;
  if(Audio_.idx >= Audio_.queue.length){ Audio_.playing = false; highlight(-1); updAudioUI(); return; }
  const c = Audio_.queue[Audio_.idx];
  const u = new SpeechSynthesisUtterance(c.s); u.lang = 'es-CO'; u.rate = S.settings.rate || 1;
  const v = voices().find(x => x.name === S.settings.voice) || voices().find(x => /es[-_]CO/i.test(x.lang)) || voices()[0]; if(v) u.voice = v;
  u.onend = () => { if(!Audio_.playing) return; Audio_.idx++; speakNext(); };
  u.onerror = () => { Audio_.idx++; if(Audio_.playing) speakNext(); };
  highlight(c.pi); updAudioUI();
  speechSynthesis.speak(u);
}
function stopSpeak(){ Audio_.playing = false; try{ speechSynthesis.cancel(); }catch(e){} highlight(-1); updAudioUI(); }
function highlight(pi){ document.querySelectorAll('.para').forEach((el, i) => el.classList.toggle('on', i === pi)); const el = document.querySelectorAll('.para')[pi]; if(el) el.scrollIntoView({ block:'center', behavior:'smooth' }); }
function updAudioUI(){ const b = $('#audState'); if(b) b.textContent = Audio_.playing ? 'Reproduciendo' : 'En pausa'; const pb = $('#audBar'); if(pb) pb.style.width = (Audio_.queue.length ? Math.round(100*Audio_.idx/Audio_.queue.length) : 0)+'%'; }
/* ---------- presentaciones interactivas de la ANLA (Genially públicos, por tema) ---------- */
function genItem(g){ return `<a class="li-btn gen" href="${esc(g.url)}" target="_blank" rel="noopener" data-gen="${g.id}"><span class="dot ${S.lessons[g.id]?'done':''}"></span><span><b>${esc(g.t)}</b> <span class="tiny muted">· ${g.min} min · se abre en Genially</span></span></a>`; }
function genHtml(mid){ const L = GEN.filter(g => g.mods.includes(mid)); if(!L.length) return '';
  return `<div class="card"><h2>Presentaciones interactivas de la ANLA</h2><p class="tiny muted">Material oficial del Aula Virtual de la ANLA, publicado en Genially. Necesita internet. Al abrir una queda marcada.</p><ul class="list">${L.map(g => `<li>${genItem(g)}</li>`).join('')}</ul><button class="btn sm ghost" data-go="genially">Ver todas por tema</button></div>`; }
VIEWS.genially = () => {
  const vistas = GEN.filter(g => S.lessons[g.id]).length;
  return `<div class="card sky tight"><b>Presentaciones interactivas de la ANLA</b><p class="small" style="margin:4px 0 0">Módulos públicos en Genially de los cursos del Aula Virtual de la ANLA, ordenados por tema. Necesitan internet. Llevas ${vistas} de ${GEN.length}.</p></div>
  ${GTEMAS.map(([id, t, d]) => { const L = GEN.filter(g => g.tema === id); if(!L.length) return ''; const mods = [...new Set(L.flatMap(g => g.mods))].filter(x => MMAP[x]);
    return `<h2 class="grp">${esc(t)}</h2><div class="card tight"><p class="tiny muted" style="margin:0 0 6px">${esc(d)}</p><ul class="list">${L.map(g => `<li>${genItem(g)}</li>`).join('')}</ul>
    <div class="row" style="margin-top:6px">${mods.map(x => `<button class="btn sm yel" data-act="startMod" data-m="${x}">Casos: ${esc(MMAP[x].t)}</button>`).join('')}</div></div>`; }).join('')}
  <p class="tiny muted">Fuente: Aula Virtual de la ANLA (aulavirtual.anla.gov.co). Los contenidos son de la ANLA; la app solo los enlaza.</p>`;
};
document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('a[data-gen]'); if(!a) return; const id = a.dataset.gen; if(!S.lessons[id]){ S.lessons[id] = today(); save('lessons'); setTimeout(render, 300); } });
VIEWS.leer = () => {
  const leidos = ENS.filter(e => S.lessons[e.id]).length;
  return `<div class="card sky tight"><b>Lecturas de estudio</b><p class="small" style="margin:4px 0 0">Ensayos cortos por tema, con casos resueltos paso a paso. Léelos antes de practicar. Llevas ${leidos} de ${ENS.length}.</p></div>
  <div class="card tight read" data-go="notas" style="border-color:var(--ink)"><div class="between"><b>📌 Notas clave para repasar</b><span class="chip">${NOTAS.length} hojas</span></div><div class="tiny muted">Plazos, órdenes de prioridad, Excel y Power BI, límites de calidad del agua, cloro, muestreo, isótopos e información reservada.</div></div>
  ${GEN.length ? `<div class="card tight read" data-go="genially" style="border-color:var(--ink)"><div class="between"><b>🧭 Presentaciones interactivas de la ANLA</b><span class="chip">${GEN.length}</span></div><div class="tiny muted">Genially públicos por tema: sancionatorio, medidas preventivas, audiencias, participación, Escazú y conflictividad.</div></div>` : ''}
  <div class="grid2"><button class="btn" data-go="audio">Escuchar audioclases y pódcast</button><button class="btn" data-go="biblio">Biblioteca normativa</button></div>
  ${GRUPOS.map(g => { const es = ENS.filter(e => e.g === g.id); if(!es.length) return ''; return `<h2 class="grp">${esc(g.t)}</h2>` + es.map(e => `<div class="card tight read" data-go="ens-${e.id}"><div class="between"><b>${esc(e.t)}</b>${S.lessons[e.id]?'<span class="chip of">leído ✓</span>':`<span class="chip">${e.min} min</span>`}</div><div class="tiny muted">${e.mods.map(x => MMAP[x] ? esc(MMAP[x].n+'. '+MMAP[x].t) : '').join(' · ')}</div></div>`).join(''); }).join('')}
  <h2 class="grp">Guiones de las audioclases</h2>
  <div class="card tight">${MODS.filter(m => m.audio).map(m => `<div class="between" style="padding:6px 0"><span class="small"><b>${esc(m.n)}.</b> ${esc(m.audio.t)}</span><button class="btn sm ghost" data-go="guion-${m.id}">Leer</button></div>`).join('')}</div>`;
};
VIEWS.notas = () => {
  const vistas = NOTAS.filter(n => S.lessons[n.id]).length;
  return `<div class="card sky tight"><b>Notas clave</b><p class="small" style="margin:4px 0 0">Hojas de consulta rápida para repasar antes del examen. Llevas ${vistas} de ${NOTAS.length}.</p></div>
  ${GNOTAS.map(g => { const ns = NOTAS.filter(n => n.g === g.id); if(!ns.length) return ''; return `<h2 class="grp">${esc(g.t)}</h2>` + ns.map(n => `<div class="card tight read" data-go="nota-${n.id}"><div class="between"><b>${esc(n.t)}</b>${S.lessons[n.id]?'<span class="chip of">vista ✓</span>':''}</div><div class="tiny muted">${esc(n.d)}</div></div>`).join(''); }).join('')}
  <button class="btn full" data-go="terminos">Ver también la tabla de términos completa</button>`;
};
VIEWS.nota = id => {
  const n = NOTMAP[id]; if(!n) return '<p>Nota no encontrada.</p>';
  const i = NOTAS.indexOf(n), next = NOTAS[i+1];
  return `<div class="card lesson essay"><h1>${esc(n.t)}</h1>${md(n.md)}</div>
  <div class="grid2"><button class="btn ${S.lessons[n.id]?'':'ok'}" data-act="lessonDone" data-id="${n.id}">${S.lessons[n.id]?'Vista ✓':'Marcar como vista'}</button><button class="btn" data-go="notas">Todas las notas</button></div>
  <div class="card tight"><b>Practicar este tema</b><div class="grid2" style="margin-top:8px">${n.mods.map(x => MMAP[x] ? `<button class="btn sm yel" data-act="startMod" data-m="${x}">Casos: ${esc(MMAP[x].t)}</button>` : '').join('')}</div></div>
  ${next ? `<button class="btn pri full" data-go="nota-${next.id}">Siguiente nota: ${esc(next.t)} →</button>` : ''}`;
};
VIEWS.ens = id => {
  const e = ENSMAP[id]; if(!e) return '<p>Lectura no encontrada.</p>';
  const i = ENS.indexOf(e), next = ENS[i+1];
  return `<div class="tiny muted">${e.min} min de lectura</div>
  <div class="card lesson essay"><h1>${esc(e.t)}</h1>${md(e.md)}</div>
  <div class="grid2"><button class="btn" data-act="speakEns" data-id="${e.id}">Escuchar esta lectura</button>
    <button class="btn ${S.lessons[e.id]?'':'ok'}" data-act="lessonDone" data-id="${e.id}">${S.lessons[e.id]?'Leído ✓':'Marcar como leído'}</button></div>
  <div class="card tight"><b>Ahora practica</b><div class="grid2" style="margin-top:8px">${e.mods.map(x => MMAP[x] ? `<button class="btn sm yel" data-act="startMod" data-m="${x}">Casos: ${esc(MMAP[x].t)}</button>` : '').join('')}</div></div>
  ${next ? `<button class="btn pri full" data-go="ens-${next.id}">Siguiente lectura: ${esc(next.t)} →</button>` : ''}`;
};
VIEWS.guion = id => {
  const m = MMAP[id]; if(!m || !m.audio) return '<p>Guion no encontrado.</p>';
  return `<div class="card lesson essay"><h1>${esc(m.audio.t)}</h1><p class="tiny muted">Guion completo de la audioclase del módulo ${esc(m.n)}. Puedes leerlo sin reproducir el audio.</p>${m.audio.txt.split(/\n+/).map(p => `<p>${esc(p)}</p>`).join('')}</div>
  <div class="grid2"><button class="btn" data-act="playMod" data-m="${m.id}">▶ Escucharla</button><button class="btn pri" data-go="mod-${m.id}">Ir al módulo</button></div>`;
};

VIEWS.audio = () => {
  const vs = voices();
  const now_ = Audio_.title ? `<div class="card sky audio-now"><div class="between"><b>${esc(Audio_.title)}</b><span class="chip" id="audState">${Audio_.playing?'Reproduciendo':'En pausa'}</span></div><div class="bar" style="margin:8px 0"><i id="audBar" style="width:${Audio_.queue.length?Math.round(100*Audio_.idx/Audio_.queue.length):0}%"></i></div>
    <div class="grid3"><button class="btn sm" data-act="audBack">« 15 s</button><button class="btn sm pri" data-act="audToggle">${Audio_.playing?'Pausa':'Seguir'}</button><button class="btn sm" data-act="audStop">Detener</button></div></div>
    <div class="card small">${Audio_.paras.map(p => `<p class="para">${esc(p)}</p>`).join('')}</div>` : '';
  return now_ + `<div class="card"><h3>Voz y velocidad</h3>
    <label class="f">Voz en español</label><select id="voice">${vs.length ? vs.map(v => `<option ${v.name===S.settings.voice?'selected':''}>${esc(v.name)}</option>`).join('') : '<option>Voz del sistema</option>'}</select>
    <label class="f">Velocidad: <span id="rateV">${S.settings.rate}</span>×</label><input type="range" id="rate" min="0.7" max="1.6" step="0.1" value="${S.settings.rate}">
    <p class="tiny muted">La voz funciona sin internet si el teléfono tiene instalado el paquete de voz en español (Ajustes de Android → Texto a voz).</p></div>
  <div class="card"><h3>Audioclases por módulo</h3>${MODS.map(m => m.audio ? `<div class="between" style="padding:6px 0"><span class="small"><b>${esc(m.n)}.</b> ${esc(m.audio.t)}</span><span class="row"><button class="btn sm" data-act="playMod" data-m="${m.id}">▶ Escuchar</button><button class="btn sm ghost" data-go="guion-${m.id}">Leer</button></span></div>` : '').join('')}
    <button class="btn yel full" style="margin-top:8px" data-act="playAll">Modo radio: todas en cola</button></div>
  ${podHtml()}
  <div class="card"><h3>Mis audios</h3><p class="small muted">Cargue sus propios audios (por ejemplo, los pódcast de Misión Mérito o los resúmenes de NotebookLM). Se guardan en el teléfono y suenan sin internet. Puede seleccionar varios archivos a la vez: se ordenan por nombre, la app recuerda en qué minuto quedó cada uno y al terminar sigue con el siguiente.</p>
    <input type="file" id="audFile" accept="audio/*,.m4a,.mp3,.ogg,.opus,.wav" multiple>
    ${S.audios.length ? `<p class="tiny muted">${S.audios.length} audios · ${S.audios.filter(a => a.done).length} escuchados${S.audios.some(a => a.size) ? ' · ' + Math.round(S.audios.reduce((t, a) => t + (a.size||0), 0) / 1048576) + ' MB' : ''}</p>` : ''}
    <div id="myAud">${audSorted().map(a => `<div class="between" style="padding:6px 0;${a.id===AudBlob.cur?'font-weight:700':''}"><span class="small">${a.done?'✓ ':''}${esc(a.name)}${a.pos && !a.done ? ` <span class="tiny muted">(${fmtT(a.pos)})</span>` : ''}</span><span class="row"><button class="btn sm" data-act="playBlob" data-id="${a.id}">▶</button><button class="btn sm ghost" data-act="delBlob" data-id="${a.id}">✕</button></span></div>`).join('')}</div>
    <audio id="player" controls style="width:100%;margin-top:8px" class="${S.audios.length?'':'hide'}"></audio>
    ${S.audios.length ? `<label class="f">Velocidad de mis audios</label><select id="audRate">${[0.8,1,1.25,1.5,1.75,2].map(v => `<option value="${v}" ${(+S.settings.audRate||1)===v?'selected':''}>${v}×</option>`).join('')}</select>` : ''}</div>`;
};
AFTER.audio = () => {
  const r = $('#rate'); if(r) r.addEventListener('input', () => { S.settings.rate = +r.value; $('#rateV').textContent = r.value; save('settings'); });
  const v = $('#voice'); if(v) v.addEventListener('change', () => { S.settings.voice = v.value; save('settings'); });
  const f = $('#audFile'); if(f) f.addEventListener('change', async () => { const fs = [...f.files]; let k = 0, err = 0; for(const file of fs){ k++; toast(`Guardando ${k} de ${fs.length}…`); try{ const id = 'a'+now()+Math.random().toString(36).slice(2,6); await Store.set('aud:'+id, file, 'blobs'); S.audios.push({ id, name:file.name, size:file.size }); save('audios'); }catch(e){ err++; } } render(); toast(err ? `Se guardaron ${fs.length-err}; ${err} no cupieron en el teléfono.` : (fs.length > 1 ? `${fs.length} audios guardados.` : 'Audio guardado.')); });
  const ar = $('#audRate'); if(ar) ar.addEventListener('change', () => { S.settings.audRate = +ar.value; save('settings'); const p = $('#player'); if(p) p.playbackRate = +ar.value; });
  if(AudBlob.cur && AudBlob.url){ const p = $('#player'); if(p){ p.classList.remove('hide'); audWire(p); p.src = AudBlob.url; const a = S.audios.find(x => x.id === AudBlob.cur); p.addEventListener('loadedmetadata', () => { if(a && a.pos) p.currentTime = a.pos; p.playbackRate = +S.settings.audRate || 1; }, { once:true }); } }
};
/* ---------- mis audios: lista ordenada, posición guardada y reproducción en cadena ---------- */
const AudBlob = { cur:'', url:'' };
function fmtT(t){ t = Math.floor(t||0); return Math.floor(t/60) + ':' + String(t%60).padStart(2,'0'); }
function audSorted(){ return [...S.audios].sort((a, b) => a.name.localeCompare(b.name, 'es', { numeric:true })); }
function audWire(p){ if(p.dataset.wired) return; p.dataset.wired = '1'; let last = 0;
  p.addEventListener('timeupdate', () => { const a = S.audios.find(x => x.id === AudBlob.cur); if(!a) return; a.pos = p.currentTime; if(Date.now() - last > 5000){ last = Date.now(); save('audios'); } });
  p.addEventListener('pause', () => save('audios'));
  p.addEventListener('ended', () => { const a = S.audios.find(x => x.id === AudBlob.cur); if(a){ a.done = true; a.pos = 0; save('audios'); } const L = audSorted(); const i = L.findIndex(x => x.id === AudBlob.cur); if(i >= 0 && i < L.length - 1) audPlay(L[i+1].id); else render(); }); }
async function audPlay(id){ const b = await Store.get('aud:'+id, 'blobs'); if(!b){ toast('No se encontró el audio en el teléfono.'); return; }
  if(AudBlob.url) try{ URL.revokeObjectURL(AudBlob.url); }catch(e){}
  AudBlob.cur = id; AudBlob.url = URL.createObjectURL(b); const a = S.audios.find(x => x.id === id); if(a && a.done){ a.done = false; a.pos = 0; }
  render(); const p = $('#player'); if(p){ p.play().catch(()=>{}); } }
/* ---------- pódcast (archivos en /audio, guardables sin conexión) ---------- */
const PODS = DATA.podcasts || [];
const PODOK = location.protocol === 'https:' || location.hostname === 'localhost';
const podSaved = {};
function fmtDur(s){ const m = Math.round(s/60); return m + ' min'; }
function podItem(p){
  const mods = p.mods.map(id => MMAP[id] ? `<a class="chip" href="#mod-${id}">${esc(MMAP[id].n)}. ${esc(MMAP[id].t)}</a>` : '').join(' ');
  return `<div class="pod" style="padding:8px 0;border-bottom:2px dashed var(--soft)"><b class="small">${esc(p.t)}</b> <span class="tiny muted">${fmtDur(p.dur)} · ${p.mb} MB</span>
    <div class="tiny" style="margin:4px 0">${esc(p.d)}</div><div class="row tiny">${mods}</div>
    ${PODOK ? `<audio controls preload="none" style="width:100%;margin-top:6px" src="audio/${p.f}" data-pod="${p.id}"></audio>
    <div class="row" style="margin-top:4px"><button class="btn sm ${podSaved[p.id]?'ghost':''}" data-act="podSave" data-id="${p.id}">${podSaved[p.id]?'✓ Guardado en el teléfono':'Guardar sin conexión'}</button>${podSaved[p.id]?`<button class="btn sm ghost" data-act="podDel" data-id="${p.id}">Quitar</button>`:''}</div>` : ''}</div>`;
}
function podHtml(ids){
  const list = ids ? PODS.filter(p => p.mods.some(m => ids.includes(m))) : PODS;
  if(!list.length) return '';
  return `<div class="card"><h3>${ids ? 'Pódcast relacionados' : 'Pódcast de repaso'}</h3>
    <p class="tiny muted">Material de audio externo que agregaste al proyecto; no fue revisado frase por frase contra las normas. Úsalo para repasar en traslados y <b>contrasta cada plazo con la Biblioteca normativa</b>: si algo no coincide, manda la norma.</p>
    ${PODOK ? (ids ? '' : (PODS.every(p => podSaved[p.id]) ? `<p class="small"><b>✓ Los ${PODS.length} pódcast están guardados en este teléfono</b> y se oyen sin señal.</p>` : `<p class="tiny">Se guardan solos la primera vez que abre la app con internet (${PODS.reduce((a,p)=>a+p.mb,0).toFixed(0)} MB). Si quiere forzarlo ahora:</p><button class="btn sm yel" data-act="podSaveAll">Guardar todos sin conexión</button>`)) : `<p class="small"><b>Esta copia es el archivo único:</b> los pódcast vienen en la versión instalada desde la página web. También puedes cargarlos abajo en «Mis audios».</p>`}
    ${list.map(podItem).join('')}</div>`;
}
async function podCheck(){ if(!PODOK || !('caches' in window)) return; try{ const c = await caches.open('audio-car-v1'); for(const p of PODS){ podSaved[p.id] = !!(await c.match(new URL('audio/'+p.f, location.href).href)); } }catch(e){} }
let podBusy = false;
async function podSave(ids, auto){
  if(podBusy) return; podBusy = true;
  try{
    const c = await caches.open('audio-car-v1');
    let k = 0;
    for(const id of ids){ const p = PODS.find(x => x.id === id); k++; toast(auto ? 'Guardando pódcast para usar sin señal: '+k+' de '+ids.length+'…' : 'Descargando «'+p.t+'»…'); const url = new URL('audio/'+p.f, location.href).href; const r = await fetch(url, { cache:'reload' }); if(!r.ok) throw new Error(r.status); await c.put(url, r); podSaved[id] = true; }
    toast(auto ? 'Listo: los '+PODS.length+' pódcast quedaron guardados en el teléfono.' : 'Listo: disponible sin señal.'); if(['audio','mod','leer','inicio'].includes(route)) render();
  }catch(e){ toast(auto ? 'No se pudieron guardar todos los pódcast; se reintentará la próxima vez que abra la app con señal.' : 'No se pudo descargar. Revisa la señal e inténtalo de nuevo.'); }
  finally{ podBusy = false; }
}
// Descarga automática: la primera vez que la app abre con señal guarda todos los pódcast en el teléfono.
async function podAuto(){
  if(!PODOK || !('caches' in window) || !navigator.onLine) return;
  try{ if(navigator.storage && navigator.storage.persist) await navigator.storage.persist(); }catch(e){}
  await podCheck();
  const falta = PODS.filter(p => !podSaved[p.id]).map(p => p.id);
  if(falta.length) setTimeout(() => podSave(falta, true), 2500);
}
if('speechSynthesis' in window) speechSynthesis.onvoiceschanged = () => { if(route === 'audio' && !Audio_.playing) render(); };

/* ---------- tutor IA ---------- */
let CHAT = [];
VIEWS.ia = () => {
  const ai = S.settings.ai; const on = navigator.onLine;
  return `<div class="card yel tight small"><b>Uso responsable:</b> la IA puede equivocarse con artículos y plazos. Contrasta siempre con la Biblioteca y la fuente oficial. No envíes datos personales.</div>
  ${!ai.key ? `<div class="card"><h3>Conectar una IA gratuita</h3><p class="small">Opción recomendada: <b>Google Gemini</b> (nivel gratuito). Crea una clave en Google AI Studio (aistudio.google.com → «Get API key»), pégala aquí y listo. La clave queda solo en este teléfono.</p>
    <label class="f">Proveedor</label><select id="aiProv"><option value="gemini" ${ai.prov==='gemini'?'selected':''}>Google Gemini</option><option value="openai" ${ai.prov==='openai'?'selected':''}>Compatible con OpenAI (OpenRouter, Groq u otro)</option></select>
    <label class="f">Clave API</label><input id="aiKey" type="password" placeholder="Pega la clave">
    <label class="f">Modelo</label><input id="aiModel" value="${esc(ai.prov==='gemini'?ai.model:ai.omodel)}" placeholder="gemini-flash-latest">
    <label class="f">URL base (solo compatible con OpenAI)</label><input id="aiBase" value="${esc(ai.base)}">
    <button class="btn pri full" style="margin-top:12px" data-act="aiSave">Guardar</button></div>` : ''}
  <div class="card"><div class="between"><h3 style="margin:0">Conversación</h3><span class="chip ${on?'of':'pend'}">${on?'con señal':'sin señal'}</span></div>
    <div class="chat" id="chat" style="margin-top:10px">${CHAT.map(m => `<div class="msg ${m.r==='user'?'u':'a'}">${esc(m.t)}</div>`).join('') || '<p class="small muted">Pregunta algo puntual: «¿Qué diferencia hay entre caducidad de la acción y duración máxima del procedimiento sancionatorio?»</p>'}</div>
    <textarea id="aiQ" placeholder="Escribe tu duda" style="margin-top:10px"></textarea>
    <div class="grid2" style="margin-top:8px"><button class="btn pri" data-act="aiSend" ${on&&ai.key?'':'disabled'}>Enviar</button><button class="btn ghost" data-act="aiClear">Limpiar</button></div>
    ${ai.key ? '<button class="btn sm ghost" style="margin-top:8px" data-act="aiForget">Olvidar la clave</button>' : ''}</div>`;
};
const SYS = 'Eres tutor experto en concursos de mérito de la CNSC (Colombia), gestión ambiental colombiana y recurso hídrico. El aspirante prepara las OPEC 250015 (Profesional Especializado 2028-13, recurso hídrico, Direcciones Regionales de la CAR Cundinamarca) y 250013 (SAC técnica). Responde en español, breve, con la regla, la norma y el artículo exactos. Si no estás seguro de un artículo o plazo, dilo explícitamente y sugiere verificarlo en la fuente oficial (SUIN-Juriscol, Gestor Normativo de Función Pública, Minambiente). No inventes referencias. Razona desde la silla de la autoridad ambiental. Normas clave vigentes: Ley 1333 de 2009 modificada por la Ley 2387 de 2024; Decreto 1076 de 2015; Ley 1755 de 2015; Ley 1437 de 2011; Ley 99 de 1993; Decreto 815 de 2018.';
async function askAI(text){
  const ai = S.settings.ai;
  if(!navigator.onLine) throw new Error('Sin conexión.');
  if(!ai.key) throw new Error('Falta la clave API.');
  if(ai.prov === 'gemini'){
    const call = async model => {
      const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models/'+encodeURIComponent(model)+':generateContent', { method:'POST', headers:{ 'Content-Type':'application/json', 'x-goog-api-key': ai.key }, body: JSON.stringify({ systemInstruction:{ parts:[{ text:SYS }] }, contents: CHAT.slice(-10).map(m => ({ role: m.r === 'user' ? 'user' : 'model', parts:[{ text:m.t }] })), generationConfig:{ temperature:.3, maxOutputTokens:1200 } }) });
      const j = await r.json(); if(!r.ok) { const e = new Error((j.error && j.error.message) || ('Error '+r.status)); e.status = r.status; throw e; }
      return ((j.candidates||[])[0]?.content?.parts||[]).map(p => p.text||'').join('').trim() || '(sin respuesta)';
    };
    try{ return await call(ai.model || 'gemini-flash-latest'); }
    catch(e){
      if(e.status === 404 || e.status === 400){
        const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200', { headers:{ 'x-goog-api-key': ai.key } }); const j = await r.json();
        const m = (j.models||[]).filter(x => (x.supportedGenerationMethods||[]).includes('generateContent') && /flash/.test(x.name) && !/image|tts|audio|live/.test(x.name)).map(x => x.name.replace('models/',''));
        if(m.length){ S.settings.ai.model = m[0]; save('settings'); return await call(m[0]); }
      }
      throw e;
    }
  } else {
    const r = await fetch(ai.base.replace(/\/$/,'')+'/chat/completions', { method:'POST', headers:{ 'Content-Type':'application/json', 'Authorization':'Bearer '+ai.key }, body: JSON.stringify({ model: ai.omodel, temperature:.3, messages:[{ role:'system', content:SYS }].concat(CHAT.slice(-10).map(m => ({ role: m.r, content: m.t }))) }) });
    const j = await r.json(); if(!r.ok) throw new Error((j.error && (j.error.message||j.error)) || ('Error '+r.status));
    return (j.choices && j.choices[0] && j.choices[0].message.content || '').trim();
  }
}

/* ---------- importar / exportar ---------- */
VIEWS.datos = () => `<div class="card"><h3>Importar banco de preguntas (JSON)</h3>
  <p class="small">Acepta tres formatos: el de esta app (<span class="kbd">formato: "car-estudio-v1"</span>), el del simulador por días (<span class="kbd">dNN.json</span> con c, p, o, x, n) y el del banco maestro (caso, pregunta, opciones, correcta, norma, explicacion). Las preguntas importadas se suman a la práctica, a los simulacros y al aprendizaje adaptativo. Si traen el campo <span class="kbd">ex</span> (explicación ampliada), se muestra al responder.</p>
  <input type="file" id="impFile" accept=".json,application/json" multiple>
  <label class="f">O pega el JSON</label><textarea id="impTxt" placeholder='{"formato":"car-estudio-v1","nombre":"Mi banco","preguntas":[...]}'></textarea>
  <button class="btn pri full" style="margin-top:8px" data-act="impPaste">Importar texto pegado</button>
  <details style="margin-top:10px"><summary class="small"><b>Ver el esquema</b></summary><pre class="code">${esc(SCHEMA)}</pre><button class="btn sm" data-act="copySchema">Copiar esquema</button></details></div>
  <div class="card"><h3>Bancos importados</h3>${S.imports.length ? S.imports.map(b => `<div class="between" style="padding:6px 0"><span class="small"><b>${esc(b.name)}</b> · ${b.qs.length} preguntas · ${b.cards.length} fichas</span><span class="row">${b.qs.length ? `<button class="btn sm pri" data-act="impPrac" data-id="${b.id}">Practicar</button>` : ''}<button class="btn sm" data-act="impToggle" data-id="${b.id}">${b.on?'Activo':'Inactivo'}</button><button class="btn sm ghost" data-act="impDel" data-id="${b.id}">✕</button></span></div>`).join('') : '<p class="muted small">Ninguno.</p>'}</div>
  <div class="card"><h3>Copia de seguridad del progreso</h3><p class="small">Guarda tu avance en un archivo para pasarlo a otro teléfono o restaurarlo.</p>
  <div class="grid2"><button class="btn" data-act="expDown">Descargar copia</button><button class="btn" data-act="expCopy">Copiar copia</button></div>
  <label class="f">Restaurar desde archivo</label><input type="file" id="bkFile" accept=".json,application/json"></div>`;
const SCHEMA = JSON.stringify({ formato:'car-estudio-v1', nombre:'Nombre del banco', preguntas:[{ id:'opcional-unico', m:'M03', opec:['250015'], c:'Situación del caso (3-6 líneas)', p:'¿Qué procede?', o:[{ t:'Opción correcta', ok:true, fb:'Por qué es correcta' },{ t:'Distractor', fb:'Por qué falla' },{ t:'Distractor', fb:'Por qué falla' }], n:'Decreto 1076 de 2015', art:'art. 2.2.3.3.5.5', url:'https://…fuente oficial', d:2, b:3, f:'cuando', r:'Para recordarlo', ex:'**La regla.** … **Interpretación.** … **En este caso.** … **Las trampas.** …' }], fichas:[{ m:'M03', f:'Situación corta', r:'Decisión + norma', ref:'Norma' }] }, null, 2);
function normQ(x, bank, i){
  const id = bank+':'+(x.id || i);
  if(Array.isArray(x.o) && typeof x.o[0] === 'string' && Array.isArray(x.x)){ // formato dNN
    return { id, m: x.m || 'IMP', opec: x.opec || ['T'], c: x.c||'', p: x.p||'', o: x.o.map((t,k) => ({ t, ok: k===0, fb: x.x[k]||'' })), n: x.n||'', d: x.b>=4?3:x.b<=2?1:2, b: x.b||3, f: x.f||'', r: x.r||'', v: true, src:'import' };
  }
  if(x.caso !== undefined && Array.isArray(x.opciones)){ // banco maestro
    return { id, m: x.m || 'IMP', opec: ['T'], c: x.caso||'', p: x.pregunta||'', o: x.opciones.map((t,k) => ({ t, ok: k===x.correcta, fb: k===x.correcta ? (x.explicacion||'') : 'Distractor. Ver la explicación de la opción correcta.' })), n: x.norma||'', d:2, b:3, f:'', r:'', v:false, src:'import' };
  }
  if(Array.isArray(x.o)){ return Object.assign({ v:true, src:'import', d:2, b:3 }, x, { id, o: x.o.map(o => ({ t:o.t, ok:!!o.ok, fb:o.fb||'' })) }); }
  return null;
}
function importJSON(obj, name){
  let qs = [], cards = [];
  const bank = 'imp'+Date.now().toString(36);
  const arr = Array.isArray(obj) ? obj : (obj.preguntas || obj.qs || []);
  const errs = [];
  arr.forEach((x, i) => { const q = normQ(x, bank, i); if(!q || !q.p || !q.o || q.o.length < 2 || q.o.filter(o=>o.ok).length !== 1) errs.push(i+1); else qs.push(q); });
  (obj.fichas || []).forEach((c, i) => { if(c.f && c.r) cards.push({ id: bank+':c'+i, m: c.m || 'IMP', f: c.f, r: c.r, ref: c.ref||'' }); });
  if(!qs.length && !cards.length) throw new Error('No se encontraron preguntas válidas.');
  const nm = name || obj.nombre || obj.titulo || ('Banco '+today());
  S.imports.push({ id: bank, name: nm, on:true, qs, cards }); save('imports'); rebuildCatalog();
  return { n: qs.length, c: cards.length, errs };
}
function backup(){ const o = { app:'estudio-car-cnsc', v: APPV, fecha: new Date().toISOString() }; KEYS.forEach(k => o[k] = S[k]); return JSON.stringify(o); }
function download(name, text){ try{ const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type:'application/json' })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); }catch(e){ toast('No se pudo descargar; usa «Copiar».'); } }
async function copy(t){ try{ await navigator.clipboard.writeText(t); toast('Copiado.'); }catch(e){ modal('<h3>Copia manual</h3><textarea style="min-height:50vh">'+esc(t)+'</textarea>'); } }
AFTER.datos = () => {
  const f = $('#impFile'); if(f) f.addEventListener('change', async () => { for(const file of f.files){ try{ const o = JSON.parse(await file.text()); const r = importJSON(o, o.nombre || file.name.replace(/\.json$/i,'')); toast(`Importadas ${r.n} preguntas y ${r.c} fichas`+(r.errs.length?` · ${r.errs.length} inválidas`:'')); }catch(e){ toast('Error: '+e.message); } } render(); });
  const b = $('#bkFile'); if(b) b.addEventListener('change', async () => { try{ const o = JSON.parse(await b.files[0].text()); if(o.app !== 'estudio-car-cnsc') throw new Error('No es una copia de esta app.'); KEYS.forEach(k => { if(o[k] !== undefined){ S[k] = o[k]; save(k); } }); rebuildCatalog(); applyTheme(); toast('Progreso restaurado.'); render(); }catch(e){ toast('Error: '+e.message); } });
};

/* ---------- ajustes ---------- */
VIEWS.ajustes = () => { const s = S.settings; return `<div class="card"><label class="f">Tu nombre (opcional)</label><input id="sName" value="${esc(s.name)}">
  <label class="f">Tema</label><div class="seg">${['auto','claro','oscuro'].map(t => `<button class="${s.theme===t?'on':''}" data-act="theme" data-v="${t}">${t[0].toUpperCase()+t.slice(1)}</button>`).join('')}</div>
  <label class="f">Tamaño de letra: <span id="fsV">${s.fs}</span> px</label><input type="range" id="sFs" min="14" max="21" value="${s.fs}">
  <label class="f">OPEC prioritaria</label><div class="seg">${['250015','250013','ambas'].map(x => `<button class="${s.focus===x?'on':''}" data-act="focus" data-v="${x}">${x==='ambas'?'Ambas':x}</button>`).join('')}</div>
  <label class="f" style="display:flex;gap:10px;align-items:center"><input type="checkbox" id="s360" style="width:auto" ${s.banco360?'checked':''}> Incluir el banco externo de 360 preguntas (sin verificar en esta app)</label>
  <p class="tiny muted">Ese banco viene del proyecto (ficha DREG044). Tiene una sola explicación por pregunta y algunas cifras que no pude contrastar; se marca «sin verificar».</p></div>
  <div class="card"><h3>Datos</h3><button class="btn red full" data-act="reset">Borrar todo el progreso</button></div>`; };
AFTER.ajustes = () => {
  const n = $('#sName'); n.addEventListener('change', () => { S.settings.name = n.value.trim(); save('settings'); });
  const f = $('#sFs'); f.addEventListener('input', () => { S.settings.fs = +f.value; $('#fsV').textContent = f.value; applyTheme(); save('settings'); });
  const b = $('#s360'); b.addEventListener('change', () => { S.settings.banco360 = b.checked; save('settings'); rebuildCatalog(); toast(b.checked ? 'Banco externo activado.' : 'Banco externo desactivado.'); });
};

/* ---------- reporte para el chat ---------- */
function report(){
  const lines = ['Retroalimentación Estudio CAR · '+fmtFecha(today()), 'OPEC prioritaria: '+S.settings.focus];
  const all = Object.values(S.qs); const n = all.reduce((a,s)=>a+s.n,0), ok = all.reduce((a,s)=>a+s.ok,0);
  lines.push(`Global: ${pct(ok,n)}% en ${n} respuestas · racha ${streak()} días · ${S.xp} XP`);
  lines.push('Acierto por módulo:'); MODS.forEach(m => { const x = modMastery(m.id); if(x.seen) lines.push(`- ${m.n}. ${m.t}: ${Math.round(x.acc*100)}% (${x.seen}/${x.tot} vistos)`); });
  const cs = confStats(); lines.push(`Confianza: seguro ${pct(cs.seguro.ok,cs.seguro.n)}% (${cs.seguro.n}), dudoso ${pct(cs.dudoso.ok,cs.dudoso.n)}% (${cs.dudoso.n}), adiviné ${pct(cs.adivine.ok,cs.adivine.n)}% (${cs.adivine.n})`);
  const pr = QS.filter(q => isPriority(q)).slice(0, 25);
  if(pr.length){ lines.push('Prioritarios (último intento fallado o adivinado):'); pr.forEach(q => { const s = S.qs[q.id]; lines.push(`- [${q.id}] ${q.p} → respondí: «${q.o[s.last.sel]?.t||'—'}» (${s.last.conf}); norma: ${q.n}`); }); }
  if(S.sims.length){ const s = S.sims[S.sims.length-1]; lines.push(`Último simulacro: ${pct(s.ok,s.n)}% (${s.ok}/${s.n}) el ${s.date}`); }
  lines.push('Pedido: explícame las falladas con la norma, dame casos nuevos de los prioritarios y dime qué estudiar mañana.');
  return lines.join('\n');
}

/* ---------- acciones ---------- */
const ACT = {
  back: () => history.length > 1 ? history.back() : go('inicio'),
  focus: d => { S.settings.focus = d.v; save('settings'); _planKey = ''; render(); },
  theme: d => { S.settings.theme = d.v; save('settings'); applyTheme(); render(); },
  startAdaptive: () => startSession(adaptivePick(15), 'prac', { title:'Adaptativa' }),
  startErrors: () => { const ids = QS.filter(q => inFocus(q) && isPriority(q)).map(q => q.id); startSession(shuffle(ids).slice(0, 30), 'prac'); },
  startDue: () => { const ids = QS.filter(q => inFocus(q) && isDue(q)).map(q => q.id); if(!ids.length) return toast('Nada pendiente para hoy: haz una adaptativa.'); startSession(shuffle(ids).slice(0, 30), 'prac'); },
  startMod: d => startSession(adaptivePick(20, QS.filter(q => q.m === d.m)), 'prac'),
  startModSim: d => { const ids = shuffle(QS.filter(q => q.m === d.m).map(q=>q.id)).slice(0, 15); startSession(ids, 'sim', { limit: ids.length*90 }); },
  startLib: d => startSession(shuffle(QS.filter(q => q.lib === d.id).map(q=>q.id)).slice(0,20), 'prac'),
  startOne: d => startSession([d.id], 'prac'),
  startMM: () => { const ids = shuffle(QS.filter(q => q.est === 'mm' && inFocus(q)).map(q => q.id)).slice(0, 20); startSession(ids, 'prac'); },
  startSim: () => {
    const f = simForm(); S.settings.simN = f.n; S.settings.simMin = f.min; S.settings.simFb = f.fb; S.settings.simFmt = f.fmt; S.settings.simMix = { p: f.p, w: f.w }; save('settings');
    if(!f.mods.length) return toast('Elija al menos un eje.');
    if(f.p === 'libre'){ const pool = simPool(f.n, f.fmt, f.mods); return startSession(stratPick(pool, f.n, f.mods), 'sim', { limit: f.min*60, fb: f.fb }); }
    const c = mixCounts(f.n, f.w); if(!c) return toast('Escriba al menos un porcentaje mayor que cero.');
    const pool = simPool(f.n, f.fmt, f.mods), by = [1,2,3].map(d => pool.filter(q => dlev(q) === d).length), falta = [0,1,2].filter(i => c[i] > by[i]);
    if(falta.length){ window.__simPend = { f, c };
      modal(`<h3>No alcanzan las preguntas</h3><p class="small">En los ejes elegidos ${falta.map(i => `pidió ${c[i]} de dificultad ${i+1} y hay ${by[i]}`).join('; ')}.</p><p class="small">Puede completar con el nivel más cercano, o cambiar la mezcla: más ejes, menos preguntas u otros porcentajes.</p><div class="grid2"><button class="btn pri" data-act="startSimFill">Completar y empezar</button><button class="btn" data-act="closeM">Cambiar la mezcla</button></div>`); return; }
    runMixSim(f, c, false);
  },
  revRetry: d => { const s = S.sims[+d.i]; if(!s || !Array.isArray(s.q)) return; const ids = s.q.filter(r => QMAP[r[0]] && (r[1] < 0 || !QMAP[r[0]].o[r[1]] || !QMAP[r[0]].o[r[1]].ok)).map(r => r[0]); if(!ids.length) return toast('No hay falladas en ese simulacro.'); startSession(ids, 'prac', { title:'Falladas del simulacro del '+s.date }); },
  revAgain: d => { const s = S.sims[+d.i]; if(!s || !Array.isArray(s.q)) return; const ids = s.q.map(r => r[0]).filter(id => QMAP[id]); startSession(shuffle(ids), 'sim', { fb:true, title:'Repetición del simulacro del '+s.date }); },
  startSimFill: () => { closeModal(); const p = window.__simPend; window.__simPend = null; if(p) runMixSim(p.f, p.c, true); },
  retryWrong: () => { const ids = SES.ids.filter(id => { const a = SES.ans[id]; return !a || a.sel == null || !QMAP[id].o[a.sel].ok; }); startSession(ids, 'prac'); },
  pick: d => { const id = SES.ids[SES.i]; const a = SES.ans[id] || (SES.ans[id] = {}); if(a.revealed) return; a.sel = +d.k; if(SES.mode === 'sim' && !a.conf){} render(); },
  conf: d => { const id = SES.ids[SES.i]; const a = SES.ans[id]; a.conf = d.v; if(SES.mode === 'sim' && !SES.fb){ render(); } else ACT.check(); },
  check: () => {
    const id = SES.ids[SES.i], q = QMAP[id], a = SES.ans[id]; if(a.sel == null || !a.conf) return;
    a.revealed = true; const ok = !!q.o[a.sel].ok; a.ok = ok;
    if(SES.mode !== 'sim'){ recordAnswer(q, a.sel, a.conf, ok, 'prac'); addXP(ok ? 4*(q.d||2) : 1, 'pregunta'); }
    render();
    if(S.settings.sound) try{ navigator.vibrate && navigator.vibrate(ok ? 30 : [60,40,60]); }catch(e){}
  },
  showAll: () => { const id = SES.ids[SES.i]; SES.ans[id].showAll = true; render(); },
  nextQ: () => { if(SES.i < SES.ids.length-1){ SES.i++; render(); window.scrollTo(0,0); } },
  prevQ: () => { if(SES.i > 0){ SES.i--; render(); } },
  jump: d => { SES.i = +d.i; render(); },
  flag: () => { const id = SES.ids[SES.i]; SES.flags[id] = !SES.flags[id]; render(); },
  finish: () => { if(SES.mode === 'sim'){ const left = SES.ids.filter(id => !SES.ans[id] || SES.ans[id].sel == null).length; if(left && !confirmSheet(`Quedan ${left} sin responder. ¿Entregar?`, 'finishNow')) return; } finishSession(); },
  finishNow: () => { closeModal(); finishSession(); },
  pauseSes: () => { pauseSession(); go('practica'); },
  resumeSes: () => resumeSession(),
  discardSes: () => confirmSheet('¿Descartar la sesión en pausa? Se pierden sus respuestas.', 'discardNow'),
  discardNow: () => { closeModal(); sesClear(); render(); toast('Sesión descartada.'); },
  discardStart: () => { closeModal(); const p = window.__pendSes; window.__pendSes = null; sesClear(); if(p) startSession(...p); },
  askAI: () => { const id = SES.ids[SES.i], q = QMAP[id], a = SES.ans[id]; CHAT.push({ r:'user', t:`Caso: ${q.c}\nPregunta: ${q.p}\nOpciones: ${q.o.map(o=>'- '+o.t).join('\n')}\nYo respondí: ${q.o[a.sel].t}\nLa app dice que la correcta es: ${q.o.find(o=>o.ok).t} (${q.n} ${q.art||''}).\nExplícame la regla y por qué fallan los distractores.` }); go('ia'); },
  lessonDone: d => { if(!S.lessons[d.id]){ S.lessons[d.id] = today(); save('lessons'); day().les++; save('days'); addXP(15,'lección'); } render(); },
  speakEns: d => { const e = ENSMAP[d.id]; speakText(e.t, e.md.replace(/^#+\s*/gm,'').replace(/[|*>`]/g,' ').replace(/^- /gm,'').replace(/^-{3,}.*$/gm,'')); },
  speakLesson: d => { let l; MODS.some(m => (l = m.micro.find(x => x.id === d.id))); const txt = [l.t, (l.md||'').replace(/[|*#>!`]/g,' ').replace(/^- /gm,''), l.rec?'Para recordarlo: '+l.rec:'', l.trampa?'Trampa típica: '+l.trampa:''].join('\n'); speakText(l.t, txt); },
  podSave: d => podSave([d.id]),
  podSaveAll: () => podSave(PODS.filter(p => !podSaved[p.id]).map(p => p.id)),
  podDel: async d => { const p = PODS.find(x => x.id === d.id); const c = await caches.open('audio-car-v1'); await c.delete(new URL('audio/'+p.f, location.href).href); podSaved[d.id] = false; render(); },
  playMod: d => { const m = MMAP[d.m]; if(m.audio) speakText(m.audio.t, m.audio.txt); },
  playAll: () => { const txt = MODS.filter(m => m.audio && modInFocus(m)).map(m => m.audio.t+'.\n'+m.audio.txt).join('\n'); speakText('Modo radio', txt); },
  audToggle: () => { if(Audio_.playing){ Audio_.playing = false; speechSynthesis.cancel(); updAudioUI(); render(); } else { Audio_.playing = true; speakNext(); render(); } },
  audStop: () => { stopSpeak(); Audio_.title = ''; render(); },
  audBack: () => { Audio_.idx = Math.max(0, Audio_.idx - 3); speechSynthesis.cancel(); setTimeout(() => { if(Audio_.playing) speakNext(); }, 120); },
  playBlob: d => audPlay(d.id),
  delBlob: async d => { await Store.del('aud:'+d.id, 'blobs'); S.audios = S.audios.filter(a => a.id !== d.id); if(AudBlob.cur === d.id){ AudBlob.cur = ''; AudBlob.url = ''; } save('audios'); render(); },
  pyStart: d => { let ids; if(d.s === '?') ids = shuffle(PYR.map(p => p.id)).slice(0, 10); else if(d.s === '*') ids = pyOrder(PYR); else { const ps = PYR.filter(p => p.s === d.s); ids = pyOrder(ps); if(!ids.length) ids = ps.map(p => p.id); } if(!ids.length){ toast('No quedan pendientes. Use «10 al azar» para repasar.'); return; } PY = { list: ids, i:0, show:false }; go('pyr'); render(); },
  pyShow: () => { if(!PY) return; PY.show = true; render(); },
  pyGrade: d => { const id = PY.list[PY.i], k = +d.k; const prev = S.pyr[id] || { n:0 }; S.pyr[id] = { k, n: prev.n + 1, d: today() }; save('pyr'); addXP(k ? 2 : 1, 'pyr'); if(!k && PY.list.indexOf(id, PY.i + 1) < 0) PY.list.push(id); PY.i++; PY.show = false; if(PY.i >= PY.list.length){ PY = null; toast('Repaso terminado.'); } render(); },
  pyStop: () => { PY = null; render(); },
  cardsMod: d => { const list = shuffle(CARDS.filter(c => c.m === d.m).map(c => c.id)); FL = { list, i:0, flip:false }; go('fichas'); render(); },
  flashStart: () => { FL = { list: shuffle(cardsDue().map(c => c.id)).slice(0, 40), i:0, flip:false }; render(); },
  flashStop: () => { FL = null; render(); },
  flip: () => { if(!FL) return; FL.flip = !FL.flip; render(); },
  grade: d => { gradeCard(FL.list[FL.i], +d.g); if(+d.g < 3) FL.list.push(FL.list[FL.i]); FL.i++; FL.flip = false; if(FL.i >= FL.list.length){ FL = null; toast('Repaso terminado.'); } render(); },
  calNav: d => { const b = calMonth || today().slice(0,7); const [y, m] = b.split('-').map(Number); const dt = new Date(y, m-1+(+d.n), 1); calMonth = dt.getFullYear()+'-'+pad(dt.getMonth()+1); render(); },
  calDay: d => { const p = planFor(d.d); const D = S.days[d.d]; modal(`<h2>${fmtFecha(d.d)}</h2>${d.d===S.settings.examDate?'<p><b>Día del examen.</b></p>':''}${p?planHtml(p):'<p class="muted">Sin plan para este día.</p>'}${D?`<p class="small">Estudiaste ${fmtMin(D.sec)} · ${D.q} preguntas (${pct(D.ok,D.q)}%) · ${D.cards} fichas · ${D.les} lecciones · ${D.xp} XP</p>`:''}<div class="grid2"><button class="btn" data-act="markDay" data-d="${d.d}">${D&&D.done?'Desmarcar':'Marcar cumplido'}</button><button class="btn ghost" data-act="closeM">Cerrar</button></div>`); },
  markDay: d => { const D = day(d.d); D.done = !D.done; save('days'); closeModal(); render(); },
  closeM: () => closeModal(),
  savePlan: () => { S.settings.examDate = $('#exD').value; S.settings.startDate = $('#stD').value || today(); S.settings.goalMin = clamp(+$('#goal').value||90, 15, 600); save('settings'); _planKey = ''; toast('Plan recalculado.'); render(); },
  aiSave: () => { const p = $('#aiProv').value; S.settings.ai.prov = p; S.settings.ai.key = $('#aiKey').value.trim(); if(p === 'gemini') S.settings.ai.model = $('#aiModel').value.trim() || 'gemini-flash-latest'; else { S.settings.ai.omodel = $('#aiModel').value.trim(); S.settings.ai.base = $('#aiBase').value.trim(); } save('settings'); render(); },
  aiForget: () => { S.settings.ai.key = ''; save('settings'); render(); },
  aiClear: () => { CHAT = []; render(); },
  aiSend: async () => { const t = $('#aiQ').value.trim(); if(!t) return; CHAT.push({ r:'user', t }); render(); const ch = $('#chat'); ch.insertAdjacentHTML('beforeend', '<div class="msg a" id="thinking">Pensando…</div>'); try{ const ans = await askAI(t); CHAT.push({ r:'assistant', t: ans }); }catch(e){ CHAT.push({ r:'assistant', t:'No pude responder: '+e.message }); } render(); },
  impPaste: () => { try{ const r = importJSON(JSON.parse($('#impTxt').value)); toast(`Importadas ${r.n} preguntas`+(r.errs.length?` · ${r.errs.length} inválidas`:'')); render(); }catch(e){ toast('Error: '+e.message); } },
  impPrac: d => { const b = S.imports.find(x => x.id === d.id); if(!b) return; if(!b.on){ b.on = true; save('imports'); rebuildCatalog(); } const ids = shuffle(b.qs.map(q => q.id)).slice(0, 20); startSession(ids, 'prac'); },
  impToggle: d => { const b = S.imports.find(x => x.id === d.id); b.on = !b.on; save('imports'); rebuildCatalog(); render(); },
  impDel: d => { S.imports = S.imports.filter(x => x.id !== d.id); save('imports'); rebuildCatalog(); render(); },
  copySchema: () => copy(SCHEMA),
  expDown: () => download('estudio-car-progreso-'+today()+'.json', backup()),
  expCopy: () => copy(backup()),
  copyReport: () => copy(report()),
  reset: () => confirmSheet('Se borrará todo tu progreso de este teléfono. ¿Seguro?', 'resetNow'),
  resetNow: async () => { closeModal(); for(const k of KEYS){ await Store.del(k); } location.reload(); },
  install: async () => { if(window.__bip){ window.__bip.prompt(); window.__bip = null; } }
};
function confirmSheet(msg, act){ modal(`<h3>${esc(msg)}</h3><div class="grid2"><button class="btn red" data-act="${act}">Sí</button><button class="btn" data-act="closeM">No</button></div>`); return false; }

document.addEventListener('click', e => {
  const a = e.target.closest('[data-act]'); const g = e.target.closest('[data-go]');
  if(a){ const f = ACT[a.dataset.act]; if(f){ e.preventDefault(); f(a.dataset, e); } return; }
  if(g){ e.preventDefault(); go(g.dataset.go); }
});
window.addEventListener('online', render); window.addEventListener('offline', render);
window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); window.__bip = e; });

/* ---------- arranque ---------- */
(async function boot(){
  await Store.open();
  for(const k of KEYS){ const v = await Store.get(k); if(v !== undefined && v !== null) S[k] = (k === 'settings') ? Object.assign({}, DEF_SETTINGS, v, { ai: Object.assign({}, DEF_SETTINGS.ai, v.ai||{}) }) : v; }
  try{ if(navigator.storage && navigator.storage.persist) navigator.storage.persist(); }catch(e){}
  try{ const ps = await Store.get(SESKEY); if(ps && ps.ids && ps.ids.length) PAUSED = ps; }catch(e){}
  rebuildCatalog(); applyTheme(); parseHash(); render();
  if(PODS.length && PODOK) podCheck().then(() => { if(route === 'audio' || route === 'mod') render(); podAuto(); });
  window.addEventListener('online', () => { if(PODS.length) podAuto(); });
  if('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')){ navigator.serviceWorker.register('sw.js').catch(()=>{}); }
})();
})();
