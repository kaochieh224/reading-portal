// 自訂著色器：建築（雙光照貼圖＋彩繪玻璃投光）、書、玻璃、膠卷、水面、光束、雨、後製
export const COMMON = `
precision highp float;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){return vn(p)*.5+vn(p*2.03+7.)*.25+vn(p*4.1+3.)*.125;}
uniform vec3 uFog; uniform float uFogD;
bool bad(vec3 c){ uvec3 b=floatBitsToUint(c)&uvec3(0x7f800000u); return b.x==0x7f800000u||b.y==0x7f800000u||b.z==0x7f800000u; }
vec3 fogged(vec3 c,float d){ if(bad(c))c=vec3(0.); c=clamp(c,0.,60.); return mix(uFog,c,exp(-pow(d*uFogD,1.5)));}
`;
const INST = `
#ifdef USE_INSTANCING
 mat4 M=modelMatrix*instanceMatrix;
#else
 mat4 M=modelMatrix;
#endif
`;
export const ARCH_V = `
attribute vec3 iCol; varying vec2 vUv; varying vec3 vW,vN,vL,vC;
void main(){ ${INST} vUv=uv; vL=position; vec4 w=M*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(M)*normal);
#ifdef USE_INSTANCING
 vC=iCol;
#else
 vC=vec3(.6);
#endif
 gl_Position=projectionMatrix*viewMatrix*w; }`;
export const ARCH_F = COMMON + `
varying vec2 vUv; varying vec3 vW,vN,vL,vC;
uniform sampler2D uA,uB,uSurf,uGlass; uniform samplerCube uEnv; uniform float uKA,uKB,uKind,uGobo,uEnvI,uGlow; uniform vec3 uLamp,uSky;
vec3 tri(vec3 p,vec3 n){vec3 b=pow(abs(n),vec3(6.));b/=b.x+b.y+b.z;return texture2D(uSurf,p.zy).rgb*b.x+texture2D(uSurf,p.xz).rgb*b.y+texture2D(uSurf,p.xy).rgb*b.z;}
void main(){
 vec3 N=normalize(vN),V=normalize(cameraPosition-vW); if(dot(N,V)<0.)N=-N;
 float a=texture2D(uA,vUv).r,b=texture2D(uB,vUv).r; a*=a;b*=b;
 vec3 sky=uSky;
 if(uGobo>.5){ vec2 q=uGobo<1.5?vec2(vW.x*.10+vW.y*.035,vW.z/9.):vec2(atan(vW.x,vW.z+${'ZROT'})*.6,length(vec2(vW.x,vW.z+${'ZROT'}))*.08+vW.y*.05);
  vec3 g=textureLod(uGlass,q,3.2).rgb; g=g*g*2.6; sky=mix(uSky,g*mix(vec3(1.),vC*1.5,.45),.72); }
 vec3 alb; float ro=.35,F0=.04,met=0.;
 if(uKind<.5){vec3 t=tri(vL*.23+vW*.02,N);alb=mix(vec3(.30,.27,.24),vec3(.80,.765,.70),smoothstep(.25,.95,t.r));alb*=.92+.16*t.b;ro=.22+.25*t.b;}
 else if(uKind<1.5){vec3 t=texture2D(uSurf,abs(N.y)>.5?vL.zx*vec2(.12,.9):vec2(vL.y*.12,(vL.z+vL.x)*.9)).rgb;alb=mix(vec3(.040,.016,.008),vec3(.19,.080,.034),smoothstep(.15,.85,t.g));ro=.32;}
 else if(uKind<2.5){alb=vec3(.10,.065,.025);met=1.;F0=.7;ro=.24;}
 else {alb=vec3(.03);ro=.4;}
 vec3 irr=a*uKA*uLamp+b*uKB*sky;
 vec3 R=reflect(-V,N); float fr=F0+(1.-F0)*pow(1.-max(dot(N,V),0.),5.)*(1.-ro);
 float occ=clamp((a+b)*1.9,0.05,1.);
 vec3 spec=textureLod(uEnv,vec3(-R.x,R.yz),ro*6.5).rgb*uEnvI*occ*fr*mix(vec3(1.),vec3(1.,.70,.34)*1.25,met);
 vec3 c=alb*irr+spec; if(met>.5)c+=vec3(1.,.62,.24)*(irr*.10+uGlow*(.35+.65*max(N.z,0.)));
 gl_FragColor=vec4(fogged(c,distance(cameraPosition,vW)),1.); }`;
