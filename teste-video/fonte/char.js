const {chromium}=require('playwright');const fs=require('fs');
const K='#17131c';
const S=(w=20)=>`stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const hero=`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1900" viewBox="0 0 1200 1900">
<defs><pattern id="p" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="#2f7fd0"/><rect width="36" height="90" fill="#174a92" opacity=".75"/><rect width="90" height="36" fill="#174a92" opacity=".75"/><rect x="60" width="7" height="90" fill="#ffe08a" opacity=".85"/><rect y="60" width="90" height="7" fill="#ffe08a" opacity=".85"/></pattern>
<radialGradient id="h" cx=".42" cy=".4" r=".7"><stop offset=".6" stop-color="#fffaf0"/><stop offset="1" stop-color="#ecd9cc"/></radialGradient>
<linearGradient id="hat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8cf62"/><stop offset="1" stop-color="#d99a2e"/></linearGradient>
<clipPath id="b"><path d="M430 800Q600 720 770 800Q830 1010 780 1200Q740 1330 600 1330Q460 1330 420 1200Q370 1010 430 800Z"/></clipPath></defs>
<g fill="none" ${S(34)}><path d="M530 1290Q500 1500 535 1790L450 1810"/><path d="M670 1290Q740 1480 690 1780L785 1812"/></g>
<g fill="none"><path d="M440 880Q250 900 205 690Q190 600 165 520" ${S(66)}/><path d="M440 880Q250 900 205 690" stroke="#2f7fd0" stroke-width="36" stroke-linecap="round"/><path d="M203 680Q190 600 165 520" ${S(34)}/></g>
<g ${S(20)}><path d="M165 520L95 455M165 520L140 415M165 520L205 425M165 520L240 480" stroke-width="27"/></g>
<g clip-path="url(#b)"><rect x="350" y="700" width="500" height="700" fill="url(#p)"/><path d="M350 1080H850V1400H350Z" fill="#7a4a2b"/><rect x="455" y="780" width="46" height="330" fill="#7a4a2b" ${S(9)}/><rect x="700" y="780" width="46" height="330" fill="#7a4a2b" ${S(9)}/><path d="M350 1080H850" ${S(12)}/><rect x="520" y="1125" width="165" height="115" rx="14" fill="#c9423a" ${S(10)}/><path d="M536 1141H669V1224H536Z" fill="none" stroke="#ffe08a" stroke-width="5" stroke-dasharray="14 10"/><circle cx="478" cy="1090" r="17" fill="#ffd34d" ${S(8)}/><circle cx="723" cy="1090" r="17" fill="#ffd34d" ${S(8)}/><path d="M740 740Q830 1000 760 1340H860V700Z" fill="#120a30" opacity=".22"/></g>
<path d="M430 800Q600 720 770 800Q830 1010 780 1200Q740 1330 600 1330Q460 1330 420 1200Q370 1010 430 800Z" fill="none" ${S(24)}/>
<path d="M410 775Q600 900 790 775L760 850Q690 880 640 885L690 1000L600 945L520 1010L560 885Q470 875 435 850Z" fill="#e8382f" ${S(18)}/><g fill="#fff"><circle cx="500" cy="845" r="9"/><circle cx="580" cy="865" r="9"/><circle cx="680" cy="855" r="9"/><circle cx="640" cy="935" r="8"/><circle cx="555" cy="955" r="8"/></g>
<path d="M330 500Q300 780 600 795Q900 780 870 500Q860 270 600 265Q340 270 330 500Z" fill="url(#h)" ${S(26)}/>
<g fill="#171018"><path d="M335 450Q300 560 345 610L375 560L385 600L400 430Z"/><path d="M865 450Q900 560 855 610L825 560L815 600L800 430Z"/></g>
<g fill="#ff9d86" opacity=".6"><ellipse cx="420" cy="620" rx="42" ry="26"/><ellipse cx="780" cy="620" rx="42" ry="26"/></g>
<g fill="#b8674a"><circle cx="405" cy="612" r="6"/><circle cx="430" cy="628" r="6"/><circle cx="765" cy="612" r="6"/><circle cx="792" cy="628" r="6"/></g>
<g fill="#fff" ${S(13)}><ellipse cx="505" cy="515" rx="76" ry="86"/><ellipse cx="695" cy="515" rx="70" ry="80"/></g><g fill="${K}"><circle cx="520" cy="522" r="20"/><circle cx="684" cy="522" r="20"/></g>
<g fill="none" ${S(20)}><path d="M428 446Q480 408 545 424"/><path d="M655 424Q720 408 772 446"/><path d="M588 570Q606 592 622 570" stroke-width="12"/></g>
<path d="M480 645Q600 612 722 645Q720 765 600 768Q485 765 480 645Z" fill="#5b1220" ${S(16)}/><path d="M515 736Q600 680 690 734Q650 762 600 762Q550 762 515 736Z" fill="#f0707e"/><path d="M512 643Q600 622 692 643L688 672H616V640H590V672H516Z" fill="#fff" ${S(6)}/>
<path d="M190 375Q340 300 600 300Q860 300 1010 375Q960 435 840 420Q600 375 350 422Q235 440 190 375Z" fill="url(#hat)" ${S(22)}/>
<path d="M395 330Q400 90 520 75Q600 115 690 72Q800 90 805 330Q600 280 395 330Z" fill="url(#hat)" ${S(22)}/><path d="M394 325Q398 265 402 240Q600 195 799 240Q804 280 805 328Q600 280 394 325Z" fill="#d8322c" ${S(14)}/>
<g fill="none" stroke="#a86e1c" stroke-width="7" stroke-linecap="round"><path d="M455 200Q520 170 580 175M470 150Q520 130 565 140M640 165Q700 150 750 190M260 372Q350 345 420 345M780 345Q880 350 945 378M520 350Q600 340 690 350"/></g>
<g ${S(9)}><path d="M196 372L150 350M200 392L160 405M1004 372L1050 345M1000 394L1045 410M560 80L548 40M640 90L662 48"/></g>
<g fill="none"><path d="M760 880Q890 930 958 1025" ${S(66)}/><path d="M760 880Q890 930 945 1008" stroke="#2f7fd0" stroke-width="36" stroke-linecap="round"/></g>
<g transform="translate(975 890) rotate(14)"><path d="M-52 60Q-60 -160 0 -190Q60 -160 52 60Z" fill="#ffcf3a" ${S(18)}/><g stroke="#d98d12" stroke-width="6" fill="none"><path d="M-22 -150V60M4 -175V60M30 -150V60M-46 -110H46M-50 -70H50M-52 -30H52M-52 10H52"/></g><path d="M-5 160Q-110 90 -72 -40Q-20 20 0 80Q25 20 76 -40Q105 100 -5 160Z" fill="#5dae3a" ${S(18)}/></g>
<circle cx="962" cy="1030" r="38" fill="${K}"/>
<g fill="#8fdcff" ${S(8)}><path d="M285 300Q250 250 262 215Q305 240 285 300Z"/><path d="M930 300Q965 250 950 205Q905 245 930 300Z"/></g></svg>`;
const ext=(shirt,hair,kind)=>`<svg xmlns="http://www.w3.org/2000/svg" width="700" height="1100" viewBox="0 0 700 1100"><g fill="none" ${S(26)}><path d="M310 780Q250 900 190 1010L140 990"/><path d="M400 780Q470 880 440 1040L500 1050"/><path d="M250 540Q120 500 110 330"/><path d="M450 540Q590 500 600 320"/></g>
<path d="M250 500Q350 440 450 500Q490 640 460 760Q350 850 240 760Q210 640 250 500Z" fill="${shirt}" ${S(20)}/>${kind?`<path d="M235 700Q350 640 465 700L540 880Q350 940 160 880Z" fill="${shirt}" ${S(20)}/><path d="M185 830Q350 880 515 830" fill="none" stroke="#ffe08a" stroke-width="18"/>`:''}
<circle cx="350" cy="310" r="170" fill="#fffaf0" ${S(20)}/><path d="M180 300Q170 120 350 120Q530 120 520 300Q440 210 350 215Q250 215 180 300Z" fill="${hair}" ${S(16)}/>${kind?`<g fill="${hair}" ${S(14)}><ellipse cx="160" cy="340" rx="32" ry="75"/><ellipse cx="540" cy="340" rx="32" ry="75"/></g>`:`<path d="M120 200Q350 130 580 200Q560 240 350 215Q150 240 120 200Z" fill="#e7b045" ${S(14)}/><path d="M225 180Q230 60 350 60Q470 60 475 180Q350 150 225 180Z" fill="#e7b045" ${S(14)}/>`}
<g fill="#fff" ${S(9)}><circle cx="290" cy="310" r="40"/><circle cx="412" cy="310" r="40"/></g><circle cx="294" cy="312" r="11"/><circle cx="408" cy="312" r="11"/><ellipse cx="350" cy="405" rx="42" ry="38" fill="#5b1220" ${S(10)}/></svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [n,s,w,h] of [['hero',hero,1200,1900],['e1',ext('#d84b8a','#4a2a1a',1),700,1100],['e2',ext('#3fa86a','#221a22',0),700,1100],['e3',ext('#f0a02c','#221a22',1),700,1100],['e4',ext('#7a56c9','#5a3018',0),700,1100]]){await p.setViewportSize({width:w,height:h});await p.setContent('<style>*{margin:0}svg{display:block}</style>'+s);await p.screenshot({path:n+'.png',omitBackground:true})}
await b.close()})()
