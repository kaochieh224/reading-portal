// 抵達過場沿一張可展開的街區走。移動距離、樓高和覆紙進度只取決於秒數。
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, uv, vec2, vec3, vec4, float, min, max, mix, normalize, dot, abs, pow,
  exp, length, floor, fract, sin, step, clamp, smoothstep, reflect, screenUV, positionGeometry, positionWorld,
  normalWorld, cameraPosition, positionLocal } from 'three/tsl';
import { V } from './path.js';
import { basic, printInk } from './materials.js';
import { Parts, T, X, Y, group, instances, batch } from './fabrication.js';
import { jade, rim, ink, white, skyline } from './city.js';
import { rain, linen } from './weather.js';
import { casement, compressor } from './tenements.js';

const { PI, cos, sin: wave } = Math, sides = [-1,1];
const palette = [0x3a5145,0x796947,0x506250,0x968968,0x2c3c31,0x3f5244];
const slate=0x7a8571, gateScale=.286;
const L = 12, ARC = 12*L;

// 積分切向量，弧度為零時回到平面。內外兩段延長線跟著端點。
function curl(s, a) {
  if (s < 0 || a < .00001) return V(0,0,-s);
  const r = ARC/a, t = Math.min(s,ARC)/r;
  return V(0,r*(1-cos(t)),-r*wave(t)).addScaledVector(V(0,wave(a),-cos(a)),Math.max(0,s-ARC));
}

function architecture(b, rnd, side, j, near) {
  let x0 = 0, edge;
  for (let i=0;i<5;i++) {
    const w = (2+Math.floor(3*rnd()))*3.25, h = 3*Math.floor(3+rnd()*5), d = 6.5+rnd()*2.52;
    const x = side*(x0+w/2), z=(rnd()-.5)*1.26, color = palette[Math.floor(6*rnd())];
    if(i===0)edge={h,w,d,z,x};
    const first=b.p.length/3;
    b.panel(x,h/2,z,w,h,d,color,1,.12);
    b.panel(x,h-.25,z,w+.82,.31,d+.48,ink);
    b.panel(x,h,z,w+.57,.32,d+.60,(i+j)%3 ? 0x464837:slate,3,.065);
    b.panel(x+side*.683,h+.72,z,w*.57,1.52,d*.69,color,1);
    b.panel(x+side*.683,h+1.51,z,w*.57+.32,.12,d*.69+.23,(i+j)%2?slate:jade);
    for(const v of sides) {
      b.panel(x+v*(w/2-.096),h+.486,z,.19,.697,d+.098,color,3);
      b.panel(x,h+.37,z+v*d*.495,w,.46,.135,ink,3);
      b.panel(x+v*(w/2-.096),h+.852,z,.214,.062,d+.142,rim);
    }
    if (i < 2 || near) {
      const px=side*x0;
      if(i===0) {
        // 地面層的遮簷與排水跟著樓翻轉，燈掛在桁架底下，照到進深不同的雨槽。
        b.with(T(0,0,z).multiply(Y(-side*PI/2)),()=>{
          const len=d-.64, half=len*.5, tube=side<0?0xc4e6c9:0xeab370;
          b.panel(0,2.67,.68,len,.11,1.437,ink);
          b.panel(0,2.695,1.391,len+.08,.192,.092,(j+17)%3?jade:slate);
          b.panel(0,.114,.324,len,.218,.757,0x403b2d);
          b.panel(.58,2.524,.969,2.481,.124,.178,ink);
          b.panel(.58,2.454,.969,2.362,.073,.096,tube,4);
          for(const s of sides) {
            const a=(half-.187)*s;
            b.panel(a,2.611,.658,.081,.083,1.447,rim);
            b.rod([a,2.562,1.301],[a,2.036,0],.038,ink,6);
          }
          if(!near) return;
          for(let r=1;r<8;r++) b.panel((r/8-.5)*len,2.598,.708,.045,.049,1.316,jade);
          for(const s of sides)b.panel(.58+s*1.196,2.479,.971,.066,.153,.134,0x524b37);
          const post=half+.092;
          b.tube([[post,.118,.49],[post,.263,.205],[post,2.4,.205],[post,2.698,1.364],
            [post,2.837,1.364],[post,3.123,.175],[post,h+.826,.175]],.089,0x524b39,0,7);
          for(let t=1;t<h;t+=3) {
            b.rod([post,t-.064,.205],[post,t+.019,.205],.108,0x7b7958,8);
            b.panel(post,t,.05,.171,.059,.193,ink);
          }
          // 一側窗頂穿回配電盒，另一側以金屬箍扣在簷底。
          b.tube([[-.618,2.544,.986],[-1.178,2.597,.956],[-1.466,2.587,.212],
            [-1.493,2.389,.065],[-2.049,2.283,.073],[-2.259,2.164,.068]],.021,ink,0,5);
          b.panel(-2.249,2.036,.094,.387,.437,.176,0x443b2e,0,.037);
          b.panel(-2.249,2.053,.187,.324,.343,.028,jade);
          b.panel(-2.249,2.117,.209,.164,.081,.012,0xa78047);
        });
      }
      // 轉過街角的山牆露出原有樓層。木踢腳、房門、氣窗和實際的進深跟著樓層抽長。
      if(i===0 && near) {
        for(let n=0;n<h/3;n++){
          const seed=n+j+36+(side>0?5:0), level=3*n;
          b.with(T(x,level,z+d*.5),()=>{
            b.panel(0,.121,.086,w,.197,.191,ink);
            b.panel(0,2.879,.104,w,.113,.219,0x9b865f);
            b.panel(0,1.073,.057,w,.054,.135,0x563e22);
            for(let a=1;a<w/3.25;a++) b.panel((a*3.25-w*.5),1.501,.085,.157,2.972,.179,ink);
            const bay=-side*(w*.5-1.625);
            if(n>0 && seed%3) {
              b.with(T(bay,1.627,.028),()=>casement(b,1.685,1.483,seed,seed%5===1,seed%4===0,true));
            } else {
              b.panel(bay,1.156,.094,1.407,2.312,.16,0x271911);
              b.panel(bay,1.126,.187,1.242,2.156,.044,seed%3?0x584529:jade);
              b.panel(bay,1.628,.22,.966,.677,.059,0xb59e6e,seed%4===1?9:8);
              b.panel(bay,.593,.21,.97,.74,.059,ink);
              for(const s of sides)b.panel(bay+.164*s,1.628,.256,.052,.698,.043,ink);
              b.rod([bay+.493,1.04,.171],[bay+.493,1.04,.303],.053,0xba824c,6);
            }
          });
          const a=z+(seed%2?1:-1)*d*.162;
          b.with(T(px,level+1.631,a).multiply(Y(-side*PI/2)),()=>{
            casement(b,1.623,1.285,seed+3,seed%5===0,seed%3===1,true);
            // 邊戶從側面露進畫面。內側紗簾在窗檯上方收束，外面另焊一道弧形鐵柵。
            for(const s of sides) b.sheet(7,6,(u,v)=>{
              const t=s<0?u:1-u;
              return [s*(.781-(.279+.048*s)*t*(1-.483*wave(v*PI))),
                1.227*(v-.5),.138+.013*wave(15*t+.24*v)];
            },.004,seed%2?0xbb9f6a:0x81503c,26,.36,1.226);
            for(let l=-3;l<=3;l++){
              const x=l*.228;
              b.tube([[x,-.626,.245],[x,-.271,.241],[x+.069,-.141,.243],[x+.079,.014,.243],
                [x,.139,.243],[x-.052,.21,.243],[x-.052,.316,.242],[x,.391,.241],[x,.626,.241]],.013,ink,0,5);
            }
            for(const yy of [-.276,.393]) b.panel(0,yy,.241,1.651,.032,.061,0x564e32);
          });
        }
      }
      for (let k=1;k<h/3;k++) {
        const width = k%3 ? d*.75 : d+.15;
        b.panel(px-side*.33,3*k,z,.95,.24,width,rim);
        b.panel(px-side*.65,3*k+.41,z,.17,.68,width,jade);
        b.panel(px-side*.65,3*k+.78,z,.22,.09,width,white);
        if (i===0 && k%2===1) b.panel(x,3*k,z+d/2,w,.17,.54,rim);
        if(i===0 && near) {
          const a=px-side*.694, v=z+width*(.296+.027*((j+k+side+9)%3));
          b.with(T(a-side*.028,3*k+.546,v).multiply(Y(-side*PI/2)),()=>{
            const model=(j+k+(side===1 ? 2:0)+6)%4;
            if (model<2) compressor(b,0,0,0,true);
            else if (model===2) {
              b.panel(0,0,.273,.991,.598,.568,rim,0,.034);
              b.panel(0,0,.559,.872,.456,.043,ink);
              for(let n=-3;n<=3;n++) b.panel(0,n*.063,.591,.864,.024,.057,slate);
              for(const d of sides) b.panel(d*.31,-.348,.247,.114,.096,.598,ink);
            } else return;
            for (const d of sides) b.rod([d*.31,-.362,.56],[d*.31,-.546,-.51],.037,slate);
            b.rod([-.436,-.152,.213],[-.583,-.152,.213],.036,ink);
            b.rod([-.583,-.152,.213],[-.583,-.556,.213],.036,ink);
            b.tube([[-.417,.173,.291],[-.527,.171,.309],[-.588,.068,.317],
              [-.692,-.016,.168],[-.705,-.077,-.174],[-.706,-.591,-.253]],.017,0x251f16,0,6);
            for(const p of sides){
              b.panel(.314*p,-.411,.286,.073,.066,.683,0x665743);
              b.panel(.314*p,-.511,.004,.081,.257,.067,0x373d28);
              for(const x of sides) b.panel(.314*p+x*.047,-.408,.502,.052,.067,.061,0xb79758);
            }
          });
          const count=Math.ceil(width/.413);
          for(let l=0;l<=count;l++) b.panel(a,3*k+1.111,z+(l/count-.5)*width*.864,.067,.67,.043,rim);
          b.panel(a,3*k+1.426,z,.112,.065,width*.878,slate);
        }
      }
      for (const f of sides) b.panel(px,h/2,z+f*(d/2-.32),.37,h,.32,ink);
      if ((i+j)%2===0) {
        b.turn(x-side*w*.31,h+.18,z,[[.78,0],[.79,1.9],[.74,2.02],[.41,2.2],[0,2.2]],rim,12);
        b.turn(x-side*w*.31,h+1.71,z,[[.77,0],[.84,.02],[.84,.13],[.77,.14]],jade,12);
      }
    }
    // 以原來的相對樓高修飾梯間陰影，整幢伸長時簷板和窗格一起升高。
    for(let v=first;v<b.p.length/3;v++) {
      b.lm[v*2]=b.p[v*3+1]/h;
      b.lm[v*2+1]=1+i*.18;
    }
    x0 += w+1.45+rnd()*1.9;
  }
  return edge;
}