export const GLOW_F = COMMON + `varying vec3 vW,vN; varying vec3 vC; uniform vec3 uCol; void main(){float f=.75+.25*max(dot(normalize(vN),normalize(cameraPosition-vW)),0.);gl_FragColor=vec4(fogged(uCol*f,distance(cameraPosition,vW)),1.);}`;
export const GLASS_F = COMMON + `
varying vec3 vW,vN,vL,vC; uniform sampler2D uGlass; uniform float uPlane,uGain,uTime; uniform vec3 uTint;
void main(){ vec2 p; float rim=1.;
 if(uPlane<.5)p=vec2(vL.z/4.4,(vL.y-5.98)/4.4); else if(uPlane<1.5)p=vec2(vL.x/6.,vL.z/6.); else if(uPlane<2.5)p=vL.xy/5.2; else {vec2 d=vL.xy-vec2(0.,5.);p=vec2(atan(d.x,d.y)/6.2832*6.,(length(d)-2.05)/1.2*.5);}
 vec3 g=texture2D(uGlass,p).rgb; float l=dot(g,vec3(.3,.6,.1)); g=mix(g*g*1.5+g*.25,vC*(l*2.2+.1),uTint.x);
 float cl=.72+.55*fbm(p*3.+uTime*.015); vec3 V=normalize(cameraPosition-vW); float s=pow(abs(dot(normalize(vN),V)),.35);
 gl_FragColor=vec4(fogged(g*uGain*cl*s,distance(cameraPosition,vW)*.8),1.);}`;
// 書：布面與頁塊共用，兩盞閱讀燈解析式打光
export const BOOK_V = `
attribute vec4 iF,iS; attribute vec3 iBg,iLamp; attribute float iId; varying vec3 vL,vW,vN,vNL,vBg,vLamp; varying vec4 vF,vS; varying float vHi; uniform float uHov;
void main(){ mat4 M=modelMatrix*instanceMatrix; vL=position; vNL=normal; vF=iF; vS=iS; vBg=iBg; vLamp=iLamp; vHi=abs(iId-uHov)<.5?1.:0.; vec4 w=M*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(M)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`;
export const BOOK_F = COMMON + `
varying vec3 vL,vW,vN,vNL,vBg,vLamp; varying vec4 vF,vS; varying float vHi; uniform sampler2D uFront,uSpine; uniform float uPart;
void main(){ vec3 N=normalize(vN),V=normalize(cameraPosition-vW); vec3 alb=vBg; float ro=.5;
 if(uPart<.5){ float v=clamp(.5-vL.y/1.15,.002,.998);
  if(vNL.x<-.25&&vL.x<-.30) alb=texture2D(uSpine,vS.xy+vec2(clamp(vL.z/.24+.5,.02,.98),v)*vS.zw).rgb;
  else if(vNL.z>.4) alb=texture2D(uFront,vF.xy+vec2(clamp(vL.x/.82+.5,.004,.996),v)*vF.zw).rgb;
  float g=smoothstep(.022,.0,abs(vL.x+.325))*.35; alb*=1.-g; vec2 cq=vec2(vL.x+vL.z,vL.y)*260.; alb*=.94+.06*sin(cq.x)*sin(cq.y); }
 else if(uPart<1.5){ float s=.86+.14*sin(vL.z*900.+sin(vL.y*7.)*1.5); alb=vec3(.80,.73,.60)*(abs(vNL.z)>.5?1.:s); }
 vec3 c=vec3(0.); float side=sign(vLamp.x);
 for(int i=0;i<2;i++){ vec3 lp=vLamp+vec3(0.,0.,i==0?1.2:-1.2); float dz=clamp(vW.z-lp.z,-.55,.55); lp.z+=dz; vec3 L=lp-vW; float d2=dot(L,L); L*=inversesqrt(d2);
  float nl=max((dot(N,L)+.18)/1.18,0.); float cut=smoothstep(-.1,.45,L.y); vec3 H=normalize(L+V); float sp=pow(max(dot(N,H),0.),38.)*.22;
  c+=(alb*nl+sp*nl)*cut/(d2*.62+.35)*vec3(1.,.70,.40)*3.1; }
 vec3 toN=vec3(-side,.35,0.); c+=alb*(.035+.16*max(dot(N,normalize(toN)),0.))*vec3(.62,.72,1.);
 float ao=mix(.45,1.,smoothstep(-.60,-.38,vL.y)); c*=ao; c+=alb*vHi*.55;
 gl_FragColor=vec4(fogged(c,distance(cameraPosition,vW)),1.); }`;
