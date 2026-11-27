/* ---------- EP.08 1부 · 기울기 나침반 : 장면 (si = 대사 번호, f = 대사 안 진행도 0~1, T = 파트 안 초) ----------
   함수 f(x, z) = x² + 3z², 시아가 선 점 (x, z) = (2, 1). 바닥 = x(주황빨강)·z(파랑), 위쪽 y(초록) = 높이 f ÷ 4.
   곡면·단면·360방향 곡선은 같은 식으로 페이지 안에서 계산하고, 숫자는 실험 기록(D.part1)과 맞춘다. */
const P1=D.part1,G=P1.grad,GN=P1.norm,ANG=P1.angle_deg,BEST=P1.scan_best_deg;
const FACE={};["sia","moa","haru","doc"].forEach(k=>{const im=new Image();im.src=HARU[k];FACE[k]=im});
const fx=(x,z)=>x*x+3*z*z, HS=.12;                    // 높이 비율: 화면 y = f × 0.12
const PX=P1.point[0],PZ=P1.point[1],PY=fx(PX,PZ)*HS;   // 시아 (2, 7/4, 1)
const XR=3,ZR=2.5;

/* ---- 3D 도우미 (EP.04 틀과 같은 모양) ---- */
function line3(pr,a,b,col,lw=2,o={}){const A=pr(...a),B=pr(...b);c.save();if(o.dash)c.setLineDash(o.dash===true?[5,4]:o.dash);c.globalAlpha=o.al??1;c.strokeStyle=col;c.lineWidth=lw;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke();c.restore()}
function poly3(pr,pts,col,lw=1.4,o={}){c.save();if(o.dash)c.setLineDash([5,4]);c.globalAlpha=o.al??1;c.strokeStyle=col;c.lineWidth=lw;c.lineJoin="round";c.beginPath();pts.forEach((p,i)=>{const q=pr(...p);i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])});c.stroke();c.restore()}
function arrow3(pr,a,b,col,lw=3,o={}){line3(pr,a,b,col,lw,o);const A=pr(...a),B=pr(...b),ang=Math.atan2(B[1]-A[1],B[0]-A[0]),h=o.head||11;c.globalAlpha=o.al??1;c.fillStyle=col;c.beginPath();c.moveTo(B[0],B[1]);c.lineTo(B[0]-h*Math.cos(ang-.42),B[1]-h*Math.sin(ang-.42));c.lineTo(B[0]-h*Math.cos(ang+.42),B[1]-h*Math.sin(ang+.42));c.fill();c.globalAlpha=1}
function lab3(pr,v,s,o={}){const p=pr(...v);if(o.badge)badge(s,p[0]+(o.dx||0),p[1]+(o.dy||0),{s:o.s||12,col:o.col,al:o.al});else txt(s,p[0]+(o.dx||0),p[1]+(o.dy||0),{a:o.a||"center",s:o.s||11,w:o.w||800,col:o.col||C.ink,mono:o.mono,al:o.al})}
function face(k,x,y,s,col){const im=FACE[k];c.save();c.beginPath();c.arc(x,y,s/2,0,7);c.closePath();c.fillStyle=C.panel;c.fill();if(im&&im.complete&&im.naturalWidth){c.clip();c.drawImage(im,x-s/2,y-s/2,s,s)}c.restore();c.strokeStyle=col;c.lineWidth=2.4;c.beginPath();c.arc(x,y,s/2,0,7);c.stroke()}
const SIACOL=()=>C.glow?"#9fb3d9":"#4a5a7a";

