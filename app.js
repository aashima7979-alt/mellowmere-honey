"use strict";
{
const root=document.documentElement, $=(s,e=document)=>e.querySelector(s), $$=(s,e=document)=>[...e.querySelectorAll(s)];
const calm=matchMedia("(prefers-reduced-motion: reduce)").matches;
root.classList.add(calm?"calm":"js");
const small=matchMedia("(max-width:820px)");

/* Where each hive layer sits in every frame of the first film: x,y pairs for the five labels */
const TRACK=[[0.5929,0.491,0.5935,0.5906,0.5928,0.6422,0.594,0.7191,0.5853,0.8116],[0.5949,0.4889,0.5956,0.5893,0.5949,0.6413,0.5961,0.7188,0.5873,0.8121],[0.5974,0.4861,0.5981,0.5876,0.5974,0.64,0.5986,0.7183,0.5897,0.8127],[0.6003,0.4827,0.6011,0.5854,0.6003,0.6385,0.6016,0.7177,0.5926,0.8133],[0.6037,0.4788,0.6045,0.5829,0.6037,0.6367,0.605,0.717,0.5959,0.814],[0.6074,0.4743,0.6083,0.58,0.6075,0.6346,0.6088,0.7162,0.5997,0.8148],[0.6116,0.4693,0.6125,0.5768,0.6117,0.6323,0.6131,0.7152,0.6038,0.8157],[0.6162,0.4638,0.6172,0.5732,0.6164,0.6298,0.6177,0.7142,0.6084,0.8167],[0.6212,0.4578,0.6223,0.5694,0.6214,0.627,0.6228,0.7131,0.6134,0.8178],[0.6266,0.4514,0.6277,0.5653,0.6268,0.6241,0.6283,0.7119,0.6187,0.819],[0.6324,0.4446,0.6336,0.5609,0.6327,0.621,0.6341,0.7107,0.6245,0.8203],[0.6386,0.4374,0.6398,0.5564,0.6388,0.6178,0.6403,0.7095,0.6305,0.8218],[0.645,0.43,0.6464,0.5517,0.6453,0.6145,0.6469,0.7083,0.6369,0.8235],[0.6518,0.4224,0.6532,0.547,0.6521,0.6112,0.6537,0.7072,0.6435,0.8253],[0.6589,0.4146,0.6603,0.5422,0.6592,0.6079,0.6607,0.7061,0.6503,0.8273],[0.6661,0.4068,0.6676,0.5375,0.6664,0.6047,0.6679,0.7052,0.6573,0.8295],[0.6736,0.3991,0.675,0.5329,0.6737,0.6016,0.6753,0.7044,0.6643,0.832],[0.681,0.3916,0.6824,0.5286,0.681,0.5988,0.6826,0.7039,0.6713,0.8346],[0.6884,0.3846,0.6897,0.5246,0.6883,0.5963,0.6898,0.7036,0.6781,0.8375],[0.6957,0.3781,0.6968,0.5212,0.6953,0.5942,0.6968,0.7036,0.6846,0.8405],[0.7026,0.3724,0.7035,0.5184,0.702,0.5927,0.7033,0.704,0.6906,0.8437],[0.7091,0.3677,0.7097,0.5163,0.7081,0.5917,0.7094,0.7047,0.6961,0.8471],[0.7149,0.3643,0.7152,0.5152,0.7135,0.5915,0.7147,0.7059,0.7007,0.8504],[0.7199,0.3623,0.7197,0.515,0.718,0.592,0.7191,0.7075,0.7044,0.8537],[0.7238,0.3619,0.7232,0.5161,0.7215,0.5934,0.7224,0.7096,0.7069,0.8569],[0.7264,0.3617,0.7253,0.5171,0.7236,0.5949,0.7243,0.7116,0.7081,0.8596],[0.7284,0.3592,0.7266,0.5169,0.7249,0.5957,0.7254,0.7136,0.7085,0.8621],[0.7297,0.3547,0.7271,0.5154,0.7254,0.5958,0.7258,0.7154,0.708,0.8644],[0.7305,0.3483,0.7268,0.5129,0.7251,0.5953,0.7253,0.7171,0.7069,0.8665],[0.7306,0.3403,0.7259,0.5094,0.7242,0.5942,0.7242,0.7186,0.705,0.8683],[0.7303,0.3309,0.7244,0.5051,0.7227,0.5927,0.7225,0.72,0.7026,0.8698],[0.7294,0.3206,0.7223,0.5001,0.7207,0.5907,0.7203,0.7212,0.6997,0.871],[0.7282,0.3095,0.7198,0.4946,0.7182,0.5884,0.7176,0.7222,0.6964,0.8719],[0.7266,0.2978,0.7169,0.4888,0.7153,0.5859,0.7145,0.723,0.6928,0.8725],[0.7247,0.2859,0.7137,0.4827,0.7121,0.5831,0.7112,0.7236,0.689,0.8728],[0.7226,0.2739,0.7103,0.4765,0.7088,0.5803,0.7076,0.7241,0.6851,0.8728],[0.7203,0.262,0.7068,0.4703,0.7053,0.5774,0.7039,0.7245,0.6811,0.8726],[0.718,0.2503,0.7032,0.4642,0.7017,0.5745,0.7002,0.7247,0.6771,0.8723],[0.7155,0.2391,0.6995,0.4583,0.698,0.5716,0.6964,0.7248,0.6732,0.8717],[0.713,0.2284,0.6959,0.4526,0.6945,0.5688,0.6927,0.7248,0.6693,0.871],[0.7105,0.2184,0.6924,0.4473,0.6909,0.5662,0.6891,0.7247,0.6656,0.8702],[0.708,0.2091,0.689,0.4423,0.6875,0.5637,0.6856,0.7246,0.662,0.8693],[0.7056,0.2006,0.6857,0.4378,0.6843,0.5615,0.6822,0.7245,0.6587,0.8684],[0.7033,0.1929,0.6825,0.4337,0.6812,0.5594,0.679,0.7244,0.6555,0.8675],[0.7011,0.1861,0.6796,0.4302,0.6782,0.5577,0.676,0.7243,0.6525,0.8666],[0.6991,0.1803,0.6768,0.4271,0.6755,0.5562,0.6732,0.7242,0.6497,0.8658],[0.6972,0.1754,0.6743,0.4246,0.673,0.5551,0.6706,0.7242,0.6472,0.865],[0.6954,0.1715,0.672,0.4228,0.6707,0.5543,0.6683,0.7243,0.6449,0.8643],[0.6938,0.1687,0.67,0.4215,0.6687,0.5538,0.6662,0.7245,0.6428,0.8637],[0.6925,0.167,0.6681,0.4209,0.6669,0.5538,0.6644,0.7248,0.641,0.8633],[0.6913,0.1665,0.6666,0.4209,0.6653,0.5541,0.6628,0.7253,0.6394,0.8629],[0.6903,0.1671,0.6653,0.4217,0.664,0.5549,0.6615,0.7258,0.6381,0.8628],[0.6891,0.1706,0.6639,0.4244,0.6627,0.5569,0.6601,0.727,0.6366,0.8629],[0.688,0.1757,0.6626,0.428,0.6614,0.5596,0.6587,0.7284,0.6352,0.8631],[0.6871,0.1802,0.6614,0.4313,0.6602,0.562,0.6575,0.7297,0.6339,0.8635],[0.6863,0.1839,0.6604,0.4341,0.6592,0.5641,0.6565,0.7309,0.6327,0.864],[0.6856,0.1869,0.6594,0.4365,0.6582,0.566,0.6555,0.7321,0.6315,0.8646],[0.685,0.1892,0.6585,0.4384,0.6574,0.5676,0.6546,0.7332,0.6305,0.8652],[0.6844,0.191,0.6577,0.44,0.6566,0.5689,0.6538,0.7342,0.6295,0.8659],[0.684,0.1923,0.657,0.4413,0.6559,0.5701,0.653,0.7352,0.6285,0.8666],[0.6837,0.1931,0.6564,0.4424,0.6553,0.5711,0.6523,0.736,0.6277,0.8673],[0.6834,0.1937,0.6558,0.4432,0.6547,0.5719,0.6517,0.7369,0.6268,0.868],[0.6832,0.1939,0.6553,0.4438,0.6542,0.5726,0.6512,0.7376,0.6261,0.8688],[0.6831,0.1939,0.6548,0.4442,0.6538,0.5732,0.6507,0.7383,0.6254,0.8695],[0.683,0.1937,0.6544,0.4446,0.6534,0.5736,0.6502,0.739,0.6247,0.8702],[0.6829,0.1935,0.6541,0.4449,0.653,0.5741,0.6498,0.7396,0.6241,0.8708],[0.6828,0.1932,0.6537,0.4451,0.6527,0.5745,0.6495,0.7401,0.6236,0.8714],[0.6828,0.1929,0.6534,0.4453,0.6524,0.5748,0.6491,0.7406,0.623,0.872],[0.6827,0.1928,0.6531,0.4455,0.6521,0.5752,0.6488,0.7411,0.6226,0.8725],[0.6827,0.1929,0.6529,0.4458,0.6518,0.5755,0.6485,0.7415,0.6221,0.8729],[0.6826,0.1931,0.6526,0.4462,0.6515,0.5759,0.6482,0.7419,0.6217,0.8732],[0.6824,0.1937,0.6523,0.4468,0.6513,0.5764,0.6479,0.7422,0.6214,0.8733]];
const LAYERS=[["Roof","keeps the rain out"],["Honey box","holds the spare honey"],["Queen’s gate","keeps eggs out of the honey"],["Nursery","where young bees are raised"],["Doorstep","for landing and guarding"]];
/* Horizontal point to keep in view when a tall screen crops the picture: [progress, x] */
const FOCUS={hive:[[0,.52],[.45,.6],[.75,.645],[1,.635]],comb:[[0,.36],[1,.42]],jar:[[0,.68],[1,.70]]};
const at=(k,t)=>{for(let i=1;i<k.length;i++)if(t<=k[i][0]){const[a,b]=[k[i-1],k[i]];return a[1]+(b[1]-a[1])*Math.max(0,(t-a[0])/(b[0]-a[0]))}return k[k.length-1][1]};

/* ---- scroll-driven films ---- */
const films=$$(".film").map(el=>({el,name:el.dataset.film,n:+el.dataset.n,cv:$("canvas",el),imgs:[],t:0,shown:-1,
  caps:$$("[data-at]",el).map(c=>[c,...c.dataset.at.split(",").map(Number)]),tags:$(".tags",el),started:false}));
/* Frames live in media/<film>-a.js (every fourth, so scrubbing works early) and media/<film>-b.js (the rest) */
window.addFrames=(name,list)=>{const f=films.find(f=>f.name===name);
  for(const[i,data]of list){const im=new Image(); im.onload=()=>{f.imgs[i]=im;f.shown=-1;kick()}; im.src="data:image/webp;base64,"+data}};
function load(f){
  if(f.started)return; f.started=true;
  const add=(part,then)=>{const s=document.createElement("script");s.src=`media/${f.name}-${part}.js`;s.onload=then||null;document.head.append(s)};
  add("a",()=>add("b"));
}
function nearest(f,i){for(let d=0;d<f.n;d++){if(f.imgs[i-d])return i-d;if(f.imgs[i+d])return i+d}return -1}
function draw(f){
  const i=nearest(f,Math.round(f.t*(f.n-1))); if(i<0)return;
  const cv=f.cv,dpr=Math.min(devicePixelRatio||1,2),w=cv.clientWidth,h=cv.clientHeight,W=Math.round(w*dpr),H=Math.round(h*dpr);
  if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;f.shown=-1}
  if(f.shown===i)return; f.shown=i;
  const im=f.imgs[i],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),iw=im.naturalWidth*s,ih=im.naturalHeight*s;
  const fx=at(FOCUS[f.name],f.t), x=Math.min(0,Math.max(W-iw,W*(small.matches?.5:fx)-iw*fx)), y=(H-ih)*({jar:.22,hive:.4}[f.name]??.5);
  const c=cv.getContext("2d"); c.imageSmoothingQuality="high"; c.drawImage(im,x,y,iw,ih);
  if(f.name==="hive"&&f.tags&&!small.matches)$$("span",f.tags).forEach((t,k)=>{const p=TRACK[i];t.style.transform=`translate(${(x+p[k*2]*iw)/dpr}px,${(y+p[k*2+1]*ih)/dpr}px)`});
}
function captions(f){
  for(const[c,a,b]of f.caps)c.classList.toggle("on",f.t>=a&&f.t<b);
  if(f.tags)f.tags.classList.toggle("on",f.t>.7);
}
$(".tags").innerHTML=LAYERS.map(l=>`<span>${l[0]}<small>${l[1]}</small></span>`).join("");
let raf=0; const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
const lvl=$("#lvl");
function tick(){
  raf=0; let more=false; const vh=innerHeight;
  for(const f of films){
    const r=f.el.getBoundingClientRect(); if(r.top<vh*2.5&&r.bottom>-vh)load(f);
    if(calm){f.t=1;draw(f);continue}
    if(r.top>vh||r.bottom<0){f.t=r.top>vh?0:1;captions(f);continue}
    const goal=Math.min(1,Math.max(0,-r.top/(r.height-vh))), d=goal-f.t;
    if(Math.abs(d)>.0008){f.t+=d*.16;more=true}else f.t=goal;
    draw(f);captions(f);
  }
  lvl.style.transform=`scaleY(${Math.min(1,scrollY/Math.max(1,root.scrollHeight-vh))})`;
  if(more)kick();
}
addEventListener("scroll",kick,{passive:true}); addEventListener("resize",()=>{films.forEach(f=>f.shown=-1);kick()}); 
films.forEach(captions); load(films[0]); kick();

