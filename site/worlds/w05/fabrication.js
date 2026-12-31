// 同一戶的構件一次送繪。uv 以公尺為單位，底色與表面種類直接隨頂點。
import * as THREE from 'three/webgpu';
import { Fn, attribute, normalLocal, mat4, positionGeometry, transformNormal } from 'three/tsl';
import { V } from './path.js';

const colors = new Map();
const sides = [[0, 1, 2], [1, 2, 0], [2, 0, 1]];
const corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
// 地板、背牆、左右牆和天花板只在室內面套用烘焙結果。
const interior = [0,2,3,1,-1,-2,2,2,2];
// 1024² 光照圖排成三欄四列。第零格是通用房型，另外十一戶的牆、地、桌面分開展開。
const charts=[null,[4,4,255,170],[4,182,255,154],[267,4,116,121],[392,4,116,121],
  [267,133,154,106],[267,247,135,89],[410,247,98,89],[429,133,79,106]];
function chart(room,index,s,t) {
  const [x,y,w,h]=charts[index];
  return [2+((room%3)+(x+w*s)/512)/3,(Math.floor(room/3)+(y+h*t)/341)/4];
}
export const T = (x, y, z) => new THREE.Matrix4().makeTranslation(x, y, z);
export const X = a => new THREE.Matrix4().makeRotationX(a);
export const Y = a => new THREE.Matrix4().makeRotationY(a);
export const Z = a => new THREE.Matrix4().makeRotationZ(a);
export const group = (parent, m, name = '') => {
  const g = new THREE.Group(); g.name = name;
  if (m) g.applyMatrix4(m);
  parent.add(g); return g;
};

