#!/usr/bin/env python3
"""Build the standalone Swedish information-budget report from measured JSON.

Run the two structure-budget experiments first, then this script. --check checks
that the committed HTML matches the current data and template without writing.
No browser dependencies, CDN assets or runtime data requests are used.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TEMPLATE = r'''<!doctype html>
<html lang="sv">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0c1219">
  <meta name="description" content="Utforska mätta informationsbudgetar för en 3D-våg och periodiska 2D-flöden. Jämför våg, ström, energi och viskös energiomvandling.">
  <title>Hur lite information räcker? · Strukturlabbet</title>
  <style>
    :root{color-scheme:dark;--bg:#0c1219;--panel:#131d28;--panel2:#192633;--line:#2a3a4b;--text:#e7edf4;--muted:#a0b0c1;--teal:#5ce0c4;--amber:#f4bd7b;--blue:#8ebcff;--rose:#ec9bbe;--violet:#b8a3ff;--mono:"SFMono-Regular",Consolas,monospace}
    *{box-sizing:border-box}body{margin:0;color:var(--text);background:var(--bg);font:15px/1.65 Inter,"Segoe UI",system-ui,sans-serif}main{max-width:1220px;margin:auto;padding:28px 30px 54px}a{color:var(--teal);text-underline-offset:3px}button,input,select{font:inherit}button,select{border:1px solid var(--line);border-radius:8px;color:var(--text);background:var(--panel2)}button{cursor:pointer}button:focus-visible,select:focus-visible,a:focus-visible,[tabindex]:focus-visible{outline:2px solid var(--teal);outline-offset:3px}button:disabled,select:disabled{opacity:.62;cursor:default}select{width:100%;padding:10px 29px 10px 12px;min-height:44px;font-size:13px}h1,h2,h3,p{margin:0}h1{font-size:clamp(34px,5.5vw,62px);line-height:1.08;letter-spacing:-.055em;font-weight:650;max-width:800px;margin:17px 0 18px}h2{font-size:24px;line-height:1.3;letter-spacing:-.025em;font-weight:600}h3{font-size:16px;line-height:1.4;font-weight:600}nav{display:flex;justify-content:space-between;gap:16px;margin-bottom:43px;font-size:12px}nav a{color:var(--muted);text-decoration:none}.eyebrow{font-size:10px;letter-spacing:.16em;font-weight:650;color:var(--teal);text-transform:uppercase}.intro{font-size:18px;color:var(--muted);max-width:810px}.lead-note{font-size:12px;color:var(--muted);margin:18px 0 32px}.pill{display:inline-block;border:1px solid #33564f;border-radius:20px;padding:3px 10px;color:#b1e6d9;font-size:10px;letter-spacing:.04em;margin-right:8px}.mode-tabs{display:flex;gap:6px;border-bottom:1px solid var(--line);padding-bottom:12px;margin:0 0 22px}.mode-tabs button{font-size:14px;padding:11px 18px;border-color:transparent;background:transparent;color:var(--muted)}.mode-tabs button[aria-pressed=true]{background:#173932;color:var(--teal);border-color:#38665a}.explorer{scroll-margin-top:16px}.section-heading{display:flex;justify-content:space-between;gap:20px;align-items:flex-start;margin-bottom:18px}.section-heading p{color:var(--muted);font-size:12px;margin-top:8px;max-width:760px}.scope-label{font-size:10px;white-space:nowrap;letter-spacing:.04em;color:var(--teal);padding-top:8px}.selectors{display:grid;grid-template-columns:1.5fr .8fr 1.25fr;gap:16px;margin:21px 0 14px}.selectors.secondary{grid-template-columns:1.5fr .8fr 1.25fr;margin-top:0}.control{display:flex;flex-direction:column;gap:6px}.control>span{font-size:11px;color:var(--muted)}.control-help{font-size:11px;color:var(--muted);align-self:center;padding-top:22px}.control-help strong{color:var(--text);font-weight:500}.context-note{border-left:2px solid #3c6861;padding:2px 0 2px 13px;color:var(--muted);font-size:12px;margin:18px 0 22px;max-width:1000px}.context-note strong{color:var(--text);font-weight:500}.summary-grid{display:grid;grid-template-columns:1.05fr 1fr 1fr;gap:14px;margin-bottom:22px}.summary-card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px}.summary-card:first-child{background:linear-gradient(140deg,#18352f,#14242b);border-color:#35584f}.summary-card .label{font-size:10px;letter-spacing:.06em;color:var(--muted)}.summary-card .value{font-size:32px;line-height:1.2;font-weight:550;letter-spacing:-.04em;margin:10px 0 8px;overflow-wrap:anywhere}.summary-card:first-child .value{color:var(--teal)}.summary-card .detail{font-size:11px;color:var(--muted);line-height:1.6}.summary-card .detail strong{font-weight:500;color:var(--text)}.study-grid{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(270px,1fr);gap:18px}.plot-card,.inspect-card{border:1px solid var(--line);background:var(--panel);border-radius:12px;padding:20px;min-width:0}.card-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:12px}.card-head p{font-size:11px;color:var(--muted);margin-top:5px}.chart-wrap{width:100%;margin-top:8px}.chart-wrap svg{display:block;width:100%;height:auto;overflow:visible}.chart-wrap text{font-family:Inter,"Segoe UI",system-ui,sans-serif}.legend{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:10px;color:var(--muted);margin:8px 0 10px}.legend>span{display:flex;gap:6px;align-items:center}.legend i{width:14px;height:2px;display:inline-block}.legend .excluded{opacity:.55}.chart-note{font-size:10px;color:var(--muted);line-height:1.6}.inspect-card .control{margin:13px 0 12px}.status{border:1px solid #3b665b;color:var(--teal);background:#17372f;padding:9px 11px;border-radius:7px;font-size:11px;margin:13px 0}.status.fail{border-color:#73513b;color:var(--amber);background:#32261e}.status.neutral{border-color:var(--line);color:var(--muted);background:var(--panel2)}.metric-list{display:flex;flex-direction:column;gap:0}.metric-row{padding:10px 0;border-bottom:1px solid #243443;display:grid;grid-template-columns:1fr auto;column-gap:8px;align-items:baseline}.metric-row:last-child{border:0}.metric-row .name{font-size:11px;color:#c5d3df}.metric-row .result{font:13px/1.4 var(--mono);color:var(--teal)}.metric-row .result.fail{color:var(--amber)}.metric-row small{font-size:9px;color:var(--muted);grid-column:1/-1}.metric-row.excluded .result{color:var(--muted)}.inspection-bytes{font-size:11px;color:var(--muted);margin-top:14px;line-height:1.7}.inspection-bytes strong{color:var(--text);font-weight:500}.extra-metrics{font-size:11px;color:var(--muted);border-top:1px solid var(--line);margin-top:15px;padding-top:13px}.extra-metrics p{margin-top:7px}.extra-metrics strong{color:var(--text);font-weight:500}.budget-table{margin-top:24px}.budget-table summary{cursor:pointer;color:#c5d3df;font-size:13px}.table-scroll{overflow:auto;max-height:430px;margin-top:14px;border:1px solid var(--line);border-radius:9px}table{width:100%;border-collapse:collapse;white-space:nowrap;font-size:11px}th,td{text-align:right;padding:10px 13px;border-bottom:1px solid #243443}th:first-child,td:first-child{text-align:left}th{position:sticky;top:0;background:#1a2936;color:#c6d4df;font-weight:500;font-size:10px;z-index:1}tbody tr:last-child td{border-bottom:0}tbody tr.selected{background:#1b3c35}td button{background:transparent;padding:0;border:0;text-align:left;font-size:11px;color:var(--teal)}td.pass{color:var(--teal)}td.fail{color:var(--amber)}.table-note{font-size:10px;color:var(--muted);margin-top:9px}.lessons{margin-top:52px}.lessons .section-heading{margin-bottom:20px}.lessons-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.lesson{padding:23px;border:1px solid var(--line);border-radius:12px;background:#111b25}.lesson .number{font:11px var(--mono);color:var(--teal)}.lesson h3{margin:14px 0 10px}.lesson p{font-size:12px;line-height:1.8;color:var(--muted)}.lesson .big{font:29px/1.4 var(--mono);letter-spacing:-.04em;color:var(--amber);margin:17px 0 3px}.lesson .caption{font-size:10px;line-height:1.6;color:var(--muted)}.lesson .compare{font-size:11px;color:#c5d3df;margin:13px 0 0}.methodology{margin-top:42px;padding-top:26px;border-top:1px solid var(--line);display:grid;grid-template-columns:.75fr 1.4fr;gap:35px}.methodology h2{font-size:22px}.methodology .body p{font-size:12px;color:var(--muted);margin-bottom:13px}.methodology strong{color:var(--text);font-weight:500}.reference-note{border:1px solid var(--line);padding:14px 16px;border-radius:8px;font-size:11px;color:var(--muted);margin-top:20px;line-height:1.8}.reference-note strong{color:var(--text);font-weight:500}.sources{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:24px}.source-card{border:1px solid var(--line);border-radius:10px;padding:18px}.source-card h3{font-size:13px;margin-bottom:9px}.source-card a{font-size:11px;margin-right:14px}.source-card p{color:var(--muted);font-size:11px;margin-top:8px}footer{margin-top:32px;padding-top:18px;border-top:1px solid var(--line);font-size:10px;color:var(--muted);display:flex;justify-content:space-between;gap:15px}.error-notice{border:1px solid #73513b;background:#32261e;color:var(--amber);border-radius:8px;padding:15px;margin-bottom:20px}[hidden]{display:none!important}
    @media(max-width:980px){main{padding:24px 22px 40px}.study-grid{grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr)}.plot-card,.inspect-card{padding:16px}.summary-card{padding:17px}.summary-card .value{font-size:27px}.lessons-grid{gap:12px}.lesson{padding:18px}}
    @media(max-width:760px){main{padding:21px 16px 35px}nav{margin-bottom:30px;font-size:11px}h1{font-size:42px}.intro{font-size:16px}.mode-tabs button{font-size:12px;padding:10px 12px}.section-heading{display:block}.scope-label{display:block;margin-top:7px}.selectors,.selectors.secondary{grid-template-columns:1fr 1fr;gap:12px}.selectors .control:first-child{grid-column:1/-1}.control-help{padding-top:0;grid-column:1/-1}.summary-grid{grid-template-columns:1fr;gap:10px}.summary-card{display:grid;grid-template-columns:1fr 1fr;gap:4px 16px;align-items:baseline}.summary-card .label{grid-column:1}.summary-card .value{grid-column:2;grid-row:1/3;text-align:right;font-size:29px;margin:0}.summary-card .detail{grid-column:1;font-size:10px}.study-grid{grid-template-columns:1fr}.inspect-card .metric-list{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}.metric-row:last-child{border-bottom:1px solid #243443}.lessons{margin-top:38px}.lessons-grid{grid-template-columns:1fr}.lesson .big{font-size:26px;margin-top:10px}.lesson h3{margin-top:10px}.methodology{grid-template-columns:1fr;gap:16px;margin-top:33px}.sources{grid-template-columns:1fr}footer{font-size:9px}}
    @media(max-width:420px){h1{font-size:37px}.summary-card .value{font-size:25px}.inspect-card .metric-list{grid-template-columns:1fr}.selectors.secondary{grid-template-columns:1fr}.selectors.secondary .control{grid-column:1}.selectors{grid-template-columns:1fr}.selectors .control{grid-column:1}.mode-tabs button{padding:9px 10px}.plot-card{padding:13px}}
    @media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
  </style>
</head>
<body>
<main>
  <nav aria-label="Navigering"><a href="quantum3d.html">← Till 3D-labbet</a><a href="https://github.com/izaxon/dot-product-checks">Kod och experiment ↗</a></nav>
  <header>
    <div class="eyebrow">STRUKTURLABBET / INFORMATIONSBUDGET</div>
    <h1>Hur lite information räcker?</h1>
    <p class="intro">En våg kan se rätt ut och ändå bära fel ström. Ett flöde kan se nästan likadant ut och ändå omvandla fel mängd energi. Här mäter vi vad som måste sparas.</p>
    <p class="lead-note"><span class="pill">3D-våg · 2D-flöde</span> Reproducerbara mätningar. Minsta <em>provade</em> budget, för angivna felmått och fall.</p>
  </header>
  <noscript><p class="error-notice">Aktivera JavaScript för att utforska kurvorna. Fullständiga rapporter och mätdata finns i länkarna längst ned.</p></noscript>
  <div id="error" class="error-notice" role="alert" hidden></div>
  <section class="explorer" aria-labelledby="explorer-title">
    <div class="mode-tabs" role="group" aria-label="Välj fysik"><button type="button" data-mode="wave" aria-pressed="true">Våg · ögonblicksbild</button><button type="button" data-mode="flow" aria-pressed="false">Flöde · utveckling</button></div>
    <div class="section-heading"><div><h2 id="explorer-title">Vad måste vågen behålla?</h2><p id="case-description"></p></div><span class="scope-label" id="scope-label"></span></div>
    <div class="selectors">
      <label class="control"><span>Försök</span><select id="case"></select></label>
      <label class="control"><span id="time-label">Granskade ögonblicksbilder</span><select id="time"></select></label>
      <label class="control"><span id="method-label">Urval av moder</span><select id="method"></select></label>
    </div>
    <div class="selectors secondary">
      <label class="control"><span>Vad måste bli rätt?</span><select id="requirements"></select></label>
      <label class="control"><span>Största tillåtna fel per krav</span><select id="tolerance"><option value="0.1">10 %</option><option value="0.01" selected>1 %</option><option value="0.001">0,1 %</option></select></label>
      <p class="control-help" id="gate-help"></p>
    </div>
    <p class="context-note" id="context-note"></p>
    <div class="summary-grid" aria-live="polite" aria-atomic="true">
      <article class="summary-card"><div class="label">MINSTA PROVADE BUDGET</div><div class="value" id="minimum-value">—</div><p class="detail" id="minimum-detail"></p></article>
      <article class="summary-card"><div class="label">KODAD PAYLOAD INKLUSIVE BAS</div><div class="value" id="payload-value">—</div><p class="detail" id="payload-detail"></p></article>
      <article class="summary-card"><div class="label">STÖRSTA FEL I VALDA KRAV</div><div class="value" id="limit-value">—</div><p class="detail" id="limit-detail"></p></article>
    </div>
    <div class="study-grid">
      <section class="plot-card" aria-labelledby="plot-title">
        <div class="card-head"><div><h3 id="plot-title">Färre moder, större fel?</h3><p id="plot-subtitle"></p></div></div>
        <div class="chart-wrap" id="chart"></div>
        <div class="legend" id="legend"></div>
        <p class="chart-note">Båda axlarna är logaritmiska. Värden under 0,000001 % ritas på nederkanten; exakta tal visas intill. Streckade kurvor ingår inte i dina valda godkännandekrav. Punkterna är provade budgetar, linjerna hjälper ögat.</p>
      </section>
      <section class="inspect-card" aria-labelledby="inspect-title">
        <h3 id="inspect-title">Granska en budget</h3>
        <label class="control"><span>Visad representation</span><select id="budget"></select></label>
        <div class="status" id="budget-status"></div>
        <div class="metric-list" id="metrics"></div>
        <p class="inspection-bytes" id="inspection-bytes"></p>
        <div class="extra-metrics" id="extra-metrics"></div>
      </section>
    </div>
    <details class="budget-table"><summary>Visa alla provade budgetar och fel</summary><div class="table-scroll"><table><thead id="table-head"></thead><tbody id="table-body"></tbody></table></div><p class="table-note" id="table-note"></p></details>
    <p class="reference-note" id="reference-note"></p>
  </section>
  <section class="lessons" aria-labelledby="lessons-title">
    <div class="section-heading"><div><div class="eyebrow">TRE SAKER ATT TA MED SIG</div><h2 id="lessons-title">Små strukturer kan vara avgörande</h2></div></div>
    <div class="lessons-grid">
      <article class="lesson"><span class="number">01 / VÅGENS ENERGI</span><h3>Svag amplitud, mycket energi</h3><p id="wave-lesson"></p><div class="big" id="wave-energy"></div><p class="caption">av den kinetiska energin försvinner om den svaga moden kastas.</p><p class="compare" id="wave-exact"></p></article>
      <article class="lesson"><span class="number">02 / FLÖDETS GRADIENTER</span><h3>Litet hastighetsfel räcker inte</h3><p id="flow-lesson"></p><div class="big" id="flow-dissipation"></div><p class="caption">fel i momentan viskös energiomvandling när den fina skjuvmoden utelämnas.</p><p class="compare" id="flow-speed"></p></article>
      <article class="lesson"><span class="number">03 / FÖRUTSÄGA FRAMTIDEN</span><h3>Nya moder kan behövas</h3><p id="closure-lesson"></p><div class="big" id="closure-error"></div><p class="caption">största uppmätta hastighetsfel när bara de två ursprungliga moderna följs.</p><p class="compare" id="closure-note"></p></article>
    </div>
  </section>
  <section class="methodology" aria-labelledby="methodology-title">
    <div><div class="eyebrow">VAD MÄTNINGEN BETYDER</div><h2 id="methodology-title">Beskrivningen måste passa det vi vill bevara.</h2></div>
    <div class="body">
      <p><strong>Vågförsöket kodar ögonblicksbilder från 3D-labbet.</strong> En sinusbas med explicit modlista jämförs med hela den komplexa vågen. Hårdväggen återställs vid avkodning, och först därefter mäts felen. Urvalet känner den fullständiga bilden. Vi har alltså mätt kodningsfel, inte byggt en reducerad dubbelspaltsmodell som själv förutsäger framtiden.</p>
      <p><strong>Flödesförsöket utvecklar egna reducerade modeller.</strong> Varje fast Fourierbas startar med sina projicerade initialvillkor och får sedan utvecklas själv. Referenslösningen används vid utvärderingen. Vi jämför också projektion av referensens ögonblicksbilder i samma bas: den uppgiften är annorlunda än självständig utveckling.</p>
      <p><strong>Payload är inte hela programmets minne.</strong> Vågens tal inkluderar komplexa koefficienter och UInt32-index. Flödet inkluderar oberoende konjugatpar, två medelhastigheter, värmeintegralen och basmetadata. Gemensam geometri, ekvation, precision, dekoder, objekt och arbetsarrayer ingår inte. Tidsintegrationen använder fortfarande täta arrayer. Ingen GPU-minnesbesparing eller uppmätt hastighetsvinst påstås.</p>
      <p><strong>Fasen finns kvar.</strong> En komplex koefficient motsvarar två reella tal. Vi sparar båda. Konjugerar vi hela labbets våg blir täthet och kinetisk energi oförändrade, medan strömriktningen vänds: relativt strömfel 200 %. Därför kan en överensstämmande bild inte ensam avgöra om representationen är tillräcklig.</p>
      <p><strong>Detta är avgränsade försök.</strong> Flödet är periodiskt, inkompressibelt och tvådimensionellt. Värme är en integrerad energibokföring per massa, ingen temperaturmodell. Fel över förloppet gäller de angivna observationstiderna. Varken godtyckliga 3D-flöden eller en universell minsta representation har testats.</p>
    </div>
  </section>
  <section class="sources" aria-label="Underlag och reproduktion">
    <article class="source-card"><h3>Våg: modell, mätdata och reproduktion</h3><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/results/wave-structure-budget.md">Läs rapporten ↗</a><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/results/wave-structure-budget.json">Alla mätdata ↗</a><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/wave-structure-budget.py">Experimentkod ↗</a><p>Sinusmoder av den befintliga gittervågen, med separat fri periodisk kontroll.</p></article>
    <article class="source-card"><h3>Flöde: modell, mätdata och reproduktion</h3><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/results/flow-structure-budget.md">Läs rapporten ↗</a><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/results/flow-structure-budget.json">Alla mätdata ↗</a><a href="https://github.com/izaxon/dot-product-checks/blob/main/experiments/flow-structure-budget.py">Experimentkod ↗</a><p>Periodisk Navier–Stokes i 2D, med kontroller av energibalans och referensens upplösning.</p></article>
  </section>
  <footer><span>Genererad direkt från experimentens JSON. Inga externa resurser krävs.</span><a href="quantum3d.html">Öppna 3D-labbet ↗</a></footer>
</main>
<script id="experiment-data" type="application/json">{{DATA}}</script>
<script>
(() => {
  'use strict';
  const data = JSON.parse(document.getElementById('experiment-data').textContent);
  const $ = id => document.getElementById(id);
  const number = (v, digits = 2) => v.toLocaleString('sv-SE', { maximumFractionDigits: digits });
  const percent = value => {
    if (value === null || value === undefined || !Number.isFinite(value)) return 'ej definierat';
    if (value === 0) return '0 %';
    const p = value * 100;
    if (Math.abs(p) < 0.000001) return p.toExponential(2).replace('.', ',') + ' %';
    return number(p, p < 0.01 ? 6 : p < 1 ? 4 : 2) + ' %';
  };
  const bytes = value => number(value, 0) + ' byte';
  const esc = text => String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const colors = ['#5ce0c4', '#8ebcff', '#b8a3ff', '#f4bd7b', '#ec9bbe'];
  const metrics = {
    wave: [
      {key:'wave_relative_l2', label:'Komplex våg', detail:'Relativt L2; ingen omnormalisering'},
      {key:'mass_relative_error', label:'Kvarvarande sannolikhet', detail:'Relativt massfel'},
      {key:'density_relative_l1', label:'Täthet', detail:'Relativt L1; massförlust räknas'},
      {key:'current_relative_l2', label:'Sannolikhetsström', detail:'Relativt L2 på gitterkanter'},
      {key:'kinetic_energy_relative_error', label:'Kinetisk energi', detail:'Relativt fel; positiv energinivå'}
    ],
    flow: [
      {key:'velocityRelativeL2', label:'Hastighetsfält', detail:'Max samplat relativt L2; medelström exkluderad'},
      {key:'fluctuationEnergyRelative', label:'Rörelsens energi', detail:'Max samplat relativt fel i fluktuationsenergi'},
      {key:'dissipationRateRelative', label:'Dissipationshastighet', detail:'Max samplat relativt fel i viskös energiomvandling'},
      {key:'finalIntegratedHeatRelative', label:'Integrerad värme', detail:'Relativt fel vid förloppets slut'}
    ]
  };
  const requirements = {
    wave:[
      {id:'all', label:'Alla fem krav samtidigt', indices:[0,1,2,3,4]},
      {id:'density', label:'Bara täthet och massa', indices:[1,2]},
      {id:'wave', label:'Bara den komplexa vågen', indices:[0]},
      {id:'wave-current', label:'Våg och sannolikhetsström', indices:[0,3]}
    ],
    flow:[
      {id:'all', label:'Hastighet, energi, dissipation och värme', indices:[0,1,2,3]},
      {id:'velocity', label:'Bara hastighetsfältet', indices:[0]},
      {id:'energy', label:'Hastighet och rörelsens energi', indices:[0,1]},
      {id:'dissipation', label:'Hastighet, energi och dissipation', indices:[0,1,2]}
    ]
  };
  let mode = new URLSearchParams(location.search).get('mode') === 'flow' ? 'flow' : 'wave';
  let view;
  const setOptions = (element, options, selected) => {
    element.replaceChildren(...options.map(item => {
      const option = document.createElement('option'); option.value = item.value; option.textContent = item.label; return option;
    }));
    if (options.some(item => item.value === selected)) element.value = selected;
  };
  const candidateName = row => row.id === 'initial_support' ? 'Alla startmoder' : row.id === 'dominant_initial_support' ? 'Starkaste startmoden' : row.cutoff !== null && row.cutoff !== undefined ? 'Kvadratbas K = ' + row.cutoff : row.id;
  const selectedCase = () => data[mode].cases.find(item => item.id === $('case').value);
  const selectedRequirements = () => requirements[mode].find(item => item.id === $('requirements').value);
  const activeKeys = () => selectedRequirements().indices.map(i => metrics[mode][i].key);
  const largest = (row, keys) => keys.reduce((best, key) => {
    const v = row.metrics[key];
    return v === null || !Number.isFinite(v) ? {key, value:Infinity} : v > best.value ? {key, value:v} : best;
  }, {key:keys[0],value:-Infinity});
  const passes = (row, keys, tolerance) => keys.every(key => Number.isFinite(row.metrics[key]) && row.metrics[key] <= tolerance);

  function populateMode() {
    document.querySelectorAll('[data-mode]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.mode === mode)));
    setOptions($('case'), data[mode].cases.map(c => ({value:c.id,label:c.label})));
    setOptions($('requirements'), requirements[mode].map(r => ({value:r.id,label:r.label})), 'all');
    if (mode === 'wave') {
      setOptions($('method'), [{value:'amplitude',label:'Störst amplitud först'},{value:'energy',label:'Störst sinusbasisenergi först'}]);
    } else {
      setOptions($('method'), [{value:'all',label:'Alla provade baser'},{value:'sparse',label:'Bara valda startmoder'},{value:'square',label:'Bara kvadratbaser'}]);
    }
    $('time-label').textContent = mode === 'wave' ? 'Granskade ögonblicksbilder' : 'Granskat förlopp';
    $('method-label').textContent = mode === 'wave' ? 'Urval av moder' : 'Provad basfamilj';
    $('explorer-title').textContent = mode === 'wave' ? 'Vad måste vågen behålla?' : 'Vad måste flödet behålla?';
    $('scope-label').textContent = mode === 'wave' ? 'KODNING MOT NUMERISK REFERENS' : 'SJÄLVSTÄNDIG UTVECKLING I 2D';
    populateTimes();
  }
  function populateTimes() {
    if (mode === 'wave') {
      const item = selectedCase(), snapshots = item.snapshots;
      const options = snapshots.map((s, i) => ({value:String(i),label:'t = ' + number(s.time)}));
      if (item.aggregate_methods) options.unshift({value:'all',label:'Alla '+snapshots.length+' mättider'});
      setOptions($('time'), options, item.aggregate_methods ? 'all' : String(snapshots.length - 1));
      $('time').disabled = false;
    } else {
      setOptions($('time'), [{value:'all',label:'t = 0 … ' + number(data.flow.parameters.finalTime)}]);
      $('time').disabled = true;
    }
    render();
  }
  function buildView() {
    const item = selectedCase();
    const keys = activeKeys(), tolerance = Number($('tolerance').value);
    let rows, baseline, snapshot;
    if (mode === 'wave') {
      snapshot = $('time').value === 'all' ? {methods:item.aggregate_methods,aggregate:true} : item.snapshots[Number($('time').value)];
      const method = snapshot.methods.find(m => m.id === $('method').value);
      rows = method.rows.map(row => ({id:String(row.modes),budget:row.modes,name:number(row.modes,0)+' komplexa moder',shortName:number(row.modes,0),payload:row.payload_bytes,metrics:row.metrics,raw:row}));
      baseline = data.wave.full_amplitude_bytes;
    } else {
      rows = item.candidates.filter(row => $('method').value === 'all' || ($('method').value === 'square' ? row.cutoff !== null && row.cutoff !== undefined : row.cutoff === null || row.cutoff === undefined)).map(row => ({id:row.id,budget:row.storage.conjugatePairs,name:candidateName(row),shortName:candidateName(row),payload:row.storage.packedStateAndBasisBytes,metrics:row.maximumTrajectoryErrors,raw:row}));
      baseline = item.reference.storage.denseVelocityGridArrayBytes;
    }
    rows.sort((a,b) => a.payload-b.payload || a.budget-b.budget || a.id.localeCompare(b.id));
    const best = rows.find(row => passes(row, keys, tolerance)) || null;
    return {item, snapshot, rows, baseline, best, keys, tolerance};
  }
  function render() {
    view = buildView();
    const {item, snapshot, rows, baseline, best, keys, tolerance} = view;
    const allRequired = keys.length === metrics[mode].length;
    $('gate-help').innerHTML = '<strong>' + keys.length + ' ' + (keys.length===1?'krav':'krav') + ' ≤ ' + percent(tolerance) + '.</strong> ' + (allRequired ? 'Alla redovisade huvudmått måste klara gränsen.' : 'Övriga mått visas också, men avgör inte godkännandet.');
    if (mode === 'wave') {
      $('case-description').textContent = item.label + '. ' + data.wave.parameters.n + '³ celler i samma gittermodell som dubbelspaltslabbet.';
      $('context-note').innerHTML = '<strong>Ögonblicksbilder, inte en reducerad tidsutveckling.</strong> ' + (snapshot.aggregate ? 'Varje fel är det största över tiderna '+item.snapshots.map(s=>number(s.time)).join(', ')+'. En ny modlista väljs separat för varje bild; payloaden avser en bild åt gången.' : 'Urvalet känner den fulla vågen vid t = '+number(snapshot.time)+'.') + ' Gränsen avser kodningsfel mot numerisk referens. Inga bortkastade amplituder normaliseras tillbaka.';
      $('plot-subtitle').textContent = snapshot.aggregate ? 'Varje måtts största kodningsfel över de '+item.snapshots.length+' mättiderna.' : 'Relativt fel mot full våg vid t = ' + number(snapshot.time) + '.';
    } else {
      $('case-description').textContent = item.description;
      $('context-note').innerHTML = '<strong>Varje reducerat flöde utvecklas själv.</strong> Hastighet, energi och dissipation mäts som största fel vid ' + item.reference.history.length + ' observationer från t = 0 till ' + number(data.flow.parameters.finalTime) + '. Integrerad värme jämförs vid sluttiden. Inget löfte ges för varje mellanliggande tidpunkt.';
      $('plot-subtitle').textContent = 'Maximala samplade fältfel och slutligt värmefel mot referensen.';
    }
    if (best) {
      $('minimum-value').textContent = number(best.budget,0) + (mode==='wave'?' moder':' modpar');
      $('minimum-detail').innerHTML = mode==='wave' ? number(best.raw.amplitude_scalars,0) + ' reella amplitudvärden.' : esc(best.name) + '<br>' + number(best.raw.storage.independentRealVorticityCoefficients,0) + ' reella virvelvärden + 2 medelhastigheter + värme.';
      $('payload-value').textContent = bytes(best.payload);
      $('payload-detail').innerHTML = '<strong>' + percent(best.payload/baseline) + '</strong> av ' + (mode==='wave'?'fulla komplexa amplituder':'tvåkomponents hastighetsnät') + ' (' + bytes(baseline) + ').' + (best.payload > baseline ? '<br>Index/bas gör detta större än baslinjen.' : '');
      const limiting = largest(best,keys);
      $('limit-value').textContent = percent(limiting.value);
      $('limit-detail').textContent = metrics[mode].find(m => m.key===limiting.key).label + '. ' + selectedRequirements().label + ': godkänd vid ' + percent(tolerance) + '.';
    } else {
      $('minimum-value').textContent = 'Ingen klarar';
      $('minimum-detail').textContent = 'Ingen provad representation i detta urval klarar alla valda krav.';
      $('payload-value').textContent = '—';
      $('payload-detail').textContent = 'Full baslinje: ' + bytes(baseline) + '.';
      $('limit-value').textContent = 'Ingen godkänd';
      $('limit-detail').textContent = 'Öka felgränsen eller jämför en annan basfamilj.';
    }
    setOptions($('budget'), rows.map(row => ({value:row.id,label:row.name+' · '+bytes(row.payload)})), (best || rows[rows.length-1]).id);
    drawChart();
    drawTable();
    inspect();
    referenceNote();
  }
  function drawChart() {
    const {rows,keys,tolerance,best} = view;
    const sorted = rows.slice().sort((a,b)=>a.budget-b.budget || a.payload-b.payload);
    const width=700, height=355, left=66, right=22, top=24, bottom=57;
    const floor=1e-8;
    const xmin=Math.log2(Math.max(1,Math.min(...rows.map(r=>r.budget))));
    const xmax=Math.max(xmin+1,Math.log2(Math.max(...rows.map(r=>r.budget))));
    const ymax=Math.max(0,Math.ceil(Math.log10(Math.max(...rows.flatMap(row=>metrics[mode].map(m=>Number.isFinite(row.metrics[m.key])?row.metrics[m.key]:0)),tolerance))));
    const ymin=Math.log10(floor);
    const x=budget=>left+(Math.log2(Math.max(1,budget))-xmin)/(xmax-xmin)*(width-left-right);
    const y=value=>top+(ymax-Math.log10(Math.max(floor,value)))/(ymax-ymin)*(height-top-bottom);
    let svg='<svg viewBox="0 0 '+width+' '+height+'" role="img" aria-labelledby="chart-svg-title chart-svg-desc"><title id="chart-svg-title">Fel mot antal behållna moder</title><desc id="chart-svg-desc">Logaritmisk graf för de provade budgetarna. Exakta fel finns i budgetväljaren och tabellen nedan.</desc>';
    svg+='<rect x="'+left+'" y="'+y(tolerance)+'" width="'+(width-left-right)+'" height="'+(height-bottom-y(tolerance))+'" fill="#183a32" opacity=".55"/>';
    for(let exponent=ymin;exponent<=ymax;exponent+=2){
      const value=10**exponent, py=y(value);
      svg+='<line x1="'+left+'" y1="'+py+'" x2="'+(width-right)+'" y2="'+py+'" stroke="#2b3a49"/><text x="'+(left-9)+'" y="'+(py+4)+'" text-anchor="end" fill="#a0b0c1" font-size="10">'+esc(percent(value))+'</text>';
    }
    const xstep=Math.max(1,Math.ceil((xmax-xmin)/6));
    for(let exponent=Math.ceil(xmin);exponent<=xmax;exponent+=xstep){const px=x(2**exponent);svg+='<line x1="'+px+'" y1="'+top+'" x2="'+px+'" y2="'+(height-bottom)+'" stroke="#233341"/><text x="'+px+'" y="'+(height-bottom+22)+'" text-anchor="middle" fill="#a0b0c1" font-size="10">'+number(2**exponent,0)+'</text>';}
    svg+='<line x1="'+left+'" y1="'+y(tolerance)+'" x2="'+(width-right)+'" y2="'+y(tolerance)+'" stroke="#65bea7" stroke-dasharray="5 5"/><text x="'+(width-right-4)+'" y="'+(y(tolerance)-7)+'" text-anchor="end" fill="#8acfb9" font-size="10">Gräns '+esc(percent(tolerance))+'</text>';
    metrics[mode].forEach((metric,i)=>{
      const valid=sorted.filter(row=>Number.isFinite(row.metrics[metric.key]));
      const points=valid.map(row=>x(row.budget)+','+y(row.metrics[metric.key])).join(' ');
      svg+='<polyline points="'+points+'" fill="none" stroke="'+colors[i]+'" stroke-width="1.7" '+(keys.includes(metric.key)?'':'stroke-dasharray="4 5" opacity=".5"')+'/>';
      valid.forEach(row=>{svg+='<circle cx="'+x(row.budget)+'" cy="'+y(row.metrics[metric.key])+'" r="2.5" fill="'+colors[i]+'" opacity="'+(keys.includes(metric.key)?'.9':'.4')+'"><title>'+esc(row.name+'; '+metric.label+': '+percent(row.metrics[metric.key]))+'</title></circle>';});
    });
    if(best)svg+='<line x1="'+x(best.budget)+'" y1="'+top+'" x2="'+x(best.budget)+'" y2="'+(height-bottom)+'" stroke="#dae8e1" stroke-width="1" stroke-dasharray="2 6" opacity=".65"/>';
    svg+='<text x="'+left+'" y="12" fill="#a0b0c1" font-size="10">Relativt fel</text><text x="'+((left+width-right)/2)+'" y="'+(height-10)+'" text-anchor="middle" fill="#a0b0c1" font-size="11">'+(mode==='wave'?'Behållna komplexa sinusmoder':'Oberoende komplexa Fourierkoefficienter (modpar)')+'</text></svg>';
    $('chart').innerHTML=svg;
    $('legend').innerHTML=metrics[mode].map((metric,i)=>'<span class="'+(keys.includes(metric.key)?'':'excluded')+'"><i style="background:'+colors[i]+'"></i>'+esc(metric.label)+'</span>').join('');
  }
  function inspect() {
    const row=view.rows.find(r=>r.id===$('budget').value);
    const ok=passes(row,view.keys,view.tolerance);
    $('budget-status').className='status'+(ok?'':' fail');
    $('budget-status').textContent=(ok?'Klarar':'Klarar inte')+' dina '+view.keys.length+' valda krav vid '+percent(view.tolerance)+'.'+(view.best && row.id===view.best.id?' Minsta provade godkända payload.':'');
    $('metrics').innerHTML=metrics[mode].map(metric=>{
      const active=view.keys.includes(metric.key),value=row.metrics[metric.key];
      return '<div class="metric-row '+(active?'':'excluded')+'"><span class="name">'+esc(metric.label)+'</span><span class="result '+(active && (!Number.isFinite(value)||value>view.tolerance)?'fail':'')+'">'+esc(percent(value))+'</span><small>'+esc(metric.detail)+(active?' · ingår i kravet':' · visas, bedöms inte')+'</small></div>';
    }).join('');
    if(mode==='wave'){
      const r=row.raw;
      $('inspection-bytes').innerHTML='<strong>'+bytes(r.value_bytes)+'</strong> koefficienter + <strong>'+bytes(r.index_bytes)+'</strong> UInt32-index = <strong>'+bytes(row.payload)+'</strong>.<br>Fulla amplituder: '+bytes(view.baseline)+'. Geometri, förlusthistorik och täta arbetsarrayer ingår inte i denna jämförelse.';
      $('extra-metrics').innerHTML=view.snapshot.aggregate ? '<strong>Max över flera ögonblicksbilder</strong><p>De största felen behöver inte inträffa vid samma tid. Modlistan får ändras för varje bild. Lagringen avser en bild åt gången; hela tidsserien lagras inte i denna budget.</p><p>Välj en enskild tid för globalfasjusterat vågfel, villkorad täthets-TV och sannolikhetsmassor.</p>' : '<strong>Ytterligare diagnostik, inte egna krav</strong><p>Globalfasjusterat vågfel: '+percent(row.metrics.wave_phase_aligned_relative_l2)+'<br>Villkorad täthets-TV: '+percent(row.metrics.density_conditional_tv)+'<br>Referensens kvarvarande sannolikhet: '+percent(row.metrics.reference_mass)+'<br>Avkodad kvarvarande sannolikhet: '+percent(row.metrics.candidate_mass)+'</p>';
    }else{
      const s=row.raw.storage,projection=row.raw.maximumSnapshotProjectionErrors;
      $('inspection-bytes').innerHTML='<strong>'+bytes(s.packedEvolvingStateBytes)+'</strong> tillstånd + <strong>'+bytes(s.basisMetadataBytes)+'</strong> basmetadata = <strong>'+bytes(row.payload)+'</strong>.<br>Tillståndet innehåller '+number(s.independentRealVorticityCoefficients,0)+' reella virvelvärden, två medelhastigheter och värmeintegralen.<br>Alternativ baslinje, reellt virvelfält + medelhastighet: '+bytes(s.realVorticityGridPlusMeanArrayBytes)+' (utan värmeintegralens 8 byte).';
      $('extra-metrics').innerHTML='<strong>Om samma bas kodar referensens ögonblicksbilder</strong><p>Hastighet: '+percent(projection.velocityRelativeL2)+'<br>Energi: '+percent(projection.fluctuationEnergyRelative)+'<br>Dissipation: '+percent(projection.dissipationRateRelative)+'</p><p>Max över samma observationstider. Dessa projektioner får se referensen och förutsäger inte framtiden. Ingen värmegräns testas här.</p><p>Egen energi–värmebalans, max relativ rest: '+percent(row.raw.maximumOwnEnergyLedgerResidualRelative)+'. En intern balans bevisar inte rätt flöde.</p>';
    }
    document.querySelectorAll('#table-body tr').forEach(tr=>tr.classList.toggle('selected',tr.dataset.row===row.id));
  }
  function drawTable() {
    $('table-head').innerHTML='<tr><th>'+(mode==='wave'?'Komplexa moder':'Bas / modpar')+'</th><th>Payload</th>'+metrics[mode].map(m=>'<th>'+esc(m.label)+'</th>').join('')+'<th>Valda krav</th></tr>';
    $('table-body').innerHTML=view.rows.map(row=>'<tr data-row="'+esc(row.id)+'"><td><button type="button" data-budget="'+esc(row.id)+'">'+esc(row.shortName)+(mode==='flow'?' / '+number(row.budget,0):'')+'</button></td><td>'+bytes(row.payload)+'</td>'+metrics[mode].map(m=>'<td>'+esc(percent(row.metrics[m.key]))+'</td>').join('')+'<td class="'+(passes(row,view.keys,view.tolerance)?'pass':'fail')+'">'+(passes(row,view.keys,view.tolerance)?'Godkänd':'Överskrider')+'</td></tr>').join('');
    $('table-note').textContent='Klicka på en budget för detaljer. Tabellen är ordnad efter kodad payload, inklusive index eller basmetadata. Inga värden avrundas före jämförelsen med felgränsen.';
    document.querySelectorAll('[data-budget]').forEach(button=>button.addEventListener('click',()=>{$('budget').value=button.dataset.budget;inspect();}));
  }
  function referenceNote() {
    if(mode==='wave'){
      const d=view.snapshot.aggregate ? Object.fromEntries(['wave_relative_l2','current_relative_l2','kinetic_energy_relative_error'].map(key=>[key,Math.max(...view.item.snapshots.map(s=>s.half_timestep_reference_difference[key]))])) : view.snapshot.half_timestep_reference_difference;
      $('reference-note').innerHTML='<strong>Referensens noggrannhet är en separat fråga.</strong> Tidssteg '+number(data.wave.parameters.dt,4)+' jämförs med halva steget, på samma rumsliga gitter. '+(view.snapshot.aggregate?'Som mest över mättiderna':'Vid denna tid')+' skiljer sig vågen med '+percent(d.wave_relative_l2)+', strömmen med '+percent(d.current_relative_l2)+', och energin med '+percent(d.kinetic_energy_relative_error)+'. Kodningskravet avser angiven referens, inte ett bevisat fel mot kontinuumfysik.';
    }else{
      const v=view.item.validation;
      $('reference-note').innerHTML='<strong>Kontroller av flödesreferensen.</strong> Halverat tidssteg ger max hastighetsskillnad '+percent(v.timeStepRefinement.velocityRelativeL2)+'. Utökning från '+data.flow.parameters.grid+'² till '+data.flow.parameters.refinedGrid+'² ger '+percent(v.spatialCutoffRefinement.velocityRelativeL2)+'. Energi–värmebalansens maximala relativa rest är '+percent(v.maximumDiagnostics.energyLedgerResidualRelative)+'. Dessa kontroller gäller de valda fallen och observationstiderna.';
    }
  }
  function renderLessons() {
    const p=data.wave.periodic_control;
    $('wave-lesson').textContent='I en separat fri 1D-våg är moderna k = '+p.wavenumbers.join(' och ')+' kända. Den svaga moden har amplituden '+number(p.weak_amplitude,4)+' och bara '+percent(p.discarded_probability)+' av sannolikheten.';
    $('wave-energy').textContent=percent(p.discarded_energy_fraction);
    $('wave-exact').textContent='Båda moderna: '+bytes(p.sparse_two_mode_value_bytes+p.sparse_two_mode_index_bytes)+' inklusive index, mot '+bytes(p.full_amplitude_bytes)+' för hela provfältet. Den kända fria evolutionslagen håller exakt dessa moder slutna.';
    const fine=data.flow.cases.find(c=>c.id==='fine_shear');
    const coarse=fine.candidates.find(c=>c.id==='dominant_initial_support') || fine.candidates.find(c=>c.id==='square_cutoff_1');
    const e=coarse.maximumTrajectoryErrors;
    $('flow-lesson').textContent='Ett periodiskt skjuvflöde har en fin mod med liten hastighetsamplitud men stort vågtal. Om den utelämnas kan hastighet och energi ändå klara 1 %-gränsen.';
    $('flow-dissipation').textContent=percent(e.dissipationRateRelative);
    $('flow-speed').textContent='Hastighetsfel: '+percent(e.velocityRelativeL2)+'. Energifel: '+percent(e.fluctuationEnergyRelative)+'. Gradienterna behöver ett eget kvalitetskrav.';
    const coupled=data.flow.cases.find(c=>c.id==='interacting_modes');
    const initial=coupled.candidates.find(c=>c.id==='initial_support');
    $('closure-lesson').textContent='Två startmoder i flödet påverkar varandra och skapar fler vågtal. Som mest lämnar '+percent(coupled.reference.maximumEnergyOutsideInitialSupportFraction)+' av fluktuationsenergin det ursprungliga modstödet.';
    $('closure-error').textContent=percent(initial.maximumTrajectoryErrors.velocityRelativeL2);
    $('closure-note').textContent='Modellen kan balansera sin egen energi och värme och ändå följa fel utveckling. En liten startbeskrivning garanterar inte en liten framtida representation.';
  }
  document.querySelectorAll('[data-mode]').forEach(button=>button.addEventListener('click',()=>{mode=button.dataset.mode;populateMode();}));
  $('case').addEventListener('change',populateTimes);
  ['time','method','requirements','tolerance'].forEach(id=>$(id).addEventListener('change',render));
  $('budget').addEventListener('change',inspect);
  try {renderLessons();populateMode();} catch(error) {$('error').hidden=false;$('error').textContent='Rapporten kunde inte visas: '+error.message+'. Fullständiga data finns i källänkarna nedan.';throw error;}
})();
</script>
</body>
</html>
'''


def build() -> str:
    result = {}
    for kind in ['wave', 'flow']:
        source = ROOT / f'experiments/results/{kind}-structure-budget.json'
        result[kind] = json.loads(source.read_text())
        if not result[kind].get('cases'):
            raise ValueError(f'No cases in {source}')
    embedded = json.dumps(result, ensure_ascii=False, separators=(',', ':'), allow_nan=False).replace('<', '\\u003c')
    return TEMPLATE.replace('{{DATA}}', embedded)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    target = ROOT / 'docs/structure-budget.html'
    generated = build()
    if args.check:
        if not target.exists() or target.read_text() != generated:
            raise SystemExit('Report is stale. Run python scripts/build-structure-report.py.')
        print('PASS: standalone report matches the current measured JSON and template.')
    else:
        target.write_text(generated)
        print(f'Built {target} ({len(generated.encode())} bytes).')


if __name__ == '__main__':
    main()