// 這一段和即將離開鏡頭的街道有各自的縮尺。每面七排、二十層，各戶窗台都能相互遮擋。
function jaws(scene, mat, ctx, k) {
  const doors=[], high=ctx.Q>0, rnd=ctx.KIT.rnd(572), families = [];
  // 共享幾何，不逐扇複製整排格柵。兩種窗寬、不同開度、雨遮與防盜窗。
  for(let i=0;i<12;i++) {
    k.defer(()=>{
      const b=new Parts(false);
      casement(b,i%4===0?1.63:2.118,i%3===0?1.36:1.631,i+21,i===8,high||i%4===1,true);
      // 同一扇窗和紗簾共用實例，側簾留一道斜口。
      if(high && i%3!==2)for(const d of sides) {
        const width=i%4===0?1.63:2.118,height=i%3===0?1.36:1.631;
        b.sheet(8,4,(u,v)=>{
          const a=d>0?1-u:u, gather=1-.339*wave(v*PI);
          return [d*width*(.49-a*(d>0?.233:.171)*gather),height*(v-.5)*.973,
            .144+.011*wave(a*19+i+v*.72)];
        },.008,i%2?0x96302a:0xdbb483,26,.42,height);
      }
      families.push(b.geometry());
    });
  }
  for(const d of sides) {
    const m=group(scene,null,'即將相接的立面'), anchor=V(), windows=Array.from({length:12},()=>[]);
    doors.push({m,d,anchor});
    for (let i=0;i<7;i++) {
      k.defer(()=>{
        const b=new Parts(false);
        const advance=i*6.32, x=d*(advance+3.25);
        const z=i===0 ? 0:-i*.78+(i%3===2 ? 1.19 : 0)+rnd()*1.07;
        const h=60, color=palette[(i*5+2+(d<0?1:0))%6];
        b.panel(x,0,z-4.18,6.35,h,8.36,color,3,.115);
        for(let j=-10;j<10;j++) {
          const y=j*3, choice=rnd(), balcony=choice>.39;
          const span=choice>.72 ? 5.973:2.937, mid=x+(span>5?0:j%2?1.424:-1.424);
          const depth=1.015+.37*rnd();
          const accent=palette[(j+21+i)%6];
          b.panel(x,y,z+.014,6.41,.183,.392,j%3?ink:rim);
          b.panel(x,y+.125,z+.142,6.39,.076,.161,accent);
          for(const sign of sides) {
            const px=x+sign*1.396;
            let index=Math.floor(rnd()*12);
            if(index===8 && (i+j)%4) index=(i+j+17)%8;
            windows[index].push(T(px,y+1.564,z+.058));
            if ((i===0 && high) || (i>0 && index%3===0))
              b.panel(px,y+.39,z+.177,2.24,.416,.176,index%2?ink:accent);
          }
          if (balcony) {
            const c=choice>.78 ? accent:jade;
            b.panel(mid,y,z+depth*.48,span+.093,.19,depth+.112,rim);
            b.panel(mid,y-.089,z+depth-.028,span+.13,.127,.156,ink);
            b.panel(mid,y+.339,z+depth,span,.491,.16,c,3);
            b.panel(mid,y+.957,z+depth,span+.051,.077,.108,white);
            const count=high?Math.floor(span/.379):Math.floor(span/.71);
            for(let g=0;g<=count;g++)
              b.panel(mid+span*(g/count-.5),y+.742,z+depth,.046,.514,.079,rim);
            for(const q of sides) b.panel(mid+q*(span/2-.047),y+.505,z+depth/2,.103,.966,depth,accent);
            if (j%3===1 || j%4===0) {
              const px=mid+span*.266;
              b.panel(px,y+.697,z+depth+.229,.851,.653,.495,rim);
              b.panel(px-.081,y+.70,z+depth+.483,.521,.527,.056,ink);
              for(let f=-2;f<=2;f++) b.panel(px+.292,y+.71+f*.092,z+depth+.501,.146,.046,.066,slate);
            }
          }
          if (i===0) {
            b.panel(d*.127,y,z-2.25,.31,.193,5.19,rim);
            b.panel(d*.106,y+1.484,z-2.395,.167,2.744,4.81,accent,1);
          }
          if(high) {
            b.panel(d*(advance+.221),y+.3,z+.383,.296,.095,.509,ink);
            b.panel(d*(advance+.121),y+2.81,z+.207,.258,.144,.317,white);
          }
        }
        if(high && i<=4) {
          for(let r=0;r<4;r++) {
            const px=x+1.716*d+.042*r;
            b.tube(Array.from({length:39},(_,j)=>[px+.054*wave(r+j*.75),-30+j*60/38,
              z+.61+.316*wave(j*.694+r*.15)]),r===0?.036:.019,ink,0,4);
          }
          for(let j=-6;j<=6;j+=2) {
            b.tube(Array.from({length:15},(_,a)=>[x+(a/14-.5)*6.315,3*j+2.671-.277*wave(PI*a/14),z+.838+.116*wave(a*.771)]),.018,ink,0,4);
          }
        }
        b.panel(d*(advance+.099),0,z,.253,h,.51,ink,3);
        b.rod([d*(advance+.206),-30,z+.419],[d*(advance+.206),30,z+.419],.091,rim,10);
        b.panel(x,-.06,z+.121,.162,h,.342,i%2?slate:ink);
        if(i===2) {
          const y=d<0?4.37:2.186;
          b.rod([x,y,z+.22],[x,y,z+2.964],.096,rim);
          b.rod([x,y-1.16,z],[x,y,z+2.46],.081,ink);
          b.panel(x,y,z+2.91,.32,.316,.129,ink);
          anchor.set(x,y,z+2.942);
        }
        b.put(m,mat,'六公尺雙戶開間');
        if(i===6) windows.forEach((list,idx)=>{
          if(list.length) instances(m,families[idx],mat,list,'鐵窗與雨遮');
        });
      });
    }
  }
  return doors;
}