export class Parts {
  constructor(fine = true) {
    this.fine = fine;
    this.room = 0;
    this.p = []; this.n = []; this.uv = []; this.c = []; this.ix = []; this.lm = [];
    this.m = new THREE.Matrix4();
    this.v = V(); this.w = V();
  }
  with(m, fn) {
    const old = this.m; this.m = old.clone().multiply(m);
    fn(this); this.m = old;
  }
  tint(col, kind = 0, gain = 1) {
    if (!colors.has(col)) colors.set(col, new THREE.Color(col));
    const k = colors.get(col);
    this.rgb = [k.r * gain, k.g * gain, k.b * gain, kind];
  }
  add(p, n, u, v, lu = 0, lv = 0) {
    const a = this.v.fromArray(p).applyMatrix4(this.m), b = this.w.fromArray(n).transformDirection(this.m);
    this.p.push(a.x, a.y, a.z); this.n.push(b.x, b.y, b.z);
    this.uv.push(u, v); this.c.push(...this.rgb); this.lm.push(lu, lv);
  }
  quad(a, b, c, d, reverse = false) {
    if (reverse) this.ix.push(a, d, c, a, c, b);
    else this.ix.push(a, b, c, a, c, d);
  }
  // 六片倒角面、十二道斜肩與八個封角。極薄的零件用直邊。
  panel(x, y, z, w, h, d, col, kind = 0, radius = 0, gain = 1, bake = 0) {
    const r = this.fine || radius > .055 ? Math.min(w * .212, h * .212, d * .212, radius * (kind===9 || kind===10 || kind===11 ? .63:1)) : 0;
    this.tint(col, kind, gain);
    const cen = [x, y, z], half = [w / 2, h / 2, d / 2], off = this.p.length / 3;
    const ids = r ? [] : null;
    for (const [i, j, k] of sides) for (const sign of [-1, 1]) {
      const n = [0, 0, 0]; n[i] = sign;
      const base = this.p.length / 3;
      for (const [a, b] of corners) {
        const p = [...cen]; p[i] += sign * half[i];
        p[j] += a * (half[j] - r); p[k] += b * (half[k] - r);
        if (r) {
          const s = []; s[i] = sign; s[j] = a; s[k] = b;
          ids.push(s);
        }
        const u = (half[j] - r) * a, v = (half[k] - r) * b;
        const s0 = i === 0 ? -v * sign : i === 1 ? v : u * sign;
        const t0 = (i === 0 ? u : i === 1 ? -u * sign : v) + (kind===28 && i!==1 ? h*.5 : 0);
        if (!bake || (i+1)*sign !== interior[Math.abs(bake)]) this.add(p, n, s0, t0);
        else {
          const cell = Math.abs(bake) - 1, bu = s0 / (i === 0 ? d : w), bv = (t0 - (kind===28 && i!==1 ? h*.5 : 0)) / (i === 1 ? d : h);
          if(this.room) {
            this.add(p,n,s0,t0,...chart(this.room,cell+1,.5+bu,.5+bv));
          } else this.add(p,n,s0,t0, Math.sign(bake)*(cell%3+.5+.95*bu)/3,(Math.floor(cell/3)+.5+.95*bv)/2);
        }
      }
      this.quad(base, base + 1, base + 2, base + 3, sign < 0);
    }
    if (!r) return;
    // 斜肩不能跨越兩格光照圖內插。將倒角的頂點分開，沿原法線接回材質本身的光。
    const bevel=bake ? this.p.length/3:off;
    if(bake) {
      this.p.push(...this.p.slice(3*off)); this.n.push(...this.n.slice(3*off));
      this.uv.push(...this.uv.slice(2*off));this.c.push(...this.c.slice(4*off));
      for(let i=0;i<24;i++)this.lm.push(0,0);
    }
    const corner = (axis, s) => bevel + axis * 8 + (s[axis] > 0 ? 4 : 0) +
      (s[(axis + 2) % 3] < 0 ? (s[(axis + 1) % 3] < 0 ? 0 : 1) : (s[(axis + 1) % 3] > 0 ? 2 : 3));
    for (const [i, j, k] of sides) for (const [a, b] of corners) {
      const s = []; s[i] = a; s[j] = b; s[k] = -1;
      const u = corner(i, s), v = corner(j, s);
      s[k] = 1;
      this.quad(u, v, corner(j, s), corner(i, s), a * b < 0);
    }
    for (const s of ids.slice(0, 8)) {
      const a = corner(0, s), b = corner(1, s), c = corner(2, s);
      if (s[0] * s[1] * s[2] > 0) this.ix.push(a, b, c);
      else this.ix.push(a, c, b);
    }
  }
  // 車製輪廓 [半徑, 高度] 由底往上，內壁反走。
  turn(x, y, z, profile, col, seg = 16, kind = 0, lid = 0) {
    this.tint(col, kind);
    const n = this.fine ? seg : Math.max(5, Math.floor(seg * .55));
    for (let i = 1; i < profile.length; i++) {
      const [ra, ya] = profile[i - 1], [rb, yb] = profile[i];
      for (let j = 0; j <= n; j++) {
        const a = j * 2 * Math.PI / n, c = Math.cos(a), s = Math.sin(a);
        const normal = [c * (yb - ya), ra - rb, s * (yb - ya)], k = this.p.length / 3;
        for (const [r,h] of [profile[i-1],profile[i]]) {
          const flat=kind===9 && ya===yb;
          const u=flat ? c*r:a*(ra+rb)/2, v=flat ? s*r:h;
          if(this.room && lid && i===profile.length-1)
            this.add([x+c*r,y+h,z+s*r],normal,u,v,...chart(this.room,lid,.5+c*r/(2*ra),.5-s*r/(2*ra)));
          else this.add([x+c*r,y+h,z+s*r],normal,u,v);
        }
        if (j) {
          if (ra) this.ix.push(k - 2, k - 1, k);
          if (rb) this.ix.push(k, k - 1, k + 1);
        }
      }
    }
  }
  rod(a, b, r, col, seg = 8, kind = 0) {
    const delta = V(...b).sub(V(...a)), h = delta.length();
    const m = new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), delta.normalize()));
    this.with(m.setPosition(...a), () => this.turn(0, 0, 0, [[0, 0], [r, 0], [r, h], [0, h]], col, seg, kind));
  }
  // 有首尾封口的彎管。沿中心線平行移動截面，拐過轉角時電線不會斷成一節節。
  tube(points, r, col, kind = 11, steps = 6) {
    const a=points.map(p=>V(...p)), n=this.fine ? steps : 4;
    let axis=V(0,0,1);
    const start=this.p.length/3;
    this.tint(col,kind);
    for(let i=0;i<a.length;i++){
      const d=a[Math.min(i+1,a.length-1)].clone().sub(a[Math.max(0,i-1)]).normalize();
      if(Math.abs(axis.dot(d))>.995) axis=Math.abs(d.y)<.9 ? V(0,1,0) : V(1,0,0);
      const u=axis.clone().cross(d).normalize();
      axis=d.clone().cross(u).normalize();
      for(let j=0;j<n;j++) {
        const t=2*Math.PI*j/n, ray=u.clone().multiplyScalar(Math.cos(t)).addScaledVector(axis,Math.sin(t));
        this.add(a[i].clone().addScaledVector(ray,r).toArray(),ray.toArray(),r*t,i*r);
        if(i) {
          const v=start+i*n, k=(j+1)%n;
          this.quad(v-n+j,v-n+k,v+k,v+j);
        }
      }
    }
    const end=start+(a.length-1)*n;
    for(let i=1;i<n-1;i++)this.ix.push(start,start+i+1,start+i,end,end+i,end+i+1);
  }
  // 表布與裡布有各自的法線、厚度與捲邊。p 的 u 朝右，v 朝上。
  sheet(nx,ny,point,thickness,col,kind,width,height,back=col,reverse=kind) {
    const start=this.p.length/3, stride=nx+1, size=stride*(ny+1);
    const positions=[];
    for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)positions.push(V(...point(i/nx,j/ny)));
    for (const d of [1,-1]) {
      for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){
        const id=j*stride+i,idx=this.p.length/3;
        const x=positions[id+(i<nx?1:0)].clone().sub(positions[id-(i>0?1:0)]);
        const y=positions[id+(j<ny?stride:0)].clone().sub(positions[id-(j>0?stride:0)]);
        const n=x.cross(y).normalize().multiplyScalar(d);
        const pt=positions[id].clone().addScaledVector(n,thickness*.5);
        this.tint(d>0?col:back,d>0?kind:reverse,.762+.238*j/ny);
        this.add(pt.toArray(),n.toArray(),(i/nx-.5)*width,(j/ny-.5)*height);
        if(i&&j)this.quad(idx-stride-1,idx-stride,idx,idx-1,d<0);
      }
    }
    const edge=(a,b)=>this.quad(a,b,b+size,a+size);
    for(let i=0;i<nx;i++) {
      const r=start+ny*stride+i;edge(start+i+1,start+i);edge(r,r+1);
    }
    for(let j=0;j<ny;j++) {
      const r=start+j*stride;edge(r,r+stride);edge(r+stride+nx,r+nx);
    }
  }
  // 近處的梳妝鏡有獨立表面，拍攝反射時僅繪製房間，不會再讀取鏡子本身。
  mirrorFace(){
    if(!this.fine||!this.room)return this;
    const pane=this.silver ||= new Parts(true);
    pane.m=this.m;
    return pane;
  }
  // 接觸陰影隨物件同一組變換，光照烘焙只負責固定的屋殼。
  foot(x, y, z, rx, rz, strength = .66) {
    const b = this.shadow ||= new Parts(false);
    b.m = this.m; b.tint(0xffffff, 0, strength);
    const off = b.p.length / 3;
    for (const [u, v] of corners) b.add([x + u*rx, y + .004, z - v*rz], [0, 1, 0], u, v);
    b.quad(off, off+1, off+2, off+3);
  }
  // 漆膜沿牆腳往上翻。記住母件裡的局部座標，牆下沉或整戶抽出時仍然貼著它。
  lift(x,y,z,width,height,kind=1) {
    (this.layers ||= []).push({mount:this.m.clone().multiply(T(x,y,z)),width,height,kind});
  }
  // 同一室反覆安裝的完整物件保留一份頂點。局部變換也會包含收進牆內的母件。
  copies(build,matrices,name) {
    const part=new Parts(this.fine);
    build(part);
    (this.repeats ||= []).push({geometry:part.geometry(),matrices:matrices.map(m=>this.m.clone().multiply(m)),name});
  }
  geometry(identity) {
    const g = identity ? new THREE.InstancedBufferGeometry() : new THREE.BufferGeometry();
    if(identity) basis(g,identity);
    for (const [name, arr, k] of [['position', this.p, 3], ['normal', this.n, 3], ['uv', this.uv, 2], ['coat', this.c, 4], ['lm', this.lm, 2]])
      g.setAttribute(name, new THREE.Float32BufferAttribute(arr, k));
    g.setIndex(this.ix); g.computeBoundingSphere();
    return g;
  }
  put(parent, material, name = '') {
    const mesh = new THREE.Mesh(this.geometry(material.identity), material); mesh.name = name;
    if (this.shadow && material.contact) {
      const decal = this.shadow.put(mesh, material.contact, '接觸陰影'); decal.renderOrder = 1;
    }
    if(this.silver) {
      const pane=this.silver.put(mesh,material.silver?.silver||material,'銀鏡');
      material.silver?.lenses.push(pane);
    }
    if(this.layers && material.layers) for (const layer of this.layers) material.layers.push({...layer,mesh});
    for(const p of this.repeats||[])instances(mesh,p.geometry,material,p.matrices,p.name);
    parent.add(mesh); return mesh;
  }
}