export const HERO_F = COMMON + `
varying vec3 vL,vW,vN; varying vec2 vUv; uniform sampler2D uMap; uniform float uMode,uLit; uniform vec3 uBase; uniform vec3 uKey;
void main(){ vec3 N=normalize(vN),V=normalize(cameraPosition-vW); if(!gl_FrontFacing)N=-N; vec3 alb=uBase;
 if(uMode>.5&&uMode<1.5) alb=texture2D(uMap,vUv).rgb; else if(uMode>1.5) alb=vec3(.84,.78,.66)*(.85+.15*sin(vL.z*900.));
 vec3 L=normalize(uKey-vW); float nl=max((dot(N,L)+.35)/1.35,0.); vec3 H=normalize(L+V);
 vec3 c=alb*(nl*vec3(.62,.555,.47)+vec3(.075,.085,.12))+pow(max(dot(N,H),0.),40.)*(uMode<.5?.10:.03)*nl; c+=alb*uLit;
 gl_FragColor=vec4(c,1.); }`;
export const HERO_V = `varying vec3 vL,vW,vN; varying vec2 vUv; uniform float uBend;
void main(){ vec3 p=position,n=normal; if(uBend!=0.){ float x=p.x,a=uBend*x; p.x=sin(a)/uBend; p.z+=(1.-cos(a))/uBend; n=vec3(-sin(a),0.,cos(a)); }
 vL=p; vUv=uv; vec4 w=modelMatrix*vec4(p,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*n); gl_Position=projectionMatrix*viewMatrix*w; }`;
export const FILM_V = `attribute float aBase,aS; varying vec2 vUv; varying float vS,vBase; varying vec3 vW,vN; void main(){ vUv=uv; vS=aS; vBase=aBase; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`;
export const FILM_F = COMMON + `
varying vec2 vUv; varying float vS,vBase; varying vec3 vW,vN; uniform sampler2D uFrames; uniform vec2 uGrid; uniform float uTime,uHov,uSel,uCount;
void main(){ float fid=floor(vS),fx=vS-fid,y=vUv.y; float id=floor(vBase+.5)+fid;
 float px=fract(vS*7.),py=min(y,1.-y); vec2 q=abs(vec2(px-.5,(py-.052)*9.5))-vec2(.24,.16); float hole=length(max(q,0.))+min(max(q.x,q.y),0.)-.07; if(hole<0.)discard;
 vec3 N=normalize(vN),V=normalize(cameraPosition-vW); if(dot(N,V)<0.)N=-N; vec3 c=vec3(.012,.009,.007);
 vec2 f=vec2((fx-.045)/.91,(y-.12)/.76); float ex=step(id,uCount-.5);
 if(f.x>0.&&f.x<1.&&f.y>0.&&f.y<1.&&ex>.5){ vec2 cell=vec2(mod(id,uGrid.x),floor(id/uGrid.x)); vec2 e=min(f,1.-f)*vec2(1.6,.95); float r=smoothstep(.0,.012,min(e.x,e.y));
  vec3 t=texture2D(uFrames,(cell+vec2(clamp(f.x,.004,.996),clamp(1.-f.y,.006,.994)))/uGrid).rgb; float d=distance(cameraPosition,vW); float near=smoothstep(26.,5.,d);
  float hi=max(abs(id-uHov)<.5?1.:0.,abs(id-uSel)<.5?1.2:0.); c+=t*r*(.62+.75*near+hi*.8)*(1.+.025*sin(uTime*24.+id)); }
 else c+=vec3(.9,.42,.12)*.05*smoothstep(.10,.0,hole)*smoothstep(.0,.02,hole);
 vec3 R=reflect(-V,N); float fr=.05+.95*pow(1.-max(dot(N,V),0.),5.); float st=smoothstep(.55,1.,sin(R.y*7.+vW.z*.25)*.5+.5); c+=vec3(.55,.68,1.)*fr*(.05+.55*st);
 gl_FragColor=vec4(fogged(c,distance(cameraPosition,vW)),1.); }`;
