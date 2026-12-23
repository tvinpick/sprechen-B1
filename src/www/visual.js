const icons={
 home:'M3 10l9-7 9 7v9a2 2 0 0 1-2 2h-4v-7H9v7H5a2 2 0 0 1-2-2z',
 study:'M2 5c4-1 7 0 10 2 3-2 6-3 10-2v14c-4-1-7 0-10 2-3-2-6-3-10-2zM12 7v14',
 exam:'M8 5H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2M9 3h6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM8 14l3 3 5-6',
 stat:'M4 20v-6a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v6zM11 20V9a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v11zM18 20V4a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v16z',
 mic:'M9 5a3 3 0 0 1 6 0v7a3 3 0 0 1-6 0zM5 10v2a7 7 0 0 0 14 0v-2m-7 9v3m-3 0h6',
 next:'M5 12h14m-6-6 6 6-6 6',back:'M19 12H5m6-6-6 6 6 6',go:'M9 6l6 6-6 6',down:'M6 9l6 6 6-6',x:'M6 6l12 12M6 18 18 6',
 yes:'M4 12l5 5L20 6', clock:'M12 3a9 9 0 1 1-.01 0M12 7v5l3 2',
 tune:'M3 7h3m5 0h10M3 17h10m5 0h3M8.5 4.5a2.5 2.5 0 1 1-.01 0M15.5 14.5a2.5 2.5 0 1 1-.01 0',
 sound:'M3 9h4l5-4v14l-5-4H3zM16 8a6 6 0 0 1 0 8M19 5a10 10 0 0 1 0 14',
 loop:'M3 10a9 9 0 1 1 2 8M3 4v6h6M12 8v5l3 2',
 bulb:'M9 18c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9zM10 21h4M12 18v-6l-2-2m2 2 2-2',
 chat:'M21 11a8 8 0 0 1-8 8h-3l-6 3 1-5a8 8 0 0 1-2-6 8 8 0 0 1 8-8h2a8 8 0 0 1 8 8zM8 9h8m-8 4h5',
 ring:'M12 2a10 10 0 1 1-.01 0M12 8a4 4 0 1 1-.01 0M5 5l4 4m6 6 4 4m0-14-4 4m-6 6-4 4',
 write:'M4 16 16 4q2-2 4 0t0 4L8 20l-5 1zM14 6l4 4M12 21h9',
 play:'M7 4v16l13-8z', stop:'M6 6h12v12H6z', random:'M3 6h2c6 0 8 12 14 12h2m-3-3 3 3-3 3M3 18h2q2 0 5-4m4-5q3-3 5-3h2m-3-3 3 3-3 3',
 photo:'M3 5h18v14H3zM3 17l6-6 5 5 3-3 4 4M15 9h.1',
 person:'M12 3a4 4 0 1 1-.01 0M4 21q0-6 8-6t8 6',
 train:'M6 17V6q0-3 3-3h6q3 0 3 3v11q0 1-2 1H8q-2 0-2-1zM6 11h12M9 15h.2M15 15h.2M9 18l-3 3m9-3 3 3',
 flag:'M5 22V4c6-4 8 4 15 0v11c-7 4-9-4-15 0',
 sun:'M12 7a5 5 0 1 1-.01 0M12 2v1m0 18v1M2 12h1m18 0h1M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
 flash:'M13 2 4 14h7l-1 8 10-13h-7z', info:'M12 2a10 10 0 1 1-.01 0M12 11v5m0-9h.01',
 lang:'M3 5h12M9 3v2M5 8q2 5 7 7M13 5Q11 14 3 17m10 4 4-11 4 11m-6.5-4h5',
 eye:'M2 12q10-15 20 0-10 15-20 0M12 9a3 3 0 1 1-.01 0',
 zoom:'M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6',
 star:'m12 3 3 6 6 1-4.5 4.5 1 6.5-5.5-3-5.5 3 1-6.5L3 10l6-1z'
};
function ic(n,s=22){return '<svg aria-hidden="true" class="i" width="'+s+'" height="'+s+'" viewBox="0 0 24 24" fill="'+(['play','stop'].includes(n)?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="'+icons[n]+'"/></svg>'}
const logo='<svg width="35" height="35" viewBox="0 0 36 36"><path fill="#123d3b" d="M1 15Q1 3 13 3H21Q33 3 33 15V17Q33 28 21 28H14L6 34V26Q1 24 1 17Z"/><path d="M9 14v4m5-9v13m5-11v9m5-6v3" stroke="#baf4c9" stroke-width="2.6" stroke-linecap="round"/><circle cx="30" cy="5.5" r="4.3" fill="#ff814b"/></svg>';
function avatar(who=0){
return '<svg class="avatar" width="46" height="46" viewBox="0 0 60 60"><circle cx="30" cy="30" r="30" fill="'+(who?'#D7EAF7':'#FFE3BB')+'"/><path fill="'+(who?'#4D8292':'#167666')+'" d="M7 60Q10 43 30 43T53 60"/><path fill="#DF8858" d="M24 37v8q6 8 12 0v-8"/><path fill="#F4AC7B" d="M17 25q-5-5-5 1t6 7Q22 45 30 44q10 0 13-12 6-5 4-8t-5 0Q41 7 28 10 17 10 17 25"/><path fill="#273737" d="M17 31Q4 7 24 8c5-7 18 0 19 3s6 9 0 17l-2-8q-4 0-8-4-7 6-14 5Z"/><path fill="none" stroke="#492F2B" stroke-width="1.6" stroke-linecap="round" d="M24 26v1m12-1v1m-15-5 5-1m8 0 5 1m-13 12q4 4 8 0"/><path fill="none" stroke="#BB7044" stroke-linecap="round" d="M30 27l-1 4h2"/>'+(who?'<g fill="none" stroke="#11322E" stroke-width="1.6"><circle cx="23" cy="27" r="5"/><circle cx="37" cy="27" r="5"/><path d="M28 27h4"/></g>':'')+'</svg>'
}
const landscape=()=>{
let houses='',trees='',city='';
for(let i=0;i<20;i++){let x=i*33-10,y=253-(i*17)%40;
 houses+='<g transform="translate('+x+' '+y+')"><rect width="34" height="55" fill="'+['#FFE1A8','#FAF5D6','#F2B678','#FFF0C1'][i%4]+'"/><path fill="'+['#BB543A','#DD6633','#C45431'][i%3]+'" d="M-3 1 6-16H29L38 1"/><path fill="#444C4B" d="M5 6h5v9H5zm10 0h5v9h-5zm10 0h5v9h-5zM5 23h5v9H5zm10 0h5v9h-5zm10 0h5v9h-5z"/></g>';
}
for(let i=0;i<27;i++)trees+='<circle cx="'+(i*25)+'" cy="'+(267+(i*29)%17)+'" r="'+(12+(i*5)%13)+'" fill="'+['#247C67','#276C52','#468E60','#91AE5A'][i%4]+'"/>';
for(let j of [[432,154,1],[522,145,1.08],[561,158,.95],[467,164,.9]])city+='<g transform="translate('+j[0]+' '+j[1]+') scale('+j[2]+')"><rect x="-14" width="28" height="85" fill="#FFF2CE"/><path fill="#F5B977" d="M2 0h12v85H2z"/><path fill="#174E50" d="M-17 1Q-6-12-3-38L0-56 4-38Q6-13 17 1Z"/><path fill="#143F42" d="M0-56 4-38Q6-13 17 1H3Z"/><path stroke="#86593E" stroke-width="2" d="M0-62V-48m-4-10h8"/><path fill="#695D52" d="M-9 10q3-7 6 0v11h-6zm14 0q3-7 5 0v11H5z"/><path fill="#E49361" d="M-16 27h32v3h-32zM-16 49h32v3h-32z"/></g>';
return `<svg class="view" aria-hidden="true" viewBox="0 0 660 375" preserveAspectRatio="xMaxYMax slice"><defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#BBE6E0"/><stop offset=".69" stop-color="#FFF1C7"/></linearGradient>
<linearGradient id="field" x2="0" y2="1"><stop stop-color="#88BB71"/><stop offset="1" stop-color="#183F40"/></linearGradient>
<g id="wagon"><path fill="#F7F1DB" d="M0 0h111v48H0Z"/><path fill="#213D42" d="M3 8h105v22H3z"/><path stroke="#537877" stroke-width="4" d="M9 9v20m25-20v20m25-20v20m25-20v20"/><path stroke="#E95735" stroke-width="6" d="M0 37h111"/><path stroke="#33524A" stroke-width="5" d="M3 50h103"/></g>
</defs><rect width="660" height="375" fill="url(#sky)"/>
<circle cx="534" cy="94" r="65" fill="#FFDC83"/><circle cx="534" cy="94" r="55" fill="#FFC451"/>
<path fill="#FFFCED" opacity=".8" d="M340 111q17-15 42-11 19-33 62-4 30-2 42 15ZM555 72q17-19 48-15 19-27 53-10l20 25z"/>
<path fill="none" stroke="#245956" stroke-width="3" stroke-linecap="round" d="M365 52q9-2 15 6 2-10 12-12M410 69q7 0 10 5 3-7 10-9m-80 20q4-2 8 3 2-7 6-7"/>
<path fill="#8CC6AC" d="M0 236Q149 210 216 218C325 217 361 145 510 196Q566 192 660 141V322H0"/>
<path fill="#64AA89" d="M0 231Q110 208 193 233C300 259 332 163 474 201Q550 225 660 174V334H0"/>
<path fill="#296A5E" d="M0 252Q201 211 300 244Q510 180 660 215V348H0"/>
<path fill="#DB703E" d="M400 204l50-47h90l48 46z"/><path fill="#FEE4A4" d="M414 201h176v54H414Z"/>${city}
<path fill="#FFCD83" d="M474 241v-49l22-27 22 27v45"/><path fill="none" stroke="#AD5532" stroke-width="5" d="M470 194l26-32 26 32"/><circle fill="#575549" cx="496" cy="192" r="6"/>${houses}${trees}
<path fill="url(#field)" d="M0 255q128-22 250 29 141 37 410-21V375H0Z"/>
<g transform="translate(0 319) rotate(-4)"><path stroke="#103936" stroke-width="14" d="M-20 20H740"/><path stroke="#DBB67D" stroke-width="3" d="M-20 16H740"/>
<g transform="translate(270 -38)"><use href="#wagon"/><use href="#wagon" x="115"/><use href="#wagon" x="230"/>
<path fill="#FAF2D8" d="M-12 0H-89Q-112 0-136 27L-151 39Q-162 49-126 49H-5V0Z"/>
<path fill="#24494F" d="M-128 22q25-19 39-19h16l-12 19h-43M-66 8h52v19h-64Z"/>
<path fill="#F25B35" d="M-148 36h143v6h-151Z"/><path fill="#EFA33E" d="M-139 28h19v4h-23Z"/><path fill="#142F32" d="M-128 49H-5v5h-105Z"/>
</g></g><path fill="#1B5A46" d="M0 346q66-45 188 3 54 27 188-6 162-37 284 2v55H0Z"/>
<path fill="#113F3D" d="M0 297q31-56 60 5 31-4 27 34 31-19 62 20 52-13 88 20h423V198q-25-49-33 41-29 12-13 58-62-8-46 36-26-29-65 3-56-15-139 26-86 7-124 14H0Z"/>
<g fill="#FFB440"><circle cx="72" cy="352" r="5"/><circle cx="49" cy="340" r="4"/><circle cx="98" cy="361" r="4"/><circle cx="558" cy="354" r="4"/><circle cx="581" cy="342" r="5"/><circle cx="615" cy="335" r="4"/></g></svg>`};

