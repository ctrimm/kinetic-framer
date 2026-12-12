const {chromium}=require('playwright');const fs=require('fs');
const BASE='https://right-ocelot-077180.framer.app';
// keyframes: [seconds, scrollY, caption|null]
const SEGS={
 home:{path:'/',kf:[[0,0,'Remix Kinetic and you get a full studio portfolio. Every effect is native Framer: no code.'],[2.5,0,null],[7,1500,'Each moving section is a named pattern: Motion/Parallax Hero, Motion/Marquee, Motion/Sticky Stack…'],[13,3400,null],[15.5,3400,null]]},
 ds:{path:'/design-system',kf:[
  [0,0,'The Design System page: the reference for you and for the agent.'],[2.5,0,null],
  [4.5,600,'Nine color styles, each named by role.'],[7,600,null],
  [8.8,1740,'Sixteen text styles, with when to use each.'],[11.3,1740,null],
  [13.2,4150,'Eleven components with their variants. Reuse them, never redraw them.'],[16,4150,null],
  [17.6,5650,'Project cards and feature cards read from the Projects CMS.'],[20.6,5900,null],
  [22.6,10150,'Seven motion patterns, each with its settings…'],[25,10150,null],
  [27,10960,'…and a live example you can copy.'],[29.5,11500,null],
  [31.5,12150,null],[35.5,13700,'Motion/Sticky Stack'],
  [36.5,14050,'Motion/Horizontal Gallery'],[42,16450,'Motion/Split Section: a sticky label beside an image that drifts.'],
  [44,18210,'An example section built only from the kit.'],[47.5,18210,null]]},
 start:{path:'/start-here',kf:[[0,620,'Start Here maps every motion pattern and how to retime it.'],[3,620,null],[5,2800,'Toning it down by hand, or with /tone-it-down in the agent chat.'],[9,2800,null]]},
};
(async()=>{const which=process.argv[2];const S=SEGS[which];const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:1920,height:1080},recordVideo:{dir:"vid-"+which,size:{width:1920,height:1080}}});
await ctx.addInitScript(()=>document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#__framer-badge-container,#__framer-editorbar-container,#__framer-editorbar{display:none!important}';document.head.appendChild(s)}));
const t0=Date.now();const p=await ctx.newPage();
await p.goto(BASE+S.path+'?v='+Date.now(),{waitUntil:'networkidle'});
// prewarm: scroll through to load images, then return
const H=await p.evaluate(()=>document.documentElement.scrollHeight);
for(let y=0;y<H;y+=500){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(60)}
await p.evaluate(y=>scrollTo(0,y),S.kf[0][1]);await p.waitForTimeout(2500);
await p.evaluate(()=>{const c=document.createElement('div');c.id='cap';c.style.cssText='position:fixed;left:48px;bottom:44px;z-index:2147483647;max-width:1100px;padding:16px 24px 16px 46px;border-radius:14px;background:rgba(16,16,20,.88);backdrop-filter:blur(12px);border:1px solid rgba(242,240,234,.18);color:#F2F0EA;font:500 25px/1.35 Inter,system-ui,sans-serif;letter-spacing:-.005em;transition:opacity .35s;opacity:0;box-shadow:0 20px 60px rgba(0,0,0,.45)';const d=document.createElement('i');d.style.cssText='position:absolute;left:22px;top:50%;width:10px;height:10px;margin-top:-5px;border-radius:50%;background:#FF5A26';c.appendChild(d);const t=document.createElement('span');c.appendChild(t);document.body.appendChild(c)});
const start=(Date.now()-t0)/1000;
await p.evaluate(kf=>new Promise(res=>{const cap=document.getElementById('cap');const txt=cap.querySelector('span');let last=-1;
 const ease=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;const T=performance.now();
 const f=n=>{const s=(n-T)/1000;let i=0;while(i<kf.length-1&&kf[i+1][0]<=s)i++;
  if(i!==last){last=i;const c=kf[i][2];if(c){txt.textContent=c;cap.style.opacity=1}else if(c===null&&i>0&&kf[i-1][2]){/*keep*/} }
  // caption fades out 0.5s before a keyframe whose caption differs
  if(i<kf.length-1){const a=kf[i],b=kf[i+1];const k=(s-a[0])/(b[0]-a[0]);scrollTo(0,a[1]+(b[1]-a[1])*ease(Math.max(0,Math.min(1,k))));if(b[2]&&b[0]-s<.45)cap.style.opacity=0;}
  if(s>=kf[kf.length-1][0]-.5)cap.style.opacity=0;
  s<kf[kf.length-1][0]?requestAnimationFrame(f):res()};requestAnimationFrame(f)}),S.kf);
const end=(Date.now()-t0)/1000;
await ctx.close();await b.close();
const f=fs.readdirSync('vid-'+which).find(x=>x.endsWith('.webm'));
fs.writeFileSync(which+'.json',JSON.stringify({file:'vid-'+which+'/'+f,start,end}));console.log(which,start.toFixed(2),end.toFixed(2));})();