export const SCREEN_F = COMMON + `varying vec3 vL,vW,vN,vC; uniform sampler2D uFrames; uniform vec2 uGrid; uniform float uTime,uHov,uSel;
void main(){ vec2 p=vec2(vL.z/3.34+.5,.5-(vL.y-2.72)/1.896); if((dFdx(p.x)*dFdy(p.y)-dFdx(p.y)*dFdy(p.x))*sign(cameraPosition.y)>0.) p.x=1.-p.x; float id=floor(vC.x+.5); vec2 cell=vec2(mod(id,uGrid.x),floor(id/uGrid.x)); vec3 t=texture2D(uFrames,(cell+clamp(p,.003,.997))/uGrid).rgb;
 float hi=max(abs(id-uHov)<.5?1.:0.,abs(id-uSel)<.5?1.:0.); t*=1.05+.45*hi+.03*sin(uTime*21.+id*3.); gl_FragColor=vec4(fogged(t,distance(cameraPosition,vW)),1.); }`;
export const WATER_V = `uniform mat4 textureMatrix; varying vec4 vP; varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vP=textureMatrix*vec4(position,1.); gl_Position=projectionMatrix*viewMatrix*w; }`;
export const WATER_F = COMMON + `
varying vec4 vP; varying vec3 vW; uniform sampler2D tDiffuse,uGlass; uniform vec3 color; uniform float uTime,uRain,uNave,uWave;
vec2 ring(vec2 p,float t){ vec2 g=floor(p),o=vec2(0.); for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){ vec2 c=g+vec2(i,j); float s=h21(c),T=fract(t*.9+s*7.); vec2 q=p-c-.2-.6*vec2(s,h21(c+3.1)); float d=length(q); float w=sin((d-T*.9)*42.)*exp(-abs(d-T*.9)*16.)*(1.-T)*step(h21(c+floor(t*.9+s*7.)),.75); o+=q/(d+.001)*w; } return o; }
float H(vec2 p){return fbm(p*.9+uTime*.10)+.6*fbm(p*2.3-uTime*.16+4.);}
void main(){ vec3 V=cameraPosition-vW; float d=length(V); V/=d; vec2 p=vW.xz; float e=.06; float h0=H(p); vec2 g=vec2(H(p+vec2(e,0.))-h0,H(p+vec2(0.,e))-h0)/e*uWave;
 if(uRain>.01&&d<34.) g+=(ring(p*1.5,uTime)+ring(p*2.3+5.,uTime*1.13)*.7)*.55*uRain*smoothstep(34.,8.,d);
 vec3 N=normalize(vec3(-g.x*.16,1.,-g.y*.16)); vec2 uvp=vP.xy/vP.w+N.xz*vec2(.32,.62)*min(1.,3.5/d+.18);
 vec3 r=texture2D(tDiffuse,uvp).rgb; float fr=.05+.95*pow(1.-max(dot(N,V),0.),3.4); vec3 c=mix(vec3(.004,.011,.016),r*vec3(.88,.95,1.),clamp(fr+.18,0.,1.));
 if(uNave>.01){ vec3 gl=textureLod(uGlass,vec2(p.x*.10+N.x*.4,p.y/9.+N.z*.4),2.6).rgb; float caus=pow(1.-abs(fbm(p*2.2+uTime*.12)-.42)*3.2,3.); c+=gl*gl*(.035+.10*max(caus,0.))*uNave*smoothstep(-43.8,-41.,p.y)*smoothstep(-1.6,-4.,p.y)*smoothstep(2.7,1.6,abs(p.x)); }
 gl_FragColor=vec4(fogged(c,d),1.); }`;