/* 가운데가 원점인 좌표축: 바닥 격자 x −3~3, z −2.5~2.5, 위쪽은 높이 f (눈금은 f 값) */
function axesC(pr){c.lineWidth=1;
  for(let i=-XR*2;i<=XR*2;i++){const x=i/2;c.strokeStyle=i%2?C.grid:C.border;c.globalAlpha=i%2?.5:.9;const a=pr(x,0,-ZR),b=pr(x,0,ZR);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
  for(let i=-ZR*2;i<=ZR*2;i++){const z=i/2;c.strokeStyle=i%2?C.grid:C.border;c.globalAlpha=i%2?.5:.9;const a=pr(-XR,0,z),b=pr(XR,0,z);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}c.globalAlpha=1;
  [["x",[XR+.9,0,0],C.X],["z",[0,0,ZR+.9],C.Z],["y · 높이 f",[0,3.8,0],C.Y]].forEach(([n,e,col])=>{arrow3(pr,[0,0,0],e,col,2.4,{head:9});const p=pr(...e);txt(n,p[0]+(n==="x"?14:n==="z"?-6:8),p[1]+(n.length>1?-4:14),{a:n.length>1?"left":"center",s:14,w:800,col})});
  [1,2,3].forEach(t=>{const L=pr(t,0,0);txt(String(t),L[0],L[1]+14,{a:"center",s:9,mono:1,w:600,col:C.X});const Z=pr(0,0,t<3?t:2);if(t<3)txt(String(t),Z[0]-8,Z[1]+12,{a:"center",s:9,mono:1,w:600,col:C.Z})});
  [8,16,24].forEach(v=>{const L=pr(0,v*HS,0);txt(String(v),L[0]-12,L[1]+4,{a:"center",s:9,mono:1,w:600,col:C.Y})});
  const o0=pr(0,0,0);txt("(0, 0, 0)",o0[0]-8,o0[1]+16,{a:"right",s:10,mono:1,w:600,col:C.mute})}
/* 그릇 곡면 (철사 그물) */
function bowl(pr,al=.55){for(let z=-ZR;z<=ZR+1e-9;z+=.5){const pts=[];for(let x=-XR;x<=XR+1e-9;x+=.1)pts.push([x,fx(x,z)*HS,z]);poly3(pr,pts,C.cyan,1.1,{al})}
  for(let x=-XR;x<=XR+1e-9;x+=.5){const pts=[];for(let z=-ZR;z<=ZR+1e-9;z+=.1)pts.push([x,fx(x,z)*HS,z]);poly3(pr,pts,C.cyan,1.1,{al:al*.8})}
  const b=pr(0,0,0);c.fillStyle=C.sum;c.beginPath();c.arc(b[0],b[1],4,0,7);c.fill()}
function cam(T,o={}){const NW=W<560,S=o.S||(NW?Math.min(W*.09,H*.1):Math.min(W*.075,H*.125));
  return cam3(o.cx??(NW?W*.5:W*.42),o.cy??(NW?H*.44:H*.44),S,T,{center:[0,1,0],pit:-.62,yaw:.6,dist:40,...o.cam})}
/* 시아: 곡면 위 점 + 바닥 그림자 + 얼굴 */
function sia(pr,o={}){const p=pr(PX,PY,PZ),g=pr(PX,0,PZ),fs=o.fs||Math.max(30,Math.min(44,W*.05));
  line3(pr,[PX,0,PZ],[PX,PY,PZ],C.dash,1.2,{dash:true});c.fillStyle=C.mute;c.beginPath();c.arc(g[0],g[1],3.5,0,7);c.fill();
  c.fillStyle=C.plain;c.beginPath();c.arc(p[0],p[1],6,0,7);c.fill();c.strokeStyle=C.bg;c.lineWidth=2;c.stroke();
  if(o.face!==false){const fy=p[1]-fs*.5-16;c.strokeStyle=SIACOL();c.lineWidth=1.4;c.beginPath();c.moveTo(p[0],p[1]-6);c.lineTo(p[0],fy+fs/2);c.stroke();face("sia",p[0],fy,fs,SIACOL());
    if(o.label!==false)txt("시아 (2, 1)",p[0]+fs*.6,fy+4,{s:12,w:800,col:SIACOL()})}}
/* 바닥 위 기울기 화살표: 단위 1 = 화면 0.2 (길이 7.211 → 1.44) */
const GS=.24;
function gradArrow(pr,k=1,o={}){const s=o.sign||1,e=[PX+s*G[0]*GS*k,0,PZ+s*G[1]*GS*k];arrow3(pr,[PX,0,PZ],e,o.col||C.plain,o.lw||4,{head:13});return e}

const S=[
// 1 결과 먼저
(si,f,T)=>{const NW=W<560,pr=cam(T);axesC(pr);bowl(pr);sia(pr);
  if(si>=1){const k=si===1?ease(f*1.6):1,e=gradArrow(pr,k);if(k>.6)lab3(pr,e,"∇f",{dx:12,dy:-6,s:15,col:C.plain})}
  if(si>=2){const a=ease(f*2.2);[["가장 가파른 방향  "+Math.round(ANG)+"°",C.plain],["오르는 정도  "+GN.toFixed(3),C.sum]].forEach(([s,col],i)=>NW?badge(s,W/2,22+i*30,{s:12,col,al:ease(f*2.2-i*.5)}):badge(s,W*.8,H*.2+i*44,{s:15,col,al:ease(f*2.2-i*.5)}))}},
// 2 한 바퀴 돌며 재기: 방향 → 오르는 정도 곡선 + 나침반
(si,f,T)=>{const NW=W<560,sweep=si===0?ease(f)*359:359,cw=NW?W-24:W*.6,m=chart(12,14,cw,NW?H*.56:H-28,{xr:[0,360],yr:[-8,8],xt:[0,90,180,270,360],yt:[-7.211,0,7.211].map(v=>+v.toFixed(3)),yf:v=>v.toFixed(v?3:0),xf:v=>v+"°",title:"방향(°)마다 한 걸음에 오르는 정도",pl:50});
  const xs=[],ys=[];for(let d=0;d<=sweep;d++){xs.push(d);ys.push(G[0]*Math.cos(d*Math.PI/180)+G[1]*Math.sin(d*Math.PI/180))}pline(m,xs,ys,C.drop,2.4);
  P1.scan_rates.forEach((v,i)=>{if(i*10<=sweep){c.fillStyle=C.drop;c.beginPath();c.arc(m.X(i*10),m.Y(v),2.6,0,7);c.fill()}});
  if(si>=2){const a=ease(si===2?f*2:1),X=m.X(BEST),Y=m.Y(P1.scan_best_rate);c.globalAlpha=a;c.strokeStyle=C.plain;c.setLineDash([4,4]);c.beginPath();c.moveTo(X,Y);c.lineTo(X,m.by+m.bh);c.stroke();c.setLineDash([]);c.globalAlpha=1;
    c.fillStyle=C.plain;c.beginPath();c.arc(X,Y,6*a,0,7);c.fill();badge(`${BEST}° · ${P1.scan_best_rate.toFixed(3)}`,X+(NW?44:70),Y-4,{s:12,col:C.plain,al:a})}
  if(si>=3){const a=ease(f*2),X=m.X(BEST+180),Y=m.Y(-P1.scan_best_rate);c.fillStyle=C.vio;c.globalAlpha=a;c.beginPath();c.arc(X,Y,6,0,7);c.fill();c.globalAlpha=1;badge(`${BEST+180}° · −${P1.scan_best_rate.toFixed(3)}`,X-(NW?20:30),Y-18,{s:12,col:C.vio,al:a})}
  /* 나침반: 지금 재는 방향 */
  const R=NW?Math.min(W*.2,H*.16):Math.min(W*.13,H*.26),cx=NW?W/2:12+cw+(W-12-cw)/2,cy=NW?H*.8:H*.52,dir=(si===0?sweep:si===3?BEST+180:BEST)*Math.PI/180;
  c.strokeStyle=C.border;c.lineWidth=1.4;c.beginPath();c.arc(cx,cy,R,0,7);c.stroke();
  [[0,"x"],[90,"z"]].forEach(([d,n])=>{const a=d*Math.PI/180;c.strokeStyle=n==="x"?C.X:C.Z;c.lineWidth=2;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+Math.cos(a)*R,cy+Math.sin(a)*R);c.stroke();txt(n,cx+Math.cos(a)*(R+12),cy+Math.sin(a)*(R+12)+4,{a:"center",s:13,w:800,col:n==="x"?C.X:C.Z})});
  const col=si===3?C.vio:si===0?C.drop:C.plain;c.strokeStyle=col;c.lineWidth=4;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+Math.cos(dir)*R*.9,cy+Math.sin(dir)*R*.9);c.stroke();c.fillStyle=col;c.beginPath();c.arc(cx+Math.cos(dir)*R*.9,cy+Math.sin(dir)*R*.9,5,0,7);c.fill();
  if(!NW)txt("발밑 나침반 (위에서 본 바닥)",cx,cy+R+26,{a:"center",s:11,col:C.mute})},