// 曬衣桿固定在兩排真實的窗間柱上。只讓拉繩伸縮，衣服維持原尺寸。
function joinedLine(gate,walls,mat,high) {
  const b=new Parts(false), steps=22, A=V(), B=V(), vec=V();
  const sag=.698, dip=x=>4*x*(x-1)*sag;
  for(let i=0;i<steps;i++) {
    const a=i/steps,bx=(i+1)/steps;
    b.rod([a*10,dip(a),0],[bx*10,dip(bx),0],.018,ink,7);
  }
  for(let j=0;j<(high ? 7:3);j++) {
    const lift=j<4 ? 2.153+j*.119 : -2.328-j*.078;
    const n=j%3===0?.017:.011;
    b.tube(Array.from({length:28},(_,i)=>{
      const a=i/27;
      return [a*10,lift+dip(a)*(.72+.31*(j%3))+a*(.326+.309*(j%2)),-.22-.042*j];
    }),n,0x0d120e,0,5);
    for(const x of [0,10]) b.rod([x,lift-.548,-.22-.042*j],[x,lift+.967,-.22-.042*j],.02,ink,5);
  }
  const wire=b.put(gate,mat,'橫越天隙的曬衣繩與電話纜線');
  const garments=[];
  const clips=[.04,.105,.167,.229,.273,.373,.419,.465,.506,.541,.624,.703,.761,.833,.912];
  for(let i=0;i<clips.length;i++) {
    const cloth=new Parts(false), x=clips[i];
    const up=i>8 || i===5 || i===1 || i===7;
    const t=i===8 ? .323:i%4===3 ? .351:.237, h=i%4===0 ? .499:i%3===0?.413:.304;
    cloth.with(X(up?PI:0),()=>{
      linen(cloth,[0xd4c8a8,0x806343,0xd1c4ad,0x594737,0xc3ae83][i%5],t,h,i===7 || i===8 ? 0:i%3,high);
      for(const d of sides) cloth.panel(d*t*.188,.012,0,.025,.071,.028,ink);
    });
    const m=cloth.put(gate,mat,'向兩側垂落的衣物');
    garments.push({x,m});
  }
  return t=>{
    for(let i=0;i<2;i++) {
      const {m,anchor}=walls[i];m.updateMatrix();
      (i?B:A).copy(anchor).applyMatrix4(m.matrix);
    }
    vec.subVectors(B,A);
    const n=Math.hypot(vec.x,vec.z);
    wire.position.copy(A);
    wire.rotation.set(0,-Math.atan2(vec.z,vec.x),Math.atan2(vec.y,n),'YXZ');
    wire.scale.x=vec.length()/10;
    // 公寓還在遠處時，衣物靠各自的曬衣桿，不會在整條街上方拉成一排白點。
    const reach=Math.min(1,10.6/n);
    for(const {x,m} of garments) {
      const f=x<.5 ? x*reach : 1-(1-x)*reach;
      m.position.set(f*10*wire.scale.x,dip(f),0).applyQuaternion(wire.quaternion).add(A);
      m.rotation.z=Math.atan2(vec.y+4*sag*(2*f-1),n);
      m.rotation.x=.17*wave(1.43*t+f*9.6)+.076*wave(2.41*t+f*12);
      m.rotation.y=.066*wave(t+f*31);
    }
  };
}

// 走到街頁外緣時，最後幾層樓和天空共用同一個取樣方向，避免在濃霧後切出一條亮縫。
function canopyAir(k,u,ray) {
  const patch=k.vapour(vec2(ray.x.add(ray.z.mul(.278)),ray.y.add(ray.x.mul(.325))).mul(2.6),u.clock);
  return vec3(.106,.164,.132).mul(ray.y.mul(.161).add(.722)).mul(patch.add(.43));
}