export const SHAFT_V = `attribute vec3 iCol; varying vec2 vUv; varying vec3 vC,vW; void main(){ ${INST} vUv=uv; 
#ifdef USE_INSTANCING
 vC=iCol;
#else
 vC=vec3(1.);
#endif
 vec4 w=M*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
export const SHAFT_F = COMMON + `varying vec2 vUv; varying vec3 vC,vW; uniform float uTime,uGain; void main(){ float s=.45+.55*fbm(vec2(vUv.y*9.+vW.z*.7,uTime*.05)); float a=smoothstep(0.,.22,vUv.y)*smoothstep(1.,.78,vUv.y)*pow(1.-vUv.x,1.6)*smoothstep(0.,.06,vUv.x); float n=smoothstep(.5,4.,distance(cameraPosition,vW)); gl_FragColor=vec4(vC*a*s*uGain*n,1.); }`;
export const BEAM_F = COMMON + `varying vec2 vUv; varying vec3 vC,vW; uniform float uTime,uGain; void main(){ float a=pow(1.-vUv.x,1.4)*smoothstep(0.,.25,vUv.y)*smoothstep(1.,.75,vUv.y)*(.6+.4*fbm(vec2(vUv.y*7.,vUv.x*3.-uTime*.25))); a*=smoothstep(.4,3.,distance(cameraPosition,vW)); gl_FragColor=vec4(vC*a*uGain,1.);}`;
// 長廊盡頭的放映機光：核心、光暈與緩慢轉動的放射光
export const PROJ_F = COMMON + `varying vec2 vUv; varying vec3 vW; uniform float uTime,uGain,uNear,uFar,uCore; uniform vec3 uTint; void main(){ vec2 p=(vUv-.5)*2.; float r=length(p),a=atan(p.y,p.x);
 float ray=.55*vn(vec2(a*5.+uTime*.10,r*1.2-uTime*.05)+31.)+.45*vn(vec2(a*13.-uTime*.07,r*2.)+77.); float halo=exp(-r*3.4)*(.55+.9*ray)+exp(-r*r*uCore)*1.5+.10*(1.-r); halo*=smoothstep(1.,.55,r)*(.94+.06*sin(uTime*21.)*sin(uTime*7.3));
 float d=distance(cameraPosition,vW); halo*=smoothstep(uNear,uFar,d); gl_FragColor=vec4(uTint*halo*uGain,1.); }`;
export const RAIN_V = `attribute vec3 iP; uniform float uTime; uniform vec3 uCam; varying float vA; varying vec2 vUv; void main(){ vUv=uv; vec3 b=vec3(30.,16.,30.); vec3 p=iP*b; p.y=mod(p.y-uTime*(13.+iP.x*5.),b.y); p.xz=mod(p.xz-uCam.xz,b.xz)-b.xz*.5+uCam.xz; vec3 c=vec3(p.x,p.y,p.z); vec3 f=normalize(vec3(uCam.x-c.x,0.,uCam.z-c.z)); vec3 r=vec3(f.z,0.,-f.x); float d=distance(uCam,c); vec3 w=c+r*position.x*(.006+.0009*d)+vec3(.05,1.,.02)*position.y*.62; vA=smoothstep(.7,2.4,d)*step(1.2,c.z)*smoothstep(16.,9.,d); gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`;
export const RAIN_F = `precision highp float; varying float vA; varying vec2 vUv; void main(){ float a=vA*(1.-abs(vUv.x*2.-1.))*vUv.y*(1.-vUv.y)*4.; gl_FragColor=vec4(vec3(.62,.72,.92)*a*.20,1.); }`;
export const DUST_V = `attribute float aR; uniform float uTime,uPx; uniform vec3 uCam; varying float vA; void main(){ vec3 b=vec3(12.,9.,16.); vec3 p=position*b; p.x+=sin(uTime*.12+aR*40.)*.5; p.y+=sin(uTime*.09+aR*70.)*.5; p=mod(p-uCam,b)-b*.5+uCam; p.y=max(p.y,.1); vec4 m=viewMatrix*vec4(p,1.); float d=-m.z; vA=smoothstep(.4,1.6,d)*smoothstep(8.,3.,d)*(.35+.65*sin(uTime*.6+aR*90.)*sin(uTime*.6+aR*90.)); gl_PointSize=min(uPx*(.010+.014*aR)/max(d,.2),7.); gl_Position=projectionMatrix*m; }`;
export const DUST_F = `precision highp float; varying float vA; uniform vec3 uCol; void main(){ float r=length(gl_PointCoord-.5); gl_FragColor=vec4(uCol*vA*smoothstep(.5,.0,r),1.); }`;
export const CITY_V = `varying vec3 vW,vL,vN; varying float vI; void main(){ ${INST} vL=position; vN=normal; vI=float(gl_InstanceID); vec4 w=M*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
export const CITY_F = COMMON + `varying vec3 vW,vL,vN; varying float vI; void main(){ vec3 c=vec3(.010,.014,.022); if(abs(vN.y)<.5){ vec2 q=vec2(abs(vN.x)>.5?vW.z:vW.x,vW.y)/vec2(1.15,1.5); vec2 i=floor(q),f=fract(q); float on=step(.80,h21(i+vI*3.7)); float w=step(.18,f.x)*step(f.x,.82)*step(.25,f.y)*step(f.y,.72); vec3 t=mix(vec3(1.,.62,.28),vec3(.55,.75,1.),step(.8,h21(i+9.+vI))); c+=t*on*w*.55; } gl_FragColor=vec4(fogged(c,distance(cameraPosition,vW)*.55),1.); }`;
export const SKY_F = COMMON + `varying vec3 vL; uniform float uTime; void main(){ vec3 d=normalize(vL); float y=max(d.y,0.); vec3 c=mix(vec3(.050,.070,.115),vec3(.006,.010,.022),pow(y,.45)); vec2 p=d.xz/(d.y+.18)*1.3; float n=fbm(p+uTime*.008); c+=vec3(.055,.070,.105)*smoothstep(.36,.75,n)*smoothstep(0.,.25,y); c+=vec3(.16,.09,.05)*exp(-y*9.)*.55; gl_FragColor=vec4(c,1.); }`;
export const POST = { uniforms: { tDiffuse: { value: null }, uTime: { value: 0 }, uFlash: { value: 0 }, uFlashCol: { value: null }, uKick: { value: 0 }, uAsp: { value: 1 }, uExp: { value: 1 } },
  vertexShader: `varying vec2 vUv; void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`,
  fragmentShader: `precision highp float; varying vec2 vUv; uniform sampler2D tDiffuse; uniform float uTime,uFlash,uKick,uAsp,uExp; uniform vec3 uFlashCol;
  vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
  void main(){ vec2 d=vUv-.5; float r2=dot(d*vec2(uAsp,1.),d*vec2(uAsp,1.)); vec2 s=d*(.0016+.012*uKick)*(.4+r2*2.); vec3 c=vec3(0.);
   if(uKick>.01){ for(int i=0;i<8;i++){ float k=float(i)/8.; vec2 o=vUv-d*k*uKick*.10; c+=vec3(texture2D(tDiffuse,o-s).r,texture2D(tDiffuse,o).g,texture2D(tDiffuse,o+s).b); } c/=8.; }
   else c=vec3(texture2D(tDiffuse,vUv-s).r,texture2D(tDiffuse,vUv).g,texture2D(tDiffuse,vUv+s).b);
   c*=uExp*(1.-r2*.62); c=mix(c,uFlashCol*2.2,uFlash); c=aces(c); c=mix(c,smoothstep(0.,1.,c),.22); c=pow(c,vec3(1./2.2));
   float n=fract(sin(dot(gl_FragCoord.xy+mod(uTime,10.)*61.,vec2(12.9898,78.233)))*43758.5453); c+=(n-.5)*.028; gl_FragColor=vec4(c,1.); }` };

export const CLEAN = { uniforms: { tDiffuse: { value: null } }, vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
 fragmentShader: `varying vec2 vUv; uniform sampler2D tDiffuse; bool bad(vec3 c){ uvec3 b=floatBitsToUint(c)&uvec3(0x7f800000u); return b.x==0x7f800000u||b.y==0x7f800000u||b.z==0x7f800000u; }
 void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec3 c=texelFetch(tDiffuse,p,0).rgb; if(bad(c)){ vec3 s=vec3(0.); float n=0.; for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++){ vec3 t=texelFetch(tDiffuse,clamp(p+ivec2(x,y),ivec2(0),textureSize(tDiffuse,0)-1),0).rgb; if(!bad(t)){s+=clamp(t,0.,60.);n+=1.;} } c=n>0.?s/n:vec3(0.); } gl_FragColor=vec4(clamp(c,0.,60.),1.); }` };