// r180 的 InstancedMesh 把每批的 UUID 放入程式快取鍵。讓實例矩陣跟著幾何走，
// 相同格式的鐵窗、桌椅和紙背可以各自換位，也只需為同材質編譯一次。
export function batch(surface) {
  const local=surface.positionNode || positionGeometry;
  surface.identity=new THREE.InstancedInterleavedBuffer(new Float32Array(new THREE.Matrix4().elements),16);
  surface.positionNode=Fn(()=>{
    const a=i=>attribute('basis'+i,'vec4');
    const tr=mat4(a(0),a(1),a(2),a(3));
    normalLocal.assign(transformNormal(normalLocal,tr));
    return tr.mul(local).xyz;
  })();
}

function basis(g,data) {
  g.instanceCount=data.count;
  for(let i=0;i<4;i++)g.setAttribute('basis'+i,new THREE.InterleavedBufferAttribute(data,4,i*4));
}

export function instances(parent, geometry, material, matrices, name) {
  const g=new THREE.InstancedBufferGeometry();
  g.setIndex(geometry.index);
  for(const [key,attr] of Object.entries(geometry.attributes))g.setAttribute(key,attr);
  g.boundingSphere=geometry.boundingSphere.clone();
  const data=new THREE.InstancedInterleavedBuffer(new Float32Array(matrices.length*16),16);
  basis(g,data);
  const m=new THREE.Mesh(g,material);
  m.instanceMatrix=data;
  m.setMatrixAt=(i,matrix)=>matrix.toArray(data.array,16*i);
  m.boundingSphere=new THREE.Sphere();
  const sphere=new THREE.Sphere();
  matrices.forEach((tr,i)=>{
    m.setMatrixAt(i,tr);
    m.boundingSphere.union(sphere.copy(g.boundingSphere).applyMatrix4(tr));
  });
  m.name = name; parent.add(m); return m;
}