function material(kit,k,u) {
  const mat=basic();
  mat.colorNode=Fn(()=>{
    const eye=positionWorld.sub(cameraPosition).toVar(), dir=normalize(eye).toVar(), N=normalize(normalWorld);
    const data=attribute('coat','vec4'), tex=uv(), grain=texture(k.patina,tex.mul(.278)).rgb.toVar();
    const age=texture(k.patina,tex.mul(.074)).rgb.toVar(), lm=attribute('lm','vec2');
    const wall=texture(k.windowMap,tex.div(vec2(26,24))).rgb.toVar();
    const is=id=>step(abs(data.w.sub(id)),.25), front=is(1), ground=is(2), paper=is(12);
    const glass=is(8).add(is(9)),side=dot(eye,u.axis), right=smoothstep(-2.16,2.16,side);
    const cold=vec3(.41,1,.696), amber=vec3(1,.389,.085);
    const glow=mix(cold,amber,right), warm=mix(vec3(.56,.874,.704),vec3(1,.647,.356),right);
    const radial=abs(side).toVar(), location=vec2(side,dot(eye,u.up));
    const group=floor(location.mul(vec2(1.12,1.03)));
    const roomTone=fract(sin(dot(floor(location.mul(vec2(.31,.48))),vec2(17.563,2.471))).mul(177.8));
    const id=fract(sin(dot(group,vec2(6.351,31.81))).mul(2883.2));
    const face=dot(N,normalize(vec3(-.53,.78,.39))).mul(.47).add(.54);
    const lit=mix(float(1),smoothstep(-.18,.875,lm.x).mul(.66).add(.28),step(.5,lm.y));
    const n=normalize(N.add(grain.gb.sub(.5).xyx.mul(.108)));
    const fresnel=pow(clamp(abs(dot(n,dir)).oneMinus(),0,1),4);
    const spec=k.env(reflect(dir,n),float(.38));
    const lower=smoothstep(.36,.376,fract(tex.y.div(3).add(.5)));
    const cut=fract(floor(uv().y.div(3)).mul(.327).add(floor(uv().x.div(6)).mul(.272)));
    const print=printInk(k.paper,tex,cut.mul(3.8));
    const rough=grain.b.mul(.41).add(.683).mul(age.g.mul(.66).add(.666));
    const body=mix(data.rgb,data.rgb.mul(.77).add(vec3(.126,.102,.063)).mul(lower.add(.427)),is(3));
    const tint=mix(body,print,paper.add(is(3).mul(step(.61,cut)).mul(.63)));
    const base=tint.mul(rough).mul(lit).mul(face.mul(.94).add(.071))
      .mul(mix(float(1),wall.r.mul(wall.r).add(.047),front)).toVar();
    base.addAssign(spec.mul(fresnel.mul(.142).add(.03)).mul(grain.g));
    const ripple=grain.g.mul(.853).add(age.r.mul(.597));
    const band=exp(abs(abs(tex.x).sub(2.45).add(grain.b.mul(.946)).sub(.418)).mul(-1.55));
    const long=sin(tex.y.add(grain.g.mul(2.74)).mul(1.047)).mul(.48).add(.52);
    const breakUp=texture(k.patina,tex.mul(vec2(.427,1.534))).rgb.toVar();
    const pools=sin(tex.y.mul(.524).add(breakUp.b.mul(1.448)).add(tex.x.mul(.178))).mul(.44).add(.56);
    const spread=exp(abs(abs(tex.x).sub(4.963).add(grain.b.mul(1.667)).add(breakUp.r.mul(1.321))).mul(-.714));
    const gutterGlow=mix(vec3(.347,.709,.537),vec3(1,.416,.119),smoothstep(-1.125,1.125,tex.x));
    const reflected=glow.mul(band).mul(long).mul(ripple.mul(.442)).mul(u.rooms)
      .add(gutterGlow.mul(spread).mul(pools).mul(breakUp.g.mul(1.322).add(.147)).mul(.588));
    const wet=smoothstep(.433,.696,grain.g.add(age.g.mul(.31))).mul(.873).add(.152);
    const damp=vec3(.019,.032,.025).mul(ripple).add(reflected.mul(wet))
      .add(vec3(.137,.181,.154).mul(wet).mul(smoothstep(.5,.699,grain.b)).mul(ripple))
      .add(spec.mul(age.r).mul(.073)).mul(breakUp.b.mul(.76).add(.502)).mul(smoothstep(.281,.74,breakUp.g.mul(.717).add(grain.g.mul(.373))).mul(.43).add(.39));
    base.assign(mix(base,damp,ground));
    base.mulAssign(mix(vec3(.757,.912,.762),warm,u.rooms).mul(1.087));
    const glassLight=smoothstep(.63,.86,grain.g).mul(.147).add(sin(uv().x.mul(28)).mul(.057)).add(.78);
    const occupancy=step(.384,id).mul(id.mul(1.3).add(.29)).add(is(9).mul(.65));
    // 近窗用整格玻璃自己的 UV，避免一道水平的亮暗界線切進視野。
    const edgePane=smoothstep(.09,.81,abs(tex.x)).oneMinus().mul(.43).add(.46)
      .mul(smoothstep(.168,.741,abs(tex.y.sub(.106))).oneMinus().mul(.61).add(.426));
    const nearby=step(.51,lm.y);
    const luminance=mix(occupancy.mul(roomTone.mul(.948).add(.491)),edgePane,nearby);
    const lamp=luminance.mul(u.rooms).add(.026).mul(glassLight);
    base.addAssign(glow.mul(lamp).mul(glass).mul(2.13));
    const velvet=mix(data.rgb.mul(vec3(.081,.34,.267)),data.rgb.mul(vec3(1.201,.346,.138)),right);
    base.assign(mix(base,velvet.mul(lamp.add(.38)).mul(face.mul(.849).add(.286)),is(26)));
    base.addAssign(glow.mul(.096).mul(u.rooms).mul(age.r).mul(fresnel.add(.41)).mul(is(3)));
    base.addAssign(glow.mul(front).mul(wall.g).mul(step(.86,id)).mul(u.lamps.add(.34)).mul(1.79));
    base.assign(mix(base,data.rgb.mul(face.mul(.64).add(.697)).mul(rough),is(6)));
    // 每道牆的舊色從受潮處剝開，沿樓層捲走，下一層留下不同的紙花。
    const stepY=floor(tex.y.mul(3.47)).mul(.0052);
    const seed=fract(sin(floor(tex.x.div(.65)).mul(5.39)).mul(357.4));
    const edge=u.flow.sub(seed.mul(.11).add(age.r.mul(.26)).add(stepY).add(.618)).toVar();
    const tear=smoothstep(-.024,.039,edge.add(grain.b.mul(.08)));
    // 拆過的住戶留下完整一面牆。壁紙穿過舊框印，旁邊仍看得出上下兩色的舊漆。
    const remnant=step(.549,cut).mul(.84).add(.062);
    const repaint=mix(data.rgb.mul(vec3(.454,.713,.498)),vec3(.331,.361,.25),lower.mul(.62));
    const old=mix(tint.mul(vec3(.55,.628,.51)),mix(repaint,print,remnant).mul(rough),front);
    const source=u.from(dir).toVar(), dest=kit.to(dir).toVar();
    const relief=face.mul(.667).add(.237).mul(rough).mul(lit.mul(.603).add(.33));
    const prior=source.mul(.026).add(old.mul(.893).mul(relief))
      .mul(mix(float(1),wall.r.mul(.798).add(.198),front)).toVar();
    prior.addAssign(spec.mul(grain.g.mul(.219)).mul(fresnel.mul(.293).add(.063)));
    prior.addAssign(glow.mul(glass).mul(age.r).mul(id.mul(1.406).add(.42)));
    const color=mix(prior,base,tear).mul(exp(abs(edge).mul(-32)).mul(-.54).add(1)).toVar();
    color.assign(mix(color,damp,ground));
    color.addAssign(data.rgb.mul(is(4)).mul(2.66));
    const tide=texture(k.patina,vec2(location.x.mul(.052).add(u.clock.mul(.1)),location.y.mul(.13))).r;
    // 遠霧採樣到巷道中段為止。遠樓再遠，霧團也不會縮成貼在牆上的細斑。
    const half=location.mul(min(float(1),float(23).div(max(.01,length(eye)))));
    const cloud=k.vapour(half.mul(vec2(.073,.127)).add(dir.xy.mul(.976)),u.clock);
    const bank=tide.mul(.339).add(cloud.mul(1.276)).add(.172).mul(smoothstep(7,35,length(eye))).mul(u.rooms.mul(.566).add(.434));
    const fog=exp(length(eye).mul(bank.mul(-.0117).sub(.0107)));
    const air=mix(vec3(.043,.099,.082),vec3(.148,.106,.056),right.mul(u.rooms).mul(.841));
    const pool=exp(radial.mul(-.437)).mul(bank);
    color.assign(mix(air,color,fog));
    const headroom=cloud.mul(.078).add(.016).mul(bank).mul(u.rooms.oneMinus());
    color.addAssign(mix(vec3(.297,.498,.393),glow,.239).mul(headroom));
    color.addAssign(glow.mul(bank).mul(lamp).mul(glass).mul(.447));
    color.addAssign(mix(vec3(.376,.549,.473),glow,u.rooms).mul(pool).mul(.058));
    const crossing=exp(abs(location.y.sub(location.x.mul(.47)).add(1.74)).mul(-.813));
    const rays=cloud.mul(crossing.mul(.163).add(.123)).add(.028);
    color.addAssign(mix(vec3(.531,.711,.541),glow,.37).mul(exp(radial.mul(-.687))).mul(u.slit).mul(rays).mul(is(6).oneMinus()));
    // 波峰從高處沿受潮的漆牆往下拖。先穿過窗台，再流到濕街兩側。
    const vertical=clamp(uv().y.mul(.032),-.38,1.61);
    const spill=u.clock.sub(4.944).mul(.793).add(vertical).add(grain.g.mul(.132)).add(age.b.mul(.357));
    const sheet=exp(abs(spill.sub(1.36)).mul(-9.784)).mul(front.add(is(3))).mul(age.r.mul(.977).add(.277));
    color.addAssign(cold.mul(sheet).mul(.487));
    const wipe=smoothstep(seed.mul(.12),seed.mul(.12).add(.27),u.grow.sub(screenUV.y.oneMinus().mul(.52)));
    const reveal=smoothstep(.024,.057,u.release.sub(abs(screenUV.x.sub(.5))).sub(seed.mul(.09)));
    const beyond=smoothstep(71,158,length(eye)).mul(u.rooms.oneMinus());
    const far=mix(mix(source,dest,kit.u.k),canopyAir(k,u,dir),u.light);
    return mix(mix(source,mix(color,far,beyond),wipe),dest,reveal);
  })();
  return mat;
}