// 3 축 하나만 따라가면: 막대 비교
(si,f,T)=>{const NW=W<560,rows=[["x 방향만 (0°)",G[0],C.X],["z 방향만 (90°)",G[1],C.Z],["기울기 방향 ("+BEST+"°)",GN,C.plain],["반대 방향 ("+(BEST+180)+"°)",-GN,C.vio]],show=si===0?0:si===1?2:4;
  const x0=NW?14:W*.1,w=NW?W-28:W*.8,mid=x0+(NW?110:180)+(w-(NW?110:180))/2,half=(w-(NW?110:180))/2-40,rh=NW?46:Math.min(64,(H-60)/4.5);
  txt("한 걸음에 오르는 정도",x0,30,{s:13,w:800});c.strokeStyle=C.border;c.beginPath();c.moveTo(mid,46);c.lineTo(mid,46+rh*4);c.stroke();txt("0",mid,46+rh*4+14,{a:"center",s:10,mono:1,col:C.mute});
  rows.forEach(([n,v,col],i)=>{if(i>=show&&!(si===0&&i<2))return;const al=si===0?.25:ease(si===1&&i<2?f*2-i*.4:si===2&&i>=2?f*2-(i-2)*.4:1),y=46+i*rh+rh*.25,bw=half*v/GN;
    txt(n,x0,y+rh*.32,{s:NW?11:13,w:700,col,al:Math.max(al,.4)});c.globalAlpha=al;rr(Math.min(mid,mid+bw),y,Math.abs(bw),rh*.45,5);c.fillStyle=col;c.fill();c.globalAlpha=1;
    txt(v.toFixed(3),mid+bw+(v>=0?8:-8),y+rh*.32,{a:v>=0?"left":"right",s:NW?12:14,mono:1,w:800,col,al})});
  if(si===2)badge("축 하나로는 7.211에 못 미쳐요",W/2,H-20,{s:NW?12:14,col:C.sum,al:ease(f*2-.6)})},
