"""Trilingual page for ARA 1170 (EN default, PT, ES). Copper soft-gear UI."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1170 — Physical Accessibility Companion</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#5a2c17,transparent),radial-gradient(820px 520px at 112% 112%,#3d1e2e,transparent),#170d08;color:#ffe9dc}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,233,220,.08);border:1px solid rgba(255,179,138,.28);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#f0c4a8;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#e08a5a,#ffb38a);color:#2a1408}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px;line-height:1.05}.sub{color:#e8bda2;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:minmax(280px,.85fr) 1.4fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,233,220,.06);border:1px solid rgba(255,179,138,.22);border-radius:28px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.gearbox{position:relative;width:min(320px,80vw);margin:6px auto;aspect-ratio:1}
.gear{width:100%;height:100%;transition:transform .8s ease}
.gearcenter{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.gearcenter b{font-size:64px;line-height:1;color:#ffb38a}.gearcenter span{color:#e8bda2;text-transform:uppercase;letter-spacing:.1em;font-size:12px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,233,220,.06);border:1px solid rgba(255,179,138,.18);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:30px;display:block;color:#ffb38a}.kpi span{color:#e8bda2;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.bar{height:14px;border-radius:999px;background:#3a2418;overflow:hidden;margin:6px 0 14px}.bar i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#b87333,#ffb38a)}
.catrow{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chip{border:1px solid rgba(255,179,138,.35);border-radius:999px;padding:7px 13px;background:rgba(224,138,90,.14);font-weight:700}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:13px 15px;border-radius:18px;background:rgba(255,233,220,.05);margin-top:9px}
.row .nm{flex:1 1 220px;min-width:0}.seg{display:inline-flex;flex-wrap:wrap;gap:4px;background:rgba(0,0,0,.28);border-radius:999px;padding:4px}
.seg button{border:0;border-radius:999px;padding:6px 11px;background:transparent;color:#e8bda2;font-weight:700;cursor:pointer;font-size:13px}
.seg button.on[data-st="ok"]{background:#7fb069;color:#10240c}.seg button.on[data-st="attention"]{background:#e8b44a;color:#2a1c04}
.seg button.on[data-st="missing"]{background:#d96c4f;color:#2a0f06}.seg button.on[data-st="na"]{background:#8a7a70;color:#1c1410}
.prio{padding:12px 15px;border-left:4px solid #e08a5a;border-radius:12px;background:rgba(224,138,90,.1);margin-top:9px;line-height:1.5}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,179,138,.3);background:#120905;color:#ffe9dc;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#e08a5a,#ffb38a);color:#2a1408;cursor:pointer;margin-top:12px}
.note{color:#d9a98c;font-size:14px;line-height:1.6;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1170 · ⚙</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="gear_title"></h2>
<div class="gearbox"><svg class="gear" id="gear" viewBox="0 0 200 200" role="img" aria-label="soft gear">
<circle cx="100" cy="100" r="72" fill="none" stroke="#b87333" stroke-width="26" stroke-dasharray="20 17.7" stroke-linecap="round"/>
<circle cx="100" cy="100" r="58" fill="rgba(224,138,90,.13)" stroke="#ffb38a" stroke-width="3"/>
<circle cx="100" cy="100" r="40" fill="none" stroke="#e08a5a" stroke-width="2" stroke-dasharray="4 7"/></svg>
<div class="gearcenter"><b id="k-score">–</b><span data-i18n="score"></span><strong id="k-grade"></strong></div></div>
<p class="note" data-i18n="gear_hint"></p></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="ok_count"></span><b id="k-ok">–</b></div>
<div class="kpi"><span data-i18n="pending"></span><b id="k-pending">–</b></div>
<div class="kpi"><span data-i18n="breaks_kpi"></span><b id="k-breaks">–</b></div></div>
<h2 data-i18n="by_category"></h2><div id="cats"></div>
<h2 data-i18n="break_plan"></h2><div class="chips" id="breakchips"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="priorities"></h2><div id="prios"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="checklist"></h2><p class="note" data-i18n="checklist_hint"></p><div id="rows"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="try_hint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="evaluate"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Physical Accessibility Companion",subtitle:"A gentle copper gear for your day: check mobility routes, transfers, reach, breaks and equipment, see a score and practical priorities — private and offline.",gear_title:"The day's gear",gear_hint:"The soft gear turns as the checklist improves. Tap a status on any row to rescore instantly.",score:"score / 100",indicators:"Day indicators",ok_count:"Items ok",pending:"Priorities",breaks_kpi:"Breaks planned",by_category:"Score by category",break_plan:"Break plan (from 09:00)",priorities:"Practical priorities",checklist:"Environment & day checklist",checklist_hint:"Mark each item ok, attention, missing or n/a. Weights (w1–w3) reflect how much it matters to your routine.",try:"Evaluate your own checklist",try_hint:"Paste JSON like the example ({\\"items\\":[...]}) and evaluate locally.",evaluate:"Evaluate",limits:"Honest limits: a local planning checklist only. It does not replace a health professional, physiotherapist, occupational therapist or a formal accessibility assessment. Stop and seek qualified help for pain, falls or unsafe transfers.",strong:"strong",steady:"steady",attention_grade:"needs attention",priority_grade:"priority first",mobility:"Mobility",transfers:"Transfers",reach:"Reach",breaks:"Breaks",equipment:"Equipment",st_ok:"ok",st_attention:"attention",st_missing:"missing",st_na:"n/a",action_mobility:"Clear and measure the route; remove loose obstacles and check lighting.",action_transfers:"Check support points and seat height before the next transfer.",action_reach:"Move daily items into the comfortable reach zone.",action_breaks:"Set a gentle timer and plan a posture change or rest pause.",action_equipment:"Inspect, charge or service the equipment and keep spares handy.",item_clear_path:"Clear main route",item_doorway:"Doorway clear width",item_night_light:"Night lighting on route",item_grab_bars:"Grab bars checked",item_chair_height:"Chair height for transfers",item_transfer_aid:"Transfer aid within reach",item_daily_reach:"Daily items in reach zone",item_kitchen_reach:"Kitchen items in reach zone",item_break_timer:"Break timer set",item_posture_change:"Posture-change pauses planned",item_aid_check:"Mobility aid inspected",item_charger:"Charger and cables tidy",item_spares:"Spare parts and tools handy",okmsg:"Checklist updated.",err:"Invalid JSON or items."},
pt:{title:"Companheiro de Acessibilidade Física",subtitle:"Uma engrenagem suave de cobre para o seu dia: confira rotas de mobilidade, transferências, alcance, pausas e equipamentos, veja a pontuação e prioridades práticas — privado e offline.",gear_title:"A engrenagem do dia",gear_hint:"A engrenagem suave gira conforme o checklist melhora. Toque num status de qualquer linha para repontuar na hora.",score:"pontuação / 100",indicators:"Indicadores do dia",ok_count:"Itens ok",pending:"Prioridades",breaks_kpi:"Pausas planejadas",by_category:"Pontuação por categoria",break_plan:"Plano de pausas (desde 09:00)",priorities:"Prioridades práticas",checklist:"Checklist do ambiente e do dia",checklist_hint:"Marque cada item como ok, atenção, faltando ou n/a. Os pesos (w1–w3) refletem o quanto ele importa na sua rotina.",try:"Avalie seu próprio checklist",try_hint:"Cole JSON como o exemplo ({\\"items\\":[...]}) e avalie localmente.",evaluate:"Avaliar",limits:"Limites honestos: apenas um checklist local de planejamento. Não substitui profissional de saúde, fisioterapeuta, terapeuta ocupacional nem avaliação formal de acessibilidade. Pare e busque ajuda qualificada em caso de dor, quedas ou transferências inseguras.",strong:"forte",steady:"estável",attention_grade:"precisa de atenção",priority_grade:"prioridade primeiro",mobility:"Mobilidade",transfers:"Transferências",reach:"Alcance",breaks:"Pausas",equipment:"Equipamentos",st_ok:"ok",st_attention:"atenção",st_missing:"faltando",st_na:"n/a",action_mobility:"Libere e meça a rota; retire obstáculos soltos e confira a iluminação.",action_transfers:"Confira apoios e altura do assento antes da próxima transferência.",action_reach:"Traga itens do dia a dia para a zona de alcance confortável.",action_breaks:"Ajuste um timer suave e planeje mudança de postura ou pausa de descanso.",action_equipment:"Inspecione, carregue ou revise o equipamento e deixe peças reserva à mão.",item_clear_path:"Rota principal livre",item_doorway:"Largura livre das portas",item_night_light:"Iluminação noturna da rota",item_grab_bars:"Barras de apoio conferidas",item_chair_height:"Altura da cadeira p/ transferências",item_transfer_aid:"Auxílio de transferência ao alcance",item_daily_reach:"Itens diários na zona de alcance",item_kitchen_reach:"Itens da cozinha na zona de alcance",item_break_timer:"Timer de pausas ajustado",item_posture_change:"Pausas de mudança de postura planejadas",item_aid_check:"Auxílio de mobilidade inspecionado",item_charger:"Carregador e cabos organizados",item_spares:"Peças reserva e ferramentas à mão",okmsg:"Checklist atualizado.",err:"JSON ou itens inválidos."},
es:{title:"Compañero de Accesibilidad Física",subtitle:"Un engranaje suave de cobre para tu día: revisa rutas de movilidad, transferencias, alcance, pausas y equipos, mira la puntuación y prioridades prácticas — privado y sin conexión.",gear_title:"El engranaje del día",gear_hint:"El engranaje suave gira a medida que mejora la lista. Toca un estado en cualquier fila para repuntuar al instante.",score:"puntuación / 100",indicators:"Indicadores del día",ok_count:"Ítems ok",pending:"Prioridades",breaks_kpi:"Pausas planificadas",by_category:"Puntuación por categoría",break_plan:"Plan de pausas (desde 09:00)",priorities:"Prioridades prácticas",checklist:"Lista del entorno y del día",checklist_hint:"Marca cada ítem como ok, atención, falta o n/a. Los pesos (w1–w3) reflejan cuánto importa en tu rutina.",try:"Evalúa tu propia lista",try_hint:"Pega JSON como el ejemplo ({\\"items\\":[...]}) y evalúa localmente.",evaluate:"Evaluar",limits:"Límites honestos: solo una lista local de planificación. No sustituye a un profesional de salud, fisioterapeuta, terapeuta ocupacional ni una evaluación formal de accesibilidad. Detente y busca ayuda cualificada ante dolor, caídas o transferencias inseguras.",strong:"fuerte",steady:"estable",attention_grade:"necesita atención",priority_grade:"prioridad primero",mobility:"Movilidad",transfers:"Transferencias",reach:"Alcance",breaks:"Pausas",equipment:"Equipos",st_ok:"ok",st_attention:"atención",st_missing:"falta",st_na:"n/a",action_mobility:"Despeja y mide la ruta; retira obstáculos sueltos y revisa la iluminación.",action_transfers:"Revisa apoyos y altura del asiento antes de la próxima transferencia.",action_reach:"Trae los objetos diarios a la zona de alcance cómodo.",action_breaks:"Ajusta un temporizador suave y planifica cambio de postura o pausa de descanso.",action_equipment:"Inspecciona, carga o revisa el equipo y ten repuestos a mano.",item_clear_path:"Ruta principal despejada",item_doorway:"Ancho libre de puertas",item_night_light:"Iluminación nocturna de la ruta",item_grab_bars:"Barras de apoyo revisadas",item_chair_height:"Altura de silla p/ transferencias",item_transfer_aid:"Ayuda de transferencia al alcance",item_daily_reach:"Objetos diarios en zona de alcance",item_kitchen_reach:"Objetos de cocina en zona de alcance",item_break_timer:"Temporizador de pausas ajustado",item_posture_change:"Pausas de cambio de postura planificadas",item_aid_check:"Ayuda de movilidad inspeccionada",item_charger:"Cargador y cables ordenados",item_spares:"Repuestos y herramientas a mano",okmsg:"Lista actualizada.",err:"JSON o ítems no válidos."}};
let lang=localStorage.getItem("ara1170-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function nm(it){const t=I18N[lang];return (it.id&&t["item_"+it.id])||it.name;}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-score").textContent=d.score;
 document.getElementById("k-grade").textContent=t[d.grade]||t[d.grade+"_grade"]||d.grade;
 document.getElementById("gear").style.transform="rotate("+(d.score*1.8)+"deg)";
 document.getElementById("k-ok").textContent=d.ok_count+"/"+d.count;
 document.getElementById("k-pending").textContent=d.pending_count;
 document.getElementById("k-breaks").textContent=d.break_count;
 document.getElementById("cats").innerHTML=Object.entries(d.by_category).map(([c,v])=>
  '<div class="catrow"><strong>'+t[c]+'</strong><span>'+v.score+' · '+v.ok+'/'+v.total+'</span></div><div class="bar"><i style="width:'+v.score+'%"></i></div>').join("");
 document.getElementById("breakchips").innerHTML=d.breaks.map(b=>'<span class="chip">'+b.at+' · '+b.minutes+' min</span>').join("");
 document.getElementById("prios").innerHTML=d.priorities.map(p=>
  '<div class="prio"><strong>'+nm(p)+'</strong> · '+t[p.category]+' · '+t["st_"+p.status]+'<br>'+t["action_"+p.category]+'</div>').join("");
 document.getElementById("rows").innerHTML=d.items.map((it,i)=>
  '<div class="row"><div class="nm"><strong>'+nm(it)+'</strong><br><small>'+t[it.category]+' · w'+(it.weight||1)+'</small></div>'+
  '<div class="seg">'+["ok","attention","missing","na"].map(s=>'<button data-i="'+i+'" data-st="'+s+'" class="'+(it.status===s?"on":"")+'">'+t["st_"+s]+'</button>').join("")+'</div></div>').join("");
 document.querySelectorAll(".seg button").forEach(b=>b.onclick=async()=>{
  const items=d.items.map((it,i)=>i===+b.dataset.i?{...it,status:b.dataset.st}:it);
  try{const r=await fetch("/api/rotina",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({items})});
   if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=t.okmsg;}
  catch(e){document.getElementById("msg").textContent=t.err;}});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1170-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/rotina",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].okmsg;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({items:[{name:"Clear main route",category:"mobility",status:"ok",weight:3},{name:"Grab bars checked",category:"transfers",status:"missing",weight:3}],break_every_min:45},null,2);
apply();
</script></body></html>
"""