// 捲起的一條紙有正反印色、連續曲面和裁口。各條從不同樓層往上剝。
function rolling(walls,mat,high) {
  const b=new Parts(false), rows=high?12:7;
  b.sheet(2,rows,(u,v)=>{
    const a=Math.max(0,v-.367)*6.17;
    return [(u-.5)*.936,v<.367?(v-.367)*2.85:.416*wave(a),.416*(1-cos(a))+.037*wave(u*PI)];
  },.012,white,12,.936,2.85,0x8b7957,0);
  const count=high?35:22, geo=b.geometry();
  const bands=walls.map(({m})=>instances(m,geo,mat,Array.from({length:count},()=>T(0,0,0)),'沿樓層掀起的舊紙'));
  const rotation=new THREE.Matrix4();
  bands.forEach(m=>m.frustumCulled=false);
  return t=>{
    for(let j=0;j<2;j++){
      const m=bands[j]; m.visible=t>5.05 && t<7.012;
      if(!m.visible)continue;
      for(let i=0;i<count;i++){
        const x=i*.932+.719;
        const a=wave(i*16.731+j)*.061 + (t-5.19)/1.57;
        const v=Math.max(0,Math.min(1,a));
        const r=Math.max(.001,wave(PI*v));
        rotation.makeScale(1,r*1.43,r*.85);
        rotation.setPosition(sides[j]*x,(v-.5)*54,.157+r*.27-.764*Math.floor(x/6.32));
        m.setMatrixAt(i,rotation);
      }
      m.instanceMatrix.needsUpdate=true;
    }
  };
}