// 4 단면 둘이 화살표 하나로
(si,f,T)=>{const NW=W<560,pr=cam(T,{cam:{yaw:.5}});axesC(pr);bowl(pr,.28);
  const sx=[],sz=[];for(let x=-XR;x<=XR+1e-9;x+=.1)sx.push([x,fx(x,PZ)*HS,PZ]);for(let z=-ZR;z<=ZR+1e-9;z+=.1)sz.push([PX,fx(PX,z)*HS,z]);
  const a0=si===0?ease(f*1.5):1,a1=si===1?ease(f*1.5):si>1?1:0;
  if(a0>0){poly3(pr,sx,C.X,2.6,{al:a0});const t=.7;line3(pr,[PX-t,(fx(PX,PZ)-G[0]*t)*HS,PZ],[PX+t,(fx(PX,PZ)+G[0]*t)*HS,PZ],C.X,2,{dash:true,al:a0});lab3(pr,[PX+.9,(fx(PX,PZ)+G[0]*.9)*HS,PZ],"∂f/∂x = 4",{badge:1,s:12,col:C.X,al:a0,dx:40})}
  if(a1>0){poly3(pr,sz,C.Z,2.6,{al:a1});const t=.5;line3(pr,[PX,(fx(PX,PZ)-G[1]*t)*HS,PZ-t],[PX,(fx(PX,PZ)+G[1]*t)*HS,PZ+t],C.Z,2,{dash:true,al:a1});lab3(pr,[PX,(fx(PX,PZ)+G[1]*.6)*HS,PZ+.6],"∂f/∂z = 6",{badge:1,s:12,col:C.Z,al:a1,dx:-48})}
  sia(pr,{face:si<2,label:false});
  if(si>=2){const k=si===2?ease(f*1.6):1;arrow3(pr,[PX,0,PZ],[PX+G[0]*GS*k,0,PZ],C.X,2.6,{head:9});arrow3(pr,[PX+G[0]*GS,0,PZ],[PX+G[0]*GS,0,PZ+G[1]*GS*k],C.Z,2.6,{head:9,al:k});
    if(k>.5){const e=gradArrow(pr,Math.min(1,(k-.5)*2));lab3(pr,e,"∇f = (4, 6)",{badge:1,s:13,col:C.plain,dx:46,dy:4})}}
  if(si>=3){const a=ease(f*2);badge("화살표는 바닥 평면 위 · 걸어갈 방향",W/2,NW?22:28,{s:NW?11:14,col:C.sum,al:a})}},