/* ---- looping clips: fetched and played only when near the screen ---- */
const clipWatch=new IntersectionObserver(es=>{for(const e of es){const v=e.target;if(e.isIntersecting){if(calm)continue;if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}},{rootMargin:"200px"});
$$("video").forEach(v=>clipWatch.observe(v));

/* ---- harvest slider ---- */
const take=$("#take"),cells=$("#cells"),R=54,hex=(x,y)=>"M"+Array.from({length:6},(_,i)=>[x+R*.93*Math.sin(i*Math.PI/3),y+R*.93*Math.cos(i*Math.PI/3)].map(n=>n.toFixed(1)).join(",")).join("L")+"Z";
let html=""; for(let j=0;j<5;j++)for(let i=0;i<6;i++)html+=`<path d="${hex(58+i*R*1.732+(j%2)*R*.866,60+j*R*1.5)}"/>`;
cells.innerHTML=html;
const hx=$$("path",cells);
function share(){
  const k=+take.value,left=30-k; take.style.setProperty("--p",k/30*100+"%"); $("#kg").textContent=k+" kg"; take.setAttribute("aria-valuetext",k+" kilograms for you, "+left+" for the bees");
  hx.forEach((p,i)=>p.setAttribute("fill",i>=left?"#e8638f":i<18?"#d97706":"#f3a71c"));
  $("#tb").textContent=`Bees keep ${left} kg`; $("#ty").textContent=`You take ${k} kg`;
  $("#verdict").textContent=k===0?"All theirs. The family will have a very comfortable winter.":left>=20?"This is how we do it. The family has all it needs, with some to spare for a late spring.":left>=18?"Just enough. One long cold spell and they could run short, so we stop before this.":left>=10?"Too much. The family would run out before the first flowers open.":"The family would not survive the winter. We would never do this.";
}
take.addEventListener("input",share); share();

/* ---- sample shop ---- */
const JARS=[["1","Valley wildflower","Clover, daisy and a little lavender. Soft and floral, with a buttery finish.","Good on warm toast","₹650"],["2","Lime blossom","Pale and bright, picked in the two weeks the lime trees flower. Fresh, almost minty.","Good in tea","₹720"],["3","Heather moor","Dark and thick, from the hill hives in late summer. Toffee with a gentle bitterness.","Good with cheese","₹840"]];
$("#shop").innerHTML=JARS.map(j=>`<article><img src="media/prod${j[0]}.webp" width="800" height="960" loading="lazy" alt="A cork-topped jar of ${j[1]} honey"><h3>${j[1]}</h3><p>${j[2]} ${j[3]}.</p><div class="buy"><span>${j[4]}</span><button type="button" aria-label="Add ${j[1]} to basket">Add to basket</button></div></article>`).join("");
let n=0; $("#shop").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;$("#count").textContent=++n;b.textContent="Added";clearTimeout(b.t);b.t=setTimeout(()=>b.textContent="Add to basket",1400)});
}