// 兩排窗後面還有一條街。兩片屋頂都朝向中間的霧帶，一層在後、一層在前。
// 近排隨合攏前進，能從雨棚、天線和水管的縫隙裡望進遠處的一排窗。
function canyon(k,u,gate,high) {
  const set=group(gate,null,'縫裡的上下兩城');
  const mist=basic({transparent:true,depthWrite:true});
  mist.colorNode=Fn(()=>{
    const type=attribute('coat','vec4').w, facing=dot(normalize(normalWorld),u.axis);
    const q=screenUV.sub(.5).mul(vec2(8.29,2.76)).toVar();
    const curls=k.vapour(q,u.clock).toVar();
    const ray=exp(abs(q.y.add(q.x.mul(1.76)).sub(.241)).mul(-3.979));
    const streak=ray.mul(curls).mul(.58);
    const luminance=exp(abs(q.y.sub(.256)).mul(-1.258)).mul(.419).add(curls.mul(.389)).add(.121);
    const air=mix(vec3(.081,.139,.105),vec3(.538,.688,.513),luminance.add(streak));
    const sky=step(8.5,type), wall=step(abs(type.sub(1)),.25);
    const tex=uv().div(vec2(3.25,3)).toVar();
    const bay=texture(k.windowMap,tex.mul(.125)).rgb.toVar();
    const light=fract(sin(dot(floor(tex),vec2(.853,5.178))).mul(43.83));
    const glow=mix(vec3(.507,.86,.673),vec3(1,.451,.141),step(.941,light));
    const windows=glow.mul(bay.g).mul(wall).mul(step(.871,light));
    const stucco=vec3(.048,.091,.071).mul(mix(float(.771),bay.r,wall)).mul(facing.mul(.492).add(1.186));
    const dist=length(positionWorld.sub(cameraPosition));
    const mid=smoothstep(10.99,14.57,dist).mul(.566).add(.061);
    const fog=mid.add(curls.mul(.127)).add(streak).clamp(.071,.902);
    return mix(mix(stucco.add(windows.mul(1.106)),air,fog),air,sky);
  })();
  mist.opacityNode = u.slit.mul(smoothstep(.039,.089,abs(screenUV.x.sub(.5))).oneMinus());
  const sky=new Parts(false);
  sky.panel(0,0,-14.868,7,48,.113,rim,9);
  sky.put(set,mist,'縫底的雨霧').renderOrder=1;
  for(const sign of sides) for(const idx of [0,1]) {
    const b=new Parts(false);
    const rear=idx===0, zoom=rear?.071:.106;
    const n=rear?sign===1?37:33:sign===1?25:24;
    const x=rear?sign*2.67:-sign*5.988;
    skyline(b,x,0,n,rear?4:2,high);
    const m=b.put(set,mist,'縫底的屋脊');
    m.position.set(0,-sign*(rear?8.72:9.86),rear?-13.726:-11.953);
    m.scale.setScalar(zoom);
    if(sign<0)m.rotation.z=PI;
    m.position.x=sign<0?2*x*zoom:0;
    m.renderOrder=rear?2:3;
  }
  return set;
}