// 5 코드: 조금 움직여 재기 (앞쪽 차분, 로그 눈금)
(si,f,T)=>{const NW=W<560,hs=[.001,.01,.1],es=hs.map(h=>P1.fd[String(h)].err),L=v=>Math.log10(v);
  const m=chart(12,14,NW?W-24:W*.58,NW?H*.6:H-28,{xr:[-3.3,-.7],yr:[-2.8,-.2],xt:[-3,-2,-1],yt:[-2.5,-1.5,-.5],xf:v=>String(Math.pow(10,v)),yf:v=>(Math.pow(10,v)).toFixed(3),title:"보폭 h (로그) → 잰 기울기의 오차 (로그)",pl:52});
  const n=Math.min(3,si);pline(m,hs.slice(3-n).map(L),es.slice(3-n).map(L),C.drop,2.4,{dots:1});
  hs.slice(3-n).forEach((h,i)=>{const e=es[3-n+i];txt(e.toFixed(3),m.X(L(h))+8,m.Y(L(e))-8,{s:12,mono:1,w:800,col:C.drop})});
  const bx=NW?14:W*.62,by=NW?H*.68:H*.2,bw=NW?W-28:W*.36;panel(bx,by,bw,NW?H*.28:H*.56);
  txt("앞쪽 차분",bx+12,by+24,{s:13,w:800,col:C.sum});txt("(f(x + h, z) − f(x, z)) ÷ h",bx+12,by+48,{s:NW?11:13,mono:1,w:700});
  const hk=si<=1?"0.1":si===2?"0.01":"0.001",r=P1.fd[hk];txt("h = "+hk,bx+12,by+76,{s:12,mono:1,col:C.mute});
  txt("잰 값 ("+r.est.map(v=>v.toFixed(3)).join(", ")+")",bx+12,by+98,{s:NW?11:13,mono:1,w:700,col:C.drop});txt("공식 (4, 6) · 오차 "+r.err.toFixed(3),bx+12,by+120,{s:NW?11:13,mono:1,w:700,col:C.plain});
  if(si===3)badge("보폭 10배 ↓ → 오차 10배 ↓",bx+bw/2,by+(NW?H*.28:H*.56)-18,{s:12,col:C.sum,al:ease(f*2)})},
// 6 결과 숫자
(si,f,T)=>{const NW=W<560,cards=[["기울기 길이",GN.toFixed(3),"|∇f| at (2, 1)",C.plain],["가장 가파른 방향",BEST+"°","360방향 중 꼭대기",C.drop],["보폭 0.01 오차",P1.fd["0.01"].err.toFixed(3),"앞쪽 차분 vs 공식",C.sum]];
  const cw=NW?W-28:(W-60)/3,ch=NW?(H-40)/3-8:H*.5,y0=NW?14:H*.24;
  cards.forEach(([n,v,s2,col],i)=>{const show=si===0?i<2:si===1?i<3:true,al=show?(si===0?ease(f*2-i*.4):si===1&&i===2?ease(f*2):1):.15,X=NW?14:20+i*(cw+10),Y=NW?y0+i*(ch+8):y0;
    c.globalAlpha=al;panel(X,Y,cw,ch);c.fillStyle=col;c.fillRect(X,Y,cw,5);txt(n,X+14,Y+(NW?22:30),{s:NW?12:14,w:800,col});txt(v,X+14,Y+ch*.66,{s:NW?24:38,mono:1,w:800,col:C.ink});txt(s2,X+14,Y+ch-12,{s:NW?10:12,col:C.mute});c.globalAlpha=1});
  if(si===2)badge("360번 잰 답 = 공식 답",W/2,H-18,{s:NW?12:14,col:C.sum,al:ease(f*2)})},
// 7 정리와 대가: 화살표를 뒤집으면 내리막
(si,f,T)=>{const NW=W<560,pr=cam(T);axesC(pr);bowl(pr,.45);sia(pr,{face:false});
  if(si===0){const k=ease(f*1.4);gradArrow(pr,1,{col:C.off,lw:3});const e=gradArrow(pr,k,{sign:-1,col:C.vio});if(k>.6)lab3(pr,e,"−∇f",{dx:-14,dy:-8,s:15,col:C.vio});
    const t=REDUCE?0:Math.max(0,(f-.5)*2),bx=PX*(1-.35*t),bz=PZ*(1-.35*t),b=pr(bx,fx(bx,bz)*HS,bz);c.fillStyle=C.sum;c.beginPath();c.arc(b[0],b[1],7,0,7);c.fill();
    badge("2부: 그릇 굴리기",NW?W/2:W*.8,NW?22:H*.2,{s:NW?12:15,col:C.vio,al:ease(f*2-.8)})}
  else if(si===1){gradArrow(pr,1);const off=[[.35,.22],[-.2,.3]];off.forEach(([a,b],i)=>arrow3(pr,[PX,0,PZ],[PX+G[0]*GS+a,0,PZ+G[1]*GS+b],C.off,2,{head:8,al:ease(f*2-i*.3)}));badge("보폭이 크면 잰 화살표가 빗나가요",NW?W/2:W*.76,NW?22:H*.2,{s:NW?11:14,col:C.sum,al:ease(f*2)})}
  else{gradArrow(pr,1,{sign:-1,col:C.vio});badge("코시 1847 · 기울기를 따라 내려가기",NW?W/2:W*.76,NW?22:H*.2,{s:NW?11:14,col:C.sum,al:ease(f*2)});badge("1부 과제 통과!",NW?W/2:W*.76,NW?52:H*.2+44,{s:NW?12:16,col:C.plain,al:ease(f*2-.6)})}}
];
