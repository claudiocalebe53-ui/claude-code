const {chromium}=require('playwright');const O='#18110f';
const two=(d,w,c)=>`<path d="${d}" fill="none" stroke="${O}" stroke-width="${w+14}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const s=`stroke="${O}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"`;
const hand=(x,y,r,k,m)=>{const f=['M-20 -8L-44 -34','M-9 -20L-20 -58','M7 -22L10 -62','M20 -12L38 -48'];return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${m?-1:1} 1)">`+f.map(d=>`<path d="${d}" stroke="${O}" stroke-width="30" stroke-linecap="round"/>`).join('')+`<circle r="35" fill="${O}"/>`+f.map(d=>`<path d="${d}" stroke="${k}" stroke-width="16" stroke-linecap="round"/>`).join('')+`<circle r="27" fill="${k}"/></g>`};
function P(o){const {skin:k,sh,hair:h,top:t,topS:ts,sl,slS,pants:p,iris='#3f7196'}=o;let g='';
// pernas
const shoe=(x,y,r,f)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${f} 1)"><path d="M-40 -48L38 -48Q50 -20 78 0Q92 18 86 38L-46 38Q-56 0 -40 -48Z" fill="${o.shoe||'#f3ead6'}" ${s}/><path d="M-46 38Q-56 0 -40 -48L-18 -48Q-30 0 -20 38Z" fill="#000" opacity=".28"/><path d="M-46 18H86" stroke="${O}" stroke-width="3" opacity=".6"/></g>`;
const L=o.run?['M372 850Q330 970 335 1040Q290 1090 235 1120','M470 850Q540 950 520 1050L528 1190']:['M365 850L352 1185','M480 850L498 1185'];
const pk=o.dress?k:p;const lw=o.dress?46:88;
g+=o.run?shoe(196,1140,48,-1)+shoe(532,1238,0,1):shoe(345,1238,0,-1)+shoe(502,1238,0,1);
g+=two(L[0],lw,pk)+two(L[1],lw,pk);if(!o.dress)g+=`<path d="${L[1]}" transform="translate(-28 0)" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="28"/>`;
// tranca atras
if(o.braids)g+=[[-1,238],[1,590]].map(([q,x])=>[0,1,2].map(i=>`<ellipse cx="${x+q*(8+i*7)}" cy="${330+i*52}" rx="${32-i*4}" ry="32" fill="${h}" ${s}/>`).join('')+`<path d="M${x+q*22-26} 452L${x+q*22+26} 488V452L${x+q*22-26} 488Z" fill="${o.bow}" ${s}/>`).join('');
// bracos
const A=o.arms==='head'?['M335 555Q190 560 150 440Q150 350 212 262','M500 555Q650 560 690 440Q690 350 618 262']:['M335 555Q210 560 165 450Q140 390 128 330','M500 555Q630 560 675 450Q700 390 712 330'];
const hands=o.arms==='head'?hand(222,246,35,k,0)+hand(608,246,-35,k,1):hand(122,305,-14,k,0)+hand(718,305,14,k,1);
const arms=two(A[0],64,sl)+two(A[1],64,sl)+`<path d="M340 572Q205 582 152 455" fill="none" stroke="${slS}" stroke-width="22" stroke-linecap="round"/><path d="M500 575Q640 580 690 455" fill="none" stroke="${slS}" stroke-width="22" stroke-linecap="round"/>`;
if(o.arms!=='head')g+=arms+hands;else g+=arms;
// tronco
const T=o.dress?'M340 520Q420 555 510 520L530 700Q600 860 625 985Q420 1040 220 985Q250 850 312 700Z':'M340 520Q420 555 510 520L540 610L556 770L545 850Q425 862 304 850L294 770L312 610Z';
g+=`<clipPath id="c"><path d="${T}"/></clipPath><path d="${T}" fill="${t}"/><g clip-path="url(#c)">`;
if(o.plaid)g+=[...Array(9)].map((_,i)=>`<rect x="${290+i*62}" y="500" width="24" height="380" fill="${o.plaid}" opacity=".7"/><rect x="200" y="${520+i*62}" width="450" height="24" fill="${o.plaid}" opacity=".7"/>`).slice(0,6).join('');
if(o.dress)g+=`<rect x="180" y="690" width="480" height="34" fill="${o.bow}"/><path d="M200 850Q420 905 640 850L660 890Q420 945 190 890Z" fill="${o.bow}"/>`+[...Array(7)].map((_,i)=>`<circle cx="${270+i*50}" cy="${775+(i%2)*28}" r="10" fill="#f6ead0"/>`).join('')+`<path d="M200 960Q420 1020 650 960V1050H200Z" fill="#f6ead0"/>`;
g+=`<path d="M200 500H350Q325 720 ${o.dress?270:338} 1050H150Z" fill="${ts}" opacity=".5"/></g><path d="${T}" fill="none" ${s}/>`;
if(!o.dress)g+=`<path d="M424 545V850" ${s} stroke-width="5"/>`+[630,705,775].map(y=>`<circle cx="447" cy="${y}" r="9" fill="#f6ead0" stroke="${O}" stroke-width="5"/>`).join('');
if(o.patch)g+=`<rect x="352" y="735" width="58" height="58" fill="${o.patch}" ${s}/><path d="M361 744h40v40h-40z" fill="none" stroke="#f6ead0" stroke-width="4" stroke-dasharray="8 6"/>`;
// pescoco, gola
g+=`<path d="M388 435V485L370 515Q420 545 478 515L462 485V435Z" fill="${k}" ${s}/><path d="M392 440H458V484H392Z" fill="${sh}"/>`;
g+=o.scarf?`<path d="M335 500Q420 560 515 500L508 540Q470 570 445 572L470 640L424 600L385 645L402 572Q360 562 340 540Z" fill="${o.scarf}" ${s}/>`:`<path d="M345 490Q420 535 505 490Q525 515 505 535Q420 580 345 535Q325 510 345 490Z" fill="${o.collar||sl}" ${s}/>`;
// cabeca
g+=`<g transform="rotate(${o.tilt||0} 415 440)">`;
g+=`<ellipse cx="258" cy="335" rx="36" ry="52" fill="${k}" ${s}/><ellipse cx="572" cy="335" rx="36" ry="52" fill="${k}" ${s}/><path d="M244 300Q262 310 264 350L275 300Z M586 300Q568 310 566 350L555 300Z" fill="${sh}"/>`;
g+=`<path d="M262 290Q258 130 415 130Q572 130 568 290Q560 448 415 450Q270 448 262 290Z" fill="${sh}" ${s}/><path d="M266 290Q262 134 415 134Q568 134 564 290Q552 432 415 438Q278 432 266 290Z" fill="${k}"/>`;
g+=o.gray?`<path d="M232 305Q222 170 285 110L300 190Q264 230 264 305ZM598 305Q608 170 545 110L530 190Q566 230 566 305Z" fill="${h}" ${s}/>`:o.braids?`<path d="M232 305Q205 45 415 45Q625 45 598 305L566 305Q560 215 500 165Q440 195 415 140Q390 195 330 165Q270 215 264 305Z" fill="${h}" ${s}/><path d="M415 48V138" stroke="${O}" stroke-width="5" opacity=".6"/>`:o.curly?`<path d="M236 310Q190 280 215 235Q180 185 230 155Q220 95 285 95Q305 40 365 58Q415 15 465 58Q525 40 545 95Q610 95 600 155Q650 185 615 235Q640 280 594 310L566 300Q565 220 530 175Q500 195 480 168Q450 195 415 168Q380 195 350 168Q330 195 300 175Q265 220 264 300Z" fill="${h}" ${s}/>`:`<path d="M232 305Q215 45 415 45Q615 45 598 305L566 305Q562 215 525 160L508 174L488 158L468 174L445 158L424 174L400 158L380 174L358 158L338 174L318 158L303 172Q268 220 264 305Z" fill="${h}" ${s}/>`;
// rosto em choque
g+=`<g transform="translate(0 ${o.gray?-4:0})"><path d="M292 214Q335 192 380 208L379 222Q335 208 296 228Z M450 208Q495 192 540 214L536 228Q495 208 451 222Z" fill="${o.brow||h}"/><circle cx="342" cy="288" r="50" fill="#f1e8e3" ${s}/><circle cx="488" cy="288" r="50" fill="#f1e8e3" ${s}/>`+[[352+(o.look||0),0],[478+(o.look||0),0]].map(([x])=>`<circle cx="${x}" cy="289" r="17" fill="${iris}"/><circle cx="${x}" cy="289" r="8" fill="#24130d"/>`).join('')+'</g>';
g+=o.mouth==='o'?`<ellipse cx="415" cy="388" rx="24" ry="31" fill="#5a352f" ${s}/><path d="M396 402Q415 384 434 402Q428 415 415 415Q402 415 396 402Z" fill="#d57d72"/>`:`<path d="M385 362Q415 354 445 362Q462 385 460 412Q415 420 370 412Q368 385 385 362Z" fill="#5a352f" ${s}/><path d="M391 365Q415 358 439 365L444 374H386Z" fill="#f6f0ea"/><path d="M382 408Q415 384 448 408Q415 414 382 408Z" fill="#d57d72"/>`;
if(o.stache)g+=`<path d="M415 340Q375 325 335 366Q380 372 415 356Q450 372 495 366Q455 325 415 340Z" fill="${h}" ${s}/>`;
if(o.hat)g+=`<path d="M165 165Q290 118 415 118Q540 118 665 165Q640 205 565 192Q415 160 265 192Q190 205 165 165Z" fill="#e8b84a" ${s}/><path d="M285 135Q285 5 350 0Q415 22 480 0Q545 5 545 135Q415 108 285 135Z" fill="#e8b84a" ${s}/><path d="M285 135Q283 108 288 88Q415 60 542 88Q547 108 545 135Q415 108 285 135Z" fill="${o.band}" ${s}/><path d="M290 85Q292 10 350 3Q325 40 322 78ZM172 168Q210 150 265 142Q240 170 262 190Q190 203 172 168Z" fill="#8a5a10" opacity=".35"/>`;
if(o.bowHead)g+=`<path d="M470 40L560 5V95ZM470 40L395 -2V88Z" fill="${o.bow}" ${s}/><circle cx="472" cy="44" r="18" fill="${o.bow}" ${s}/>`;
g+='</g>';if(o.arms==='head')g+=hands;
return `<svg xmlns="http://www.w3.org/2000/svg" width="880" height="1360" viewBox="-20 -30 880 1360">${g}</svg>`}
const cr='#f3e4c6',crS='#a79d88';
const L={v1:{skin:'#c98a5c',sh:'#9c6238',hair:'#2a1a16',top:'#2f6f8f',topS:'#173c52',plaid:'#1d4a66',sl:'#2f6f8f',slS:'#1f4d66',pants:'#5b4030',scarf:'#d9a02b',hat:1,band:'#8e2d3a',run:1,look:-8,tilt:-5,patch:'#c8553d',iris:'#5a3a1e',shoe:'#6b4229'},
v2:{skin:'#f0c39c',sh:'#c98e63',hair:'#7a3b1c',top:'#c8497a',topS:'#7f2349',sl:cr,slS:crS,dress:1,braids:1,bow:'#e8b84a',bowHead:1,arms:'head',mouth:'x',tilt:4,iris:'#4c7a4a',shoe:'#7f2349'},
v3:{skin:'#8a5636',sh:'#623a22',hair:'#1d1614',top:'#3d8a5a',topS:'#1f5235',sl:'#3d8a5a',slS:'#2a6340',pants:'#2b2e3e',curly:1,mouth:'o',run:1,look:6,tilt:5,collar:cr,iris:'#4a2c18'},
v4:{skin:'#f0c39c',sh:'#c98e63',hair:'#b9b4ae',top:'#c4662e',topS:'#7c3a14',plaid:'#8f431a',sl:'#c4662e',slS:'#8a4419',pants:'#3a4a63',hat:1,band:'#2f6f8f',gray:1,stache:1,arms:'head',mouth:'x',scarf:'#8e2d3a',shoe:'#6b4229'},
v5:{skin:'#a86b43',sh:'#7a4829',hair:'#1d1614',top:'#e0a030',topS:'#96631a',sl:cr,slS:crS,dress:1,braids:1,bow:'#8e2d3a',run:1,mouth:'o',look:-6,iris:'#4a2c18',shoe:'#8e2d3a'}};
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setViewportSize({width:880,height:1360});
for(const n in L){await p.setContent('<style>*{margin:0}svg{display:block}</style>'+P(L[n]));await p.screenshot({path:n+'.png',omitBackground:true})}await b.close()})()