export function transit(ctx, k, queue) {
  // 第 5.725 秒才第一次套用本世界的調色。載入時先用四個像素寬的離屏目標試畫，
  // 避免首次轉向時才編譯全螢幕材質。共用主畫面的附件一律還原。
  if(ctx.renderer && ctx.world?.post) {
    const r=ctx.renderer, target=r.getRenderTarget(), face=r.getActiveCubeFace(), mip=r.getActiveMipmapLevel();
    const rt=new THREE.RenderTarget(4,4,{depthBuffer:false});
    try { r.setRenderTarget(rt); ctx.world.post.render(); }
    finally { r.setRenderTarget(target,face,mip); rt.dispose(); }
  }
  const { KIT, src, dst } = ctx, scene = new THREE.Scene(), S = KIT.smooth, rnd = KIT.rnd(511);
  // 六面環境圖不含出發地的螢幕空間光束。從共用 grade 的輸入保留最後一格 HDR，
  // 隨第一段街道淡回環境圖，不把會動的出發地假設成某種固定顏色。
  const trail=uniform(0), bridge=uniform(0), image=new THREE.RenderTarget(2,2,{type:THREE.HalfFloatType,depthBuffer:false});
  const copies=new Map();
  let previous=false;
  // 主站的 TAA 交替寫入兩張貼圖。兩個來源各用固定取樣器，進、出場共用一個靜態畫格。
  // 只有在拍立方體前才需要紙縫的遮蔽，避免離開的兩秒逐格重新綁定歷史貼圖。
  function snapshot(arriving) {
    const r=ctx.renderer, input=k.last.frame?.value, source=input?.image;
    if(!r || !source || source.width<=4 || source.height<=4) return false;
    const factor=Math.min(1,2048/Math.max(source.width,source.height));
    image.setSize(Math.floor(source.width*factor),Math.floor(source.height*factor));
    bridge.value=arriving && ctx.X.PU.vol.value>0 ? 1 : 0;
    let copy=copies.get(input);
    if(!copy) {
      copy=new THREE.QuadMesh(basic({depthTest:false,depthWrite:false}));
      const srcColor=texture(input,screenUV).rgb;
      const toned=srcColor.mul(vec3(1.057,1.122,1.163)).add(vec3(.00016,.00043,.00079));
      copy.material.colorNode=mix(srcColor,toned,bridge);
      copies.set(input,copy);
    }
    const prior=r.getRenderTarget(), face=r.getActiveCubeFace(), level=r.getActiveMipmapLevel();
    try {
      r.setRenderTarget(image);
      copy.render(r);
      return true;
    } finally { r.setRenderTarget(prior,face,level); }
  }
  k.last.image=image.texture;
  k.last.snapshot=snapshot;
  const kit = KIT.makeTransit({ scene, src, dst, begin(){previous=snapshot(true);}, frame,
    dispose(){
      image.dispose();
      for(const q of copies.values()) q.material.dispose();
      copies.clear();
    } });
  scene.onAfterRender=renderer=>{
    k.depthPitch(renderer);
    // 轉向時有整片掠射角的路面。近垂直俯看時降低半解析度遮蔽，靜止看兩面牆時恢復。
    // 共用引擎在每格穿越前後保存並還原 ao。不要在載入、編譯或其他世界走這條支線。
    if(kit.st.on && ctx.Q && renderer.getRenderTarget()?.depthTexture)
      ctx.X.PU.ao.value*=.105+.682*u.slit.value;
  };
  const u = { from:d=>mix(kit.from(d),texture(image.texture,screenUV).rgb,trail), flow:uniform(0), lamps:uniform(0), grow:uniform(0), release:uniform(0), light:uniform(0),
    rooms:uniform(0), axis:uniform(V(1,0,0)), up:uniform(V(0,1,0)),
    clock:uniform(0), rain:uniform(0), slit:uniform(0) };
  const space = group(scene), city = group(space), gate = group(space);
  const mat = material(kit,k,u), segments = [];
  batch(mat);
  // 街頁轉過頭頂時，簷口和內側山牆各有一道紙浪，隨著該棟樓伸長。
  const curled=new Parts(false);
  curled.sheet(3,11,(u,v)=>{
    const a=Math.max(0,v-.286)*7.16;
    return [u-.5,v<.286?(v-.286)*5.72:.418*wave(a),.418*(1-cos(a))+.076*v*wave(9*u)];
  },.016,white,12,1,3.6,0xba9465,3);
  const paperGeometry=curled.geometry(), scratch=new THREE.Matrix4();
  const drift=(m,edge,side)=>{
    if(!edge)return;
    const count=ctx.Q?9:6;
    const roll=instances(m,paperGeometry,mat,Array.from({length:2*count},()=>T(0,0,0)),'抽高時掀開的漆和紙');
    roll.frustumCulled=false;
    return (t,ph)=>{
      const {x,w,h,d,z}=edge;
      roll.visible=t>4.995 && t<6.934;
      if(!roll.visible)return;
      for(let i=0;i<2*count;i++){
        const f=(i%count+.5)/count-.5, v=S(4.865+.34*ph,6.461+.342*ph,t+wave(6.987*i+ph*5)*.099);
        const r=Math.max(.0004,wave(PI*v)**.638);
        if(i<count) {
          scratch.makeRotationY(-side*PI/2).scale({x:d/count,y:r,z:r});
          scratch.setPosition(-side*(.147+.531*r),v*h,z+f*d);
        }else{
          scratch.makeScale(w/count,r,r);
          scratch.setPosition(x+f*w,v*h,z+d/2+.099+.12*r);
        }
        roll.setMatrixAt(i,scratch);
      }
      roll.instanceMatrix.needsUpdate=true;
    };
  };
  const ray = normalize(positionGeometry);
  kit.backdrop.material.colorNode=mix(mix(u.from(ray),kit.to(ray),kit.u.k),
    canopyAir(k,u,ray),u.light);
  // 按固定種子和街段順序建置。拍攝目的地前，world.tick 會補齊尚未完成的街段。
  for (let i=-6;i<19;i++) k.defer(() => {
    const page=group(city), floor=new Parts(false), layers=[];
    floor.panel(0,-.36,0,132,.72,12.23,ink,2);
    // 以街道里程接續水痕，街頁翹起時仍沿著同一條溼路。
    for(let j=0;j<floor.p.length/3;j++)floor.uv[j*2+1]+=(i+.5)*L;
    for(const side of sides) {
      // 濕街靠騎樓處積水，金屬邊溝分段，箅子的暗線對著立管底部。
      for(let g=0;g<6;g++){
        const z=g*2-5;
        floor.panel(side*4.12,.065,z,.517,.151,1.989,g===3?slate:0x525647);
        floor.panel(side*3.825,.02,z,.096,.051,1.989,0x423d30);
      }
      if(i>=-5&&i<=11) {
        for(const s of sides){
          floor.panel(side*3.885,.141,s*3.911,.371,.034,1.064,ink);
          if(!ctx.Q)continue;
          for(let r=0;r<12;r++)floor.panel(side*3.885,.159,s*3.911+(r-5.5)*.089,.352,.026,.035,0x514e3e);
        }
      }
      floor.panel(side*3.56,.011,0,.12,.026,12.06,0xbab58e);
      const b = new Parts(ctx.Q>0);
      const edge=architecture(b,rnd,side,i,i<7 && i>=-4 && ctx.Q);
      const m=b.put(page,mat,'扭轉的街屋');
      layers.push({m,side,ph:rnd(),slope:rnd()-.5,peel:i>=-1&&i<=9?drift(m,edge,side):null});
    }
    floor.put(page,mat,'捲起的地平線'); segments.push({i,page,layers});
  });
  const walls = jaws(gate,mat,ctx,k), wire = joinedLine(gate,walls,mat,ctx.Q>0);
  const seam=canyon(k,u,gate,ctx.Q>0);
  const rollPaper=rolling(walls,mat,ctx.Q>0);
  const rainField=rain(ctx,scene,u.clock,u.rain,ctx.Q ? 6400 : 2100);
  const turn = new THREE.Quaternion(), roll = new THREE.Quaternion(), axis=V(1,0,0), z=V(0,0,1);
  const rise = new THREE.Quaternion();
  function frame(t,dt,st,cam,bg) {
    if (dt > 0) queue.shift()?.();
    trail.value=previous ? 1-S(2.016,2.514,t) : 0;
    const hit=S(2,3.23,t), run=S(2.19,5.5,t), spin=S(3.25,5.79,t), bend=PI*S(2.32,5.19,t);
    const push=S(5,7,t), go=S(8,9.84,t), pulse=S(3.12,4.89,t)*(1-S(5.1,6.55,t));
    const coast=S(5.32,6.98,t), full=coast*(1-S(8.03,9.48,t));
    u.grow.value=hit;
    u.flow.value= .56*S(2.23,4.85,t)+.68*S(4.93,6.81,t);
    u.lamps.value=S(8,8.57,t);
    u.slit.value=S(6.73,6.97,t)*(1-S(8.04,8.35,t));
    u.light.value=.944*S(2.41,3.365,t)*(1-S(8.12,9.43,t));
    u.release.value=.71*S(8.51,9.94,t);
    u.rain.value=.117*full+.63*S(7.99,8.46,t)*(1-S(9.43,9.96,t)); u.clock.value=t;
    bg.k.value = S(4.45,7.0,t);
    space.visible=t>2 && t<9.97; rainField.visible=u.rain.value>.001;
    gate.visible=full>.0001;
    // 對準出發和抵達的光場，鏡頭相對街面再做俯仰和一次換邊。
    turn.slerpQuaternions(st.q0,st.q1,S(2.87,6.93,t));
    const s=-56+84*run+16*push+11*go, angle=bend*Math.max(0,s/ARC);
    const height=7.5-3.2*hit+3.5*pulse+2.38*push-2.97*go;
    const bank=-.13*run + 1.45*spin-1.32*S(5.41,6.95,t);
    const pitch=(.247*S(2.22,3.54,t)+.38*pulse+.101*push+angle)*(1-S(8.86,9.89,t));
    const look=rise.setFromAxisAngle(axis,pitch).multiply(roll.setFromAxisAngle(z,bank));
    cam.quaternion.copy(turn).multiply(look); space.quaternion.copy(turn);
    const eye=curl(s,bend).addScaledVector(V(0,cos(angle),wave(angle)),height);
    eye.x=2.1*wave(PI*run)-1.7*wave(PI*coast);
    city.position.copy(eye).negate();
    for (const {i,page,layers} of segments) {
      const d=i*L;
      page.position.lerpVectors(curl(d,bend),curl(d+L,bend),.5);
      page.rotation.x=bend*Math.min(1,Math.max(0,(d+L*.5)/ARC));
      for(const {m,side,ph,slope,peel} of layers) {
        peel?.(t,ph);
        const grow=S(4.86+ph*.62,6.52+ph*.43,t), swell=wave(grow*PI);
        m.position.x=side*(7.7+ph*2.15-2.35*grow+go*(6+ph*11));
        m.scale.y=.94+ph*.17+grow*(.29+.56*ph)+swell*.4;
        m.rotation.y=slope*.19*swell; m.rotation.z=-side*.079*swell;
      }
    }
    gate.quaternion.copy(look);
    for (const {m,d} of walls) {
      // 轉彎時視角變廣，外牆從畫框外推進，避免壓扁的窗格先浮在空中。
      m.position.set(d*(36.2-35.49*full+26*(1-full)**3),d*3*(1-full),-34+coast*24+go*17);
      m.rotation.y=-d*(.64-.29*full);
      m.rotation.z=d*(1-full)*.46;
      m.scale.set(gateScale,gateScale*(.73+.28*coast),gateScale);
    }
    if (gate.visible) wire(t);
    seam.visible=u.slit.value>.0001;
    seam.position.z=-24+coast*24+go*17;
    u.rooms.value=full;
    u.axis.value.set(1,0,0).applyQuaternion(cam.quaternion);
    u.up.value.set(0,1,0).applyQuaternion(cam.quaternion);
    rollPaper(t);
    // 在一線天停下時固定鏡頭的視角，塔內的出發焦距隨位置改變。
    const fov=st.fov0+(st.fov1-st.fov0)*S(8,9.91,t)+pulse*24-hit*8+go*8;
    cam.fov=fov+(Math.max(64,st.fov1-1)-fov)*full;
    // 出發的最後一格與落地後交還給網站的動態模糊皆為 .55。
    const handoff=.55*(1-S(2,2.96,t)+S(9.16,10,t));
    st.kick=handoff+.27*wave(PI*run)**2+.12*wave(PI*coast)**2+.27*wave(PI*go)**2;
    st.flash=0;
  }
  return kit;
}

// 三幅紙依序覆在前一幅上，捲起的部分先露出目的地的材質。最後只剩中間的街縫。
export function departure(ctx,scene,k) {
  const m=basic(), b=new Parts(false);
  const albedo=texture(k.skin.map||k.paper), bump=texture(k.skin.normal||k.patina);
  const tint=uniform(new THREE.Color()), finish=uniform(new THREE.Vector4());
  const lastView=uniform(new THREE.Matrix4()), carry=uniform(0);
  for(const d of sides) for(let j=0;j<3;j++) {
    b.sheet(ctx.Q?39:27,ctx.Q?17:10,(u,v)=>[d*(.01+u),2*v-1,0],.002,white,j,.834,2.876);
  }
  m.positionNode=Fn(()=>{
    const p=positionGeometry, index=attribute('coat','vec4').w;
    const side=step(0,p.x).mul(2).sub(1), q=abs(p.x).sub(.296);
    const rate=smoothstep(0,.531,k.shut.sub(index.mul(.213)).sub(step(0,p.x).mul(.039)));
    const edge=mix(float(1.071),index.mul(-.333).add(.669),rate);
    const lift=sin(p.y.mul(4.81).add(side).add(index)).mul(.037).add(sin(p.y.mul(17.173)).mul(.0085));
    const curl=min(q,0).mul(-16.983);
    const slide=max(q,0).mul(.517).add(edge).add(curl.sin().oneMinus().mul(.031));
    const ripple=lift.mul(rate.oneMinus()).mul(smoothstep(.043,.691,q).oneMinus());
    const z=p.z.add(curl.cos().oneMinus().mul(.063)).add(ripple).add(index.mul(.012));
    return vec3(slide.add(ripple).mul(side),p.y,z);
  })();
  m.colorNode=Fn(()=>{
    const side=step(0,positionGeometry.x), index=attribute('coat','vec4').w;
    const q=abs(positionGeometry.x).sub(.296), sheet=printInk(k.paper,uv(),index.add(1).add(side));
    const old=texture(k.patina,uv().mul(.653).add(index.mul(.273))).rgb;
    const r=finish.x, metal=finish.y;
    const paperUV=uv().mul(vec2(1.246,1.041));
    const n=bump.sample(paperUV).xy.sub(.5).mul(finish.w);
    const cross=albedo.sample(paperUV).rgb;
    const tooth=mix(vec3(old.r.mul(.617).add(.62)),cross,finish.z);
    const ridge=abs(q.sub(.239).add(n.x.mul(.197)).add(uv().y.mul(.085)).add(old.g.mul(.079)));
    const spec=exp(ridge.div(r.mul(-.441).sub(.011))).mul(metal.mul(.371).add(.107));
    const reverse=tint.mul(tooth).mul(n.y.add(.84)).add(vec3(.971,.783,.536).mul(spec));
    const roll=sin(q.mul(-16.983)).mul(.427).add(.689);
    const front=mix(vec3(.64,.947,.81),vec3(1.217,.792,.514),side);
    const shadow=smoothstep(.014,.177,q).mul(.755).add(.242);
    const reveal=smoothstep(.021,.074,q.negate()).max(smoothstep(.27,.93,k.shut.sub(index.mul(.047)).add(old.r.mul(.137))));
    const tone=mix(shadow,roll,smoothstep(-.006,.043,q.negate()));
    const color=mix(sheet.mul(front),reverse,reveal).mul(tone).mul(old.b.mul(.311).add(.613));
    // 拍環境圖時，用上一格的實際遮蔽補回近處紙縫。鏡頭外仍然使用立體紙捲的顏色。
    if(!k.last.image) return color;
    const p=lastView.mul(vec4(positionWorld,1)), proj=p.xy.div(max(.0001,p.w));
    const onScreen=smoothstep(.943,1,max(abs(proj.x),abs(proj.y))).oneMinus().mul(step(.01,p.w));
    const photo=texture(k.last.image,proj.mul(vec2(.5,-.5)).add(.5).clamp(0,1));
    return mix(color,photo.rgb,carry.mul(onScreen));
  })();
  const rig=group(scene,null,'壁紙收攏'), roll=b.put(rig,m,'捲邊和紙背');
  rig.visible=false;roll.frustumCulled=false;
  let target, aspect=1, fov=80, lastStep=0;
  function leave(k0,direction,to) {
    k.shut.value=k0;rig.visible=k0>0;
    roll.rotation.z=direction==='up'?PI/2:direction==='down'?-PI/2:direction==='back'?PI:0;
    if(!k0) {
      target=undefined;lastStep=0;carry.value=0;
      albedo.value=k.skin.map||k.paper;bump.value=k.skin.normal||k.patina;
      return;
    }
    if(target===to && target) return;
    target=to;
    const s=to?.skin, tower=to?.id===0;
    tint.value.set(s?.color??(tower?0x918e84:0xcd9462));
    finish.value.set(s?.rough??(tower?.76:.34),s?.metal??(tower?.08:.63),+!!s?.map,+!!s?.normal);
    albedo.value=s?.map||k.skin.map||k.paper;
    bump.value=s?.normal||k.skin.normal||k.patina;
  }
  function update(cam) {
    // 略過離場時也需要上一個步道鏡頭的比例。環境圖只傳位置與方向。
    aspect=cam.aspect||aspect;fov=cam.fov||fov;
    if(!rig.visible)return;
    carry.value=0;
    if(cam.isCamera) {
      lastStep=k.shut.value;
      lastView.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);
    } else if(lastStep>.915 && k.shut.value===1) carry.value=k.last.snapshot?.(false) ? 1 : 0;
    const h=Math.tan(fov*PI/360)*.31, cross=Math.abs(roll.rotation.z)===PI/2;
    rig.position.copy(cam.position);rig.quaternion.copy(cam.quaternion);
    roll.position.z=-.31;roll.scale.set(1.063*h*(cross?1:aspect),1.087*h*(cross?aspect:1),.211);
  }
  return {leave,update};
}

