import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const data = JSON.parse(document.getElementById('flowsheetData').textContent);
const stage = document.getElementById('stage');
const loading = document.getElementById('loading');
const tooltip = document.getElementById('tooltip');
const palette = {brine:0x1261a0,vapor:0xf28c28,water:0x16bde0,energy:0xf4c542,mother:0x075e45,crystal:0xffffff,other:0x8999a5};
const scene = new THREE.Scene();
scene.background = new THREE.Color(0xb8c7d0);
scene.fog = new THREE.Fog(0xb8c7d0, 45, 120);
let renderer;
try {
  renderer = new THREE.WebGLRenderer({antialias:false,alpha:false,powerPreference:'low-power',failIfMajorPerformanceCaveat:false,depth:true,stencil:false,preserveDrawingBuffer:false});
} catch (firstError) {
  try {
    const canvas=document.createElement('canvas');
    const context=canvas.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'low-power',failIfMajorPerformanceCaveat:false,depth:true,stencil:false,preserveDrawingBuffer:false});
    if(!context)throw firstError;
    renderer=new THREE.WebGLRenderer({canvas,context,antialias:false,alpha:false,depth:true,stencil:false,preserveDrawingBuffer:false});
  } catch (error) {
    loading.classList.add('err');
    loading.textContent='WebGL est indisponible dans ce navigateur. Activez l’accélération matérielle et autorisez WebGL, puis rechargez la page.';
    throw new Error('WebGL context unavailable; enable browser hardware acceleration and WebGL.',{cause:error});
  }
}
renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5));
renderer.setSize(stage.clientWidth,stage.clientHeight,false);
renderer.shadowMap.enabled=true;
renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.15;
renderer.domElement.setAttribute('aria-label','Scène 3D interactive du flowsheet ZLD');
stage.appendChild(renderer.domElement);
const camera=new THREE.PerspectiveCamera(38,stage.clientWidth/stage.clientHeight,.1,500);
const controls=new OrbitControls(camera,renderer.domElement);
controls.enableDamping=true; controls.dampingFactor=.075; controls.screenSpacePanning=true; controls.minDistance=8; controls.maxDistance=100; controls.maxPolarAngle=Math.PI*.485;

scene.add(new THREE.HemisphereLight(0xeaf5ff,0x566574,2.0));
const key=new THREE.DirectionalLight(0xfff3df,4.0); key.position.set(-18,30,18); key.castShadow=true; key.shadow.mapSize.set(1024,1024); key.shadow.camera.left=-42; key.shadow.camera.right=42; key.shadow.camera.top=32; key.shadow.camera.bottom=-32; key.shadow.bias=-.00035; key.shadow.normalBias=.025; scene.add(key);
const fill=new THREE.DirectionalLight(0xb6d8ff,2.2); fill.position.set(14,15,-22); scene.add(fill);
const rim=new THREE.DirectionalLight(0xffffff,2.3); rim.position.set(2,16,24); scene.add(rim);

function makeEnv(){const c=document.createElement('canvas');c.width=256;c.height=128;const ctx=c.getContext('2d');const g=ctx.createLinearGradient(0,0,0,128);g.addColorStop(0,'#d4e2eb');g.addColorStop(.48,'#8d9da8');g.addColorStop(.5,'#354451');g.addColorStop(1,'#bbc6cc');ctx.fillStyle=g;ctx.fillRect(0,0,256,128);ctx.fillStyle='#fff7df';ctx.fillRect(35,12,42,35);ctx.fillRect(174,18,31,27);const faces=Array.from({length:6},()=>c);const cube=new THREE.CubeTexture(faces);cube.colorSpace=THREE.SRGBColorSpace;cube.needsUpdate=true;return cube;}
scene.environment=makeEnv();
const steel=new THREE.MeshStandardMaterial({color:0xb4c0c8,metalness:.86,roughness:.28,envMapIntensity:1.0});
const steelDark=new THREE.MeshStandardMaterial({color:0x526471,metalness:.83,roughness:.34,envMapIntensity:.8});
const polished=new THREE.MeshStandardMaterial({color:0xdbe3e8,metalness:.92,roughness:.19,envMapIntensity:1.1});
const painted=new THREE.MeshStandardMaterial({color:0x385465,metalness:.68,roughness:.4});
const concrete=new THREE.MeshStandardMaterial({color:0x68777d,metalness:.08,roughness:.94});
const rubber=new THREE.MeshStandardMaterial({color:0x202b32,metalness:.2,roughness:.7});
const whiteMetal=new THREE.MeshStandardMaterial({color:0xf2f5f5,metalness:.78,roughness:.31});
const flowMaterials=new Map();const flowRecords=new Map();const PARTICLES_PER_FLOW=4;
function colorKind(s){const n=s.tag.toLowerCase();if(n.includes('mother_liquor'))return 'mother';if(n.includes('nacl')||n.includes('crystal'))return 'crystal';if(s.energy||n.includes('vapeur chauffante')||['e1','e2','e3','e4'].includes(n))return 'energy';if(n.includes('vapor')||n.includes('vapeur'))return 'vapor';if(n.includes('brine')||n.includes('saum'))return 'brine';if(n.includes('cool')||n.includes('condens')||n.includes('eau')||n.includes('water'))return 'water';return 'other';}
function flowMat(s){const key=colorKind(s);if(!flowMaterials.has(key))flowMaterials.set(key,new THREE.MeshStandardMaterial({color:palette[key],metalness:.42,roughness:.29,emissive:palette[key],emissiveIntensity:.13}));return flowMaterials.get(key);}
function put(parent,geometry,material,pos,rot){const m=new THREE.Mesh(geometry,material);m.position.set(...pos);if(rot)m.rotation.set(...rot);m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;}
function beam(parent,a,b,r,material=painted){const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),d=new THREE.Vector3().subVectors(B,A),m=put(parent,new THREE.CylinderGeometry(r,r,d.length(),10,1),material,[(A.x+B.x)/2,(A.y+B.y)/2,(A.z+B.z)/2]);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());return m;}
function tube(parent,pts,r,material,segments=24){const curve=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),false,'centripetal');const mesh=put(parent,new THREE.TubeGeometry(curve,segments,r,8,false),material,[0,0,0]);return {mesh,curve};}
function disk(parent,r,thick,pos,rot,mat=steelDark){return put(parent,new THREE.CylinderGeometry(r,r,thick,32),mat,pos,rot);}
function addBoltRing(parent,center,r,count=12,axis='x') {for(let i=0;i<count;i++){const a=2*Math.PI*i/count;let p;if(axis==='x')p=[center[0],center[1]+r*Math.cos(a),center[2]+r*Math.sin(a)];else p=[center[0]+r*Math.cos(a),center[1],center[2]+r*Math.sin(a)];put(parent,new THREE.CylinderGeometry(.035,.035,.055,8),polished,p,axis==='x'?[0,0,Math.PI/2]:[Math.PI/2,0,0]);}}
function labelSprite(text){const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');x.fillStyle='rgba(8,21,32,.88)';x.beginPath();x.roundRect(8,10,496,108,18);x.fill();x.strokeStyle='rgba(173,207,224,.75)';x.lineWidth=3;x.stroke();x.fillStyle='#f3f8fb';x.font='700 44px Segoe UI, sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(text,256,64,470);const tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;const spr=new THREE.Sprite(new THREE.SpriteMaterial({map:tex,transparent:true,depthTest:false}));spr.scale.set(2.5,.62,1);spr.renderOrder=10;return spr;}
const units=data.units;const streams=data.streams;
const minX=Math.min(...units.map(u=>u.x)),maxX=Math.max(...units.map(u=>u.x)),minZ=Math.min(...units.map(u=>u.y)),maxZ=Math.max(...units.map(u=>u.y));const midX=(minX+maxX)/2,midZ=(minZ+maxZ)/2;
const posOf=o=>new THREE.Vector3((o.x-midX)*.9,0,(o.y-midZ)*2.2);
const unitMap=new Map(units.map(u=>[u.tag,u]));const equipmentGroups=new Map();const pickables=[];const flowPickables=[];

function equipment(tag){return unitMap.get(tag);}
function addInstrument(g,x,y,z){put(g,new THREE.CylinderGeometry(.13,.13,.12,24),steelDark,[x,y,z],[Math.PI/2,0,0]);const face=put(g,new THREE.CircleGeometry(.095,24),whiteMetal,[x,y,z+.07]);face.rotation.x=0;for(let i=0;i<5;i++){const a=-Math.PI*.7+i*Math.PI*.35;beam(g,[x,y,z+.10],[x+.065*Math.cos(a),y+.065*Math.sin(a),z+.10],.009,steelDark);}}
function addFlange(g,x,y,z,axis='x',r=.52){const rot=axis==='x'?[0,0,Math.PI/2]:axis==='z'?[Math.PI/2,0,0]:[0,0,0];disk(g,r+.10,.14,[x,y,z],rot,steelDark);disk(g,r+.045,.10,[x,y,z],rot,polished);addBoltRing(g,[x,y,z],r+.055,12,axis);}
function addExchanger(u,g,p){const x=p.x,z=p.z,y=.96,L=1.82,R=.58;const shell=put(g,new THREE.CylinderGeometry(R,R,L,40,1,false),steel,[x,y,z],[0,0,Math.PI/2]);shell.userData.cutawayShell=true;
  // tube bundle channel heads and heavy flanged joints
  put(g,new THREE.CylinderGeometry(R*.99,R*.99,.27,40),steelDark,[x-L/2-.12,y,z],[0,0,Math.PI/2]);put(g,new THREE.CylinderGeometry(R*.99,R*.99,.27,40),steelDark,[x+L/2+.12,y,z],[0,0,Math.PI/2]);
  addFlange(g,x-L/2-.25,y,z,'x',R*.93);addFlange(g,x+L/2+.25,y,z,'x',R*.93);
  // longitudinal rolled shell bands and tube-sheet bolts
  for(let q=-.62;q<=.63;q+=.31)disk(g,R+.015,.045,[x+q,y,z],[0,0,Math.PI/2],steelDark);
  for(let row=-2;row<=2;row++)for(let col=-2;col<=2;col++){if(row*row+col*col>5.3)continue;const yy=y+row*.16,zz=z+col*.16;beam(g,[x+L/2+.25,yy,zz],[x+L/2+.58,yy,zz],.034,polished);}
  // saddles, anchor plates and nozzles
  for(const dx of [-.56,.56]){put(g,new THREE.BoxGeometry(.48,.13,.82),painted,[x+dx,.25,z]);put(g,new THREE.BoxGeometry(.16,.55,.18),steelDark,[x+dx,.59,z]);put(g,new THREE.BoxGeometry(.56,.07,.86),steelDark,[x+dx,.16,z]);}
  for(const side of [-1,1]){tube(g,[[x+side*.3,y+R*.74,z],[x+side*.3,y+R+.26,z],[x+side*.58,y+R+.26,z]],.08,steelDark,16);disk(g,.12,.06,[x+side*.58,y+R+.26,z],[0,0,Math.PI/2],polished);}
  const internals=new THREE.Group();internals.visible=false;for(let row=-2;row<=2;row++)for(let col=-2;col<=2;col++){if(row*row+col*col>5)continue;beam(internals,[x-L*.39,y+row*.15,z+col*.15],[x+L*.39,y+row*.15,z+col*.15],.018,polished);}internals.userData.cutawayInternal=true;g.add(internals);
}
function addVessel(u,g,p,crystallizer=false){const x=p.x,z=p.z,h=crystallizer?2.7:2.0,r=crystallizer?.70:.50,base=.28;
  const shell=put(g,new THREE.CylinderGeometry(r,r,h,36,1,false),steel,[x,base+h/2,z]);shell.userData.cutawayShell=true;
  const top=put(g,new THREE.SphereGeometry(r,36,18,0,Math.PI*2,0,Math.PI/2),steel,[x,base+h,z]);top.userData.cutawayShell=true;
  const bottom=put(g,new THREE.SphereGeometry(r,36,18,0,Math.PI*2,Math.PI/2,Math.PI/2),steel,[x,base,z]);bottom.userData.cutawayShell=true;
  disk(g,r+.07,.12,[x,base+.08,z],[0,0,0],steelDark);disk(g,r+.07,.12,[x,base+h-.04,z],[0,0,0],steelDark);
  // skirt supports/legs, feet, manway, instrument and platform ring
  if(crystallizer){put(g,new THREE.CylinderGeometry(r*.66,.22,.58,32),steelDark,[x,base-.29,z]);for(const a of [0,Math.PI/2,Math.PI,Math.PI*1.5]){const px=x+Math.cos(a)*r*.8,pz=z+Math.sin(a)*r*.8;beam(g,[px,.04,pz],[px,.48,pz],.085,steelDark);put(g,new THREE.BoxGeometry(.32,.08,.32),painted,[px,.04,pz]);}}
  else {for(const dx of [-r*.7,r*.7])for(const dz of [-r*.55,r*.55]){beam(g,[x+dx,.04,z+dz],[x+dx,.34,z+dz],.055,steelDark);put(g,new THREE.BoxGeometry(.2,.06,.2),painted,[x+dx,.035,z+dz]);}}
  disk(g,.19,.20,[x,base+h+.11,z],[0,0,0],steelDark);put(g,new THREE.CylinderGeometry(.08,.08,.3,20),polished,[x,base+h+.30,z]);
  tube(g,[[x+r*.78,base+h*.65,z],[x+r+ .34,base+h*.65,z],[x+r+.34,base+h*.44,z]],.075,steelDark,18);addFlange(g,x+r+.34,base+h*.44,z,'x',.11);
  addInstrument(g,x-r*.4,base+h*.7,z-r*.8);
  // access ladder and cage: attached maintenance detail, no extra process equipment
  const lx=x-r-.16;beam(g,[lx,.16,z-r*.45],[lx,base+h+.12,z-r*.45],.045,steelDark);beam(g,[lx-.22,.16,z-r*.45],[lx-.22,base+h+.12,z-r*.45],.045,steelDark);for(let yy=.28;yy<base+h+.10;yy+=.24)beam(g,[lx-.22,yy,z-r*.45],[lx,yy,z-r*.45],.025,polished);
  if(crystallizer){const cone=put(g,new THREE.CylinderGeometry(.13,r*.76,.72,36),steelDark,[x,base-.36,z]);cone.rotation.x=Math.PI;disk(g,.20,.16,[x,.02,z],[0,0,0],polished);}
  const internals=new THREE.Group();internals.visible=false;
  if(crystallizer){put(internals,new THREE.CylinderGeometry(.18,.24,1.25,24),steelDark,[x,base+h*.42,z]);beam(internals,[x,base+h*.12,z],[x,base+h*.83,z],.035,polished);for(let yy of [base+h*.25,base+h*.43,base+h*.61])beam(internals,[x-r*.42,yy,z],[x+r*.42,yy,z],.035,polished);}
  else{const liquid=put(internals,new THREE.CylinderGeometry(r*.91,r*.91,.04,36),new THREE.MeshStandardMaterial({color:0x247f99,metalness:.35,roughness:.32,transparent:true,opacity:.72}),[x,base+h*.34,z]);liquid.userData.visualEstimate=true;put(internals,new THREE.CylinderGeometry(.10,.10,h*.42,20),steelDark,[x,base+h*.64,z]);}
  internals.userData.cutawayInternal=true;g.add(internals);
}
function addMixer(u,g,p,reactor=false){const x=p.x,z=p.z,base=.25,r=reactor?.48:.42,h=reactor?1.75:1.45;
  put(g,new THREE.CylinderGeometry(r,r,h,32),steel,[x,base+h/2,z]);put(g,new THREE.SphereGeometry(r,32,16,0,Math.PI*2,0,Math.PI/2),steel,[x,base+h,z]);disk(g,r+.06,.12,[x,base+h-.03,z],null,steelDark);
  for(const dx of [-.30,.30])beam(g,[x+dx,.06,z],[x+dx,.43,z],.055,steelDark);
  // drive, bridge, shaft and external nozzles
  put(g,new THREE.BoxGeometry(.75,.13,.65),painted,[x,base+h+.12,z]);put(g,new THREE.CylinderGeometry(.20,.24,.42,20),steelDark,[x,base+h+.38,z]);put(g,new THREE.CylinderGeometry(.09,.09,.48,16),polished,[x,base+h+.80,z]);
  beam(g,[x,base+.23,z],[x,base+h-.1,z],.025,steelDark);beam(g,[x-.28,base+.34,z],[x+.28,base+.34,z],.035,polished);
  for(const side of [-1,1])tube(g,[[x+side*r*.65,base+.35,z],[x+side*(r+.28),base+.35,z],[x+side*(r+.28),base+.55,z]],.065,steelDark,16);
  addInstrument(g,x+r*.7,base+h*.65,z-r*.65);
}
function addValve(u,g,p){const x=p.x,z=p.z;for(const side of [-1,1]){beam(g,[x+side*.48,.78,z],[x+side*.18,.78,z],.11,steel);addFlange(g,x+side*.46,.78,z,'x',.15);}
  put(g,new THREE.SphereGeometry(.25,24,16),steelDark,[x,.78,z]);put(g,new THREE.CylinderGeometry(.11,.09,.40,16),polished,[x,1.10,z]);put(g,new THREE.BoxGeometry(.44,.16,.35),painted,[x,1.38,z]);put(g,new THREE.CylinderGeometry(.10,.10,.27,16),steelDark,[x,1.58,z]);
}
function addEquipment(u){const p=posOf(u),g=new THREE.Group();g.position.set(0,0,0);g.userData={tag:u.tag,type:u.type,flowsIn:[],flowsOut:[]};
  if(u.type==='Valve')addValve(u,g,p);
  else if(['HeatExchanger','Cooler','Heater'].includes(u.type))addExchanger(u,g,p);
  else if(u.type==='Vessel'||u.type==='UnitOp_Crystallizer')addVessel(u,g,p,u.type==='UnitOp_Crystallizer');
  else addMixer(u,g,p,u.type==='Reactor_Conversion');
  const label=labelSprite(u.tag);label.position.set(p.x,3.55,p.z);g.add(label);
  g.traverse(o=>{if(o.isMesh){o.userData.equipment=u;pickables.push(o);}});scene.add(g);equipmentGroups.set(u.tag,g);
}
units.forEach(addEquipment);

function endpoint(stream,isSource){const linked=isSource?stream.src:stream.dst;const unit=linked?equipment(linked):null;const q=unit?posOf(unit):posOf(stream);if(!unit)return {x:q.x,z:q.z,y:.95};const other=equipment(isSource?stream.dst:stream.src);const op=other?posOf(other):posOf(stream);const dx=op.x-q.x,dz=op.z-q.z;if(Math.abs(dx)>Math.abs(dz))return {x:q.x+Math.sign(dx||1)*.82,z:q.z,y:1.00};return {x:q.x,z:q.z+Math.sign(dz||1)*.68,y:1.00};}
function addFlow(stream,index){const a=endpoint(stream,true),b=endpoint(stream,false);const lane=.55+(index%5)*.11;const mid=(a.x+b.x)/2;const pts=[[a.x,a.y,a.z],[a.x,lane,a.z],[mid,lane,a.z],[mid,lane,b.z],[b.x,lane,b.z],[b.x,b.y,b.z]];
  const curve=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),false,'centripetal');if(colorKind(stream)==='crystal'){const outline=put(scene,new THREE.TubeGeometry(curve,40,.078,10,false),steelDark,[0,0,0]);outline.userData.flow=stream;flowPickables.push(outline);}const mat=flowMat(stream).clone();mat.transparent=true;const mesh=put(scene,new THREE.TubeGeometry(curve,40,.052,10,false),mat,[0,0,0]);mesh.userData.flow=stream;flowPickables.push(mesh);
  // Insulated-looking elbows/ferrules and support shoes on the estimated pipe route.
  for(const t of [.10,.88]){const point=curve.getPointAt(t);const flange=put(scene,new THREE.CylinderGeometry(.10,.10,.10,16),steelDark,[point.x,point.y,point.z]);flange.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),curve.getTangentAt(t));flange.userData.flow=stream;flowPickables.push(flange);}
  const tip=curve.getPointAt(.985),direction=curve.getTangentAt(.985);const arrow=put(scene,new THREE.ConeGeometry(.13,.34,14),flowMat(stream).clone(),tip.toArray());arrow.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),direction);arrow.userData.flow=stream;flowPickables.push(arrow);
  stream._curve=curve;flowRecords.set(stream.tag,{stream,curve,mesh,arrow,phase:(index*.173)%1,particleStart:index*PARTICLES_PER_FLOW,curveLength:Math.max(curve.getLength(),.1)});
}
streams.forEach(addFlow);
const particleCount=streams.length*PARTICLES_PER_FLOW;
const particlePositions=new Float32Array(particleCount*3),particleColors=new Float32Array(particleCount*3);
streams.forEach((s,i)=>{const c=new THREE.Color(palette[colorKind(s)]).lerp(new THREE.Color(0xffffff),.38);for(let j=0;j<PARTICLES_PER_FLOW;j++)particleColors.set([c.r,c.g,c.b],(i*PARTICLES_PER_FLOW+j)*3);});
const particleGeometry=new THREE.BufferGeometry();particleGeometry.setAttribute('position',new THREE.BufferAttribute(particlePositions,3));particleGeometry.setAttribute('color',new THREE.BufferAttribute(particleColors,3));
const particleHalo=new THREE.Points(particleGeometry,new THREE.PointsMaterial({color:0xffffff,size:.48,transparent:true,opacity:.34,depthTest:true,depthWrite:false,sizeAttenuation:true}));particleHalo.frustumCulled=false;particleHalo.renderOrder=8;scene.add(particleHalo);
const particleCloud=new THREE.Points(particleGeometry,new THREE.PointsMaterial({size:.25,vertexColors:true,transparent:true,opacity:1,depthTest:true,depthWrite:false,sizeAttenuation:true}));particleCloud.frustumCulled=false;particleCloud.renderOrder=9;scene.add(particleCloud);

// Structural steel and a narrow maintenance catwalk beside the MED train.
const structural=new THREE.Group();scene.add(structural);const frameMaterial=new THREE.MeshStandardMaterial({color:0x536d79,metalness:.72,roughness:.4});
const xLeft=(Math.min(...units.map(u=>u.x))-midX)*.9,xRight=(Math.max(...units.map(u=>u.x))-midX)*.9;const zFront=(minZ-midZ)*2.2-1.6,zBack=(maxZ-midZ)*2.2+1.6;const serviceZ=zFront-.20;
for(let x=xLeft;x<=xRight;x+=4.2){for(const z of [serviceZ-.72,serviceZ+.72]){beam(structural,[x,.08,z],[x,2.25,z],.060,frameMaterial);put(structural,new THREE.BoxGeometry(.26,.08,.26),painted,[x,.06,z]);}beam(structural,[x,2.25,serviceZ-.72],[x,2.25,serviceZ+.72],.060,frameMaterial);beam(structural,[x,.25,serviceZ-.72],[x+1.15,2.1,serviceZ-.72],.035,frameMaterial);}
// Grated catwalk with two guardrails; footprint stays clear of the process vessels.
const platform=new THREE.Mesh(new THREE.BoxGeometry(xRight-xLeft,.10,1.35),new THREE.MeshStandardMaterial({color:0x50636d,metalness:.68,roughness:.58}));platform.position.set((xLeft+xRight)/2,.34,serviceZ);platform.castShadow=true;platform.receiveShadow=true;structural.add(platform);
for(const z of [serviceZ-.66,serviceZ+.66]){beam(structural,[xLeft,.40,z],[xRight,.40,z],.030,frameMaterial);beam(structural,[xLeft,1.40,z],[xRight,1.40,z],.030,frameMaterial);beam(structural,[xLeft,.92,z],[xRight,.92,z],.022,frameMaterial);for(let x=xLeft;x<=xRight;x+=1.65)beam(structural,[x,.40,z],[x,1.40,z],.020,frameMaterial);}
// Short access stair up to the catwalk at the crystallizer end.
const stairX=xRight-1.2,stairZ=serviceZ-1.0;for(let i=0;i<8;i++){const t=i/7;put(structural,new THREE.BoxGeometry(.52,.065,.34),steelDark,[stairX-t*1.65,.42+t*.90,stairZ]);}tube(structural,[[stairX+.28,.48,stairZ+.27],[stairX-1.38,1.45,stairZ+.27]],.030,frameMaterial,18);tube(structural,[[stairX+.28,.48,stairZ-.27],[stairX-1.38,1.45,stairZ-.27]],.030,frameMaterial,18);

// Concrete foundation, service apron and subtle grid joints.
const floor=new THREE.Mesh(new THREE.BoxGeometry(xRight-xLeft+8,.22,zBack-zFront+8),concrete);floor.position.set((xLeft+xRight)/2,-.22,(zFront+zBack)/2);floor.receiveShadow=true;scene.add(floor);
for(let x=xLeft-3;x<xRight+3;x+=5){const line=put(scene,new THREE.BoxGeometry(.025,.008,zBack-zFront+7),new THREE.MeshStandardMaterial({color:0x7f8d90,roughness:.85}),[x,-.105,(zFront+zBack)/2]);line.receiveShadow=true;}

const bounds=new THREE.Box3().setFromObject(scene);const focus=new THREE.Vector3();bounds.getCenter(focus);function resetCamera(){controls.target.set(focus.x,1.25,focus.z);camera.position.set(focus.x+25,focus.y+23,focus.z+31);camera.near=.1;camera.far=400;camera.updateProjectionMatrix();controls.update();}resetCamera();
let selectedTag=null,lastGroup=null,playing=true,speed=1,traceTag=null,cutaway=false,thermalMode=false,exploded=false,elapsed=0;
function selectEquipment(unit,moveCamera=true){if(lastGroup)lastGroup.scale.setScalar(1);const group=equipmentGroups.get(unit.tag);if(group){group.scale.setScalar(1.035);lastGroup=group;}selectedTag=unit.tag;const ins=streams.filter(s=>s.dst===unit.tag).map(s=>s.tag),outs=streams.filter(s=>s.src===unit.tag).map(s=>s.tag);const roles={Valve:'Régulation / isolement',HeatExchanger:'Échange thermique',Cooler:'Refroidissement',Heater:'Chauffage',Vessel:'Séparation / flash',Mixer:'Mélange',Reactor_Conversion:'Conversion DWSIM',UnitOp_Crystallizer:'Cristallisation'};const temp=data.thermal?.[unit.tag];document.getElementById('selectionSummary').textContent=`${unit.tag} · ${unit.type} · ${roles[unit.type]||'Équipement DWSIM'}${Number.isFinite(temp)?` · ${temp.toFixed(1)} °C`:''} | Entrants : ${ins.join(', ')||'entrée externe / aucun'} | Sortants : ${outs.join(', ')||'sortie externe / aucun'}`;if(traceTag){traceTag=null;applyFlowTrace();document.getElementById('traceSelect').value='';}applyCutaway();if(moveCamera){const p=posOf(unit).add(group?.position||new THREE.Vector3());controls.target.set(p.x,1.3,p.z);camera.position.set(p.x+8,p.y+6,p.z+9);controls.update();}}
function applyFlowTrace(){for(const [tag,r] of flowRecords){const active=!traceTag||tag===traceTag;for(const obj of [r.mesh,r.arrow]){obj.material.opacity=active?1:.075;obj.material.emissiveIntensity=active ? .16 : .015;}const c=new THREE.Color(palette[colorKind(r.stream)]).lerp(new THREE.Color(0xffffff),.38);if(!active)c.setRGB(.12,.14,.16);for(let j=0;j<PARTICLES_PER_FLOW;j++)particleColors.set([c.r,c.g,c.b],(r.particleStart+j)*3);}particleGeometry.attributes.color.needsUpdate=true;document.getElementById('traceToggle').classList.toggle('active',!!traceTag);}
function selectFlow(flow){selectedTag=flow.tag;traceTag=flowRecords.has(flow.tag)?flow.tag:null;document.getElementById('selectionSummary').textContent=`${flow.tag} · ${flow.src||'Entrée externe'} → ${flow.dst||'Sortie externe'} · parcours DWSIM`;const select=document.getElementById('traceSelect');select.value=traceTag||'';applyFlowTrace();}
function applyCutaway(){for(const u of units){const g=equipmentGroups.get(u.tag);if(!g)continue;const active=cutaway&&u.tag===selectedTag&&(u.type==='Vessel'||u.type==='UnitOp_Crystallizer'||['HeatExchanger','Cooler','Heater'].includes(u.type));g.traverse(o=>{if(o.userData.cutawayShell){if(!o.userData.cutawayBase){o.userData.cutawayBase=o.material;o.material=o.material.clone();}o.material.transparent=active;o.material.opacity=active ? .17 : 1;o.material.depthWrite=!active;}if(o.userData.cutawayInternal)o.visible=active;});}}
function setExploded(on){exploded=on;for(const u of units){const g=equipmentGroups.get(u.tag),p=posOf(u);g.position.set(on?(p.x-focus.x)*.24:0,0,on?(p.z-focus.z)*.24:0);}document.getElementById('explodeToggle').classList.toggle('active',on);}
function thermalColor(temp){const vals=Object.values(data.thermal||{});const lo=Math.min(...vals),hi=Math.max(...vals);return new THREE.Color(0x1769aa).lerp(new THREE.Color(0xc83225),hi===lo ? .5 : THREE.MathUtils.clamp((temp-lo)/(hi-lo),0,1));}
function setThermal(on){thermalMode=on;for(const u of units){const g=equipmentGroups.get(u.tag),temp=data.thermal?.[u.tag];g.traverse(o=>{if(!o.isMesh||!o.material||o.material.metalness<.5)return;if(!o.userData.thermalBase){o.userData.thermalBase=o.material;o.material=o.material.clone();}o.material.color.copy(on&&Number.isFinite(temp)?thermalColor(temp):o.userData.thermalBase.color);o.material.emissive.copy(on&&Number.isFinite(temp)?thermalColor(temp).multiplyScalar(.13):new THREE.Color(0));});}document.getElementById('thermalToggle').classList.toggle('active',on);}
function focusTags(tags){const list=units.filter(u=>tags.includes(u.tag));if(!list.length)return;const box=new THREE.Box3();for(const u of list){const p=posOf(u).add(equipmentGroups.get(u.tag).position);box.expandByPoint(new THREE.Vector3(p.x,1.4,p.z));}const center=box.getCenter(new THREE.Vector3()),size=box.getSize(new THREE.Vector3()),distance=Math.max(10,size.x*1.1,size.z*1.25)+5;controls.target.copy(center);camera.position.set(center.x+distance*.62,center.y+distance*.55,center.z+distance*.72);camera.updateProjectionMatrix();controls.update();}
function toggleFullscreen(){if(!document.fullscreenElement)document.documentElement.requestFullscreen?.();else document.exitFullscreen?.();}
if(data.selected){const pre=equipment(data.selected);if(pre)selectEquipment(pre,false);}
const traceSelect=document.getElementById('traceSelect');traceSelect.innerHTML='<option value="">Choisir un flux…</option>'+streams.map(s=>`<option value="${s.tag.replaceAll('&','&amp;').replaceAll('"','&quot;')}">${s.tag}</option>`).join('');
document.getElementById('thermalToggle').disabled=!Object.keys(data.thermal||{}).length;
document.getElementById('playFlows').addEventListener('click',e=>{playing=!playing;e.currentTarget.textContent=playing?'⏸ Pause':'▶ Play';e.currentTarget.setAttribute('aria-pressed',String(playing));});
document.getElementById('flowSpeed').addEventListener('input',e=>{speed=Number(e.target.value);document.getElementById('speedValue').value=`${speed}×`;});
document.getElementById('traceToggle').addEventListener('click',()=>{traceTag=traceTag?null:(traceSelect.value||streams[0]?.tag);traceSelect.value=traceTag||'';applyFlowTrace();});
traceSelect.addEventListener('change',()=>{traceTag=traceSelect.value||null;applyFlowTrace();});
document.getElementById('cutawayToggle').addEventListener('click',e=>{cutaway=!cutaway;e.currentTarget.classList.toggle('active',cutaway);applyCutaway();});
document.getElementById('thermalToggle').addEventListener('click',()=>setThermal(!thermalMode));
document.getElementById('explodeToggle').addEventListener('click',()=>setExploded(!exploded));
document.getElementById('viewGlobal').addEventListener('click',resetCamera);
const medTags=units.filter(u=>/^HX-[1-5]$/.test(u.tag)||['Flash_1','V-2','Flash-3','flash-4','Flash -5','COND-MED'].includes(u.tag)).map(u=>u.tag);
const crystTags=units.filter(u=>['HEAT-C','CRY-1','RCONV-1','COND-CRYST','MIX-eau final','CL-2'].includes(u.tag)).map(u=>u.tag);
document.getElementById('viewMed').addEventListener('click',()=>focusTags(medTags));document.getElementById('viewCryst').addEventListener('click',()=>focusTags(crystTags));
document.getElementById('fullscreenToggle').addEventListener('click',toggleFullscreen);
const ray=new THREE.Raycaster();ray.params.Line.threshold=.15;const pointer=new THREE.Vector2();let hovered=null;
renderer.domElement.addEventListener('pointermove',ev=>{const r=renderer.domElement.getBoundingClientRect();pointer.x=((ev.clientX-r.left)/r.width)*2-1;pointer.y=-((ev.clientY-r.top)/r.height)*2+1;ray.setFromCamera(pointer,camera);const hit=ray.intersectObjects([...pickables,...flowPickables],false)[0];if(!hit){tooltip.style.display='none';renderer.domElement.style.cursor='grab';hovered=null;return;}renderer.domElement.style.cursor='pointer';const unit=hit.object.userData.equipment,flow=hit.object.userData.flow;let title=unit?`${unit.tag} · ${unit.type}${Number.isFinite(data.thermal?.[unit.tag])?` · ${data.thermal[unit.tag].toFixed(1)} °C`:''}`:flow?`${flow.tag} · ${flow.src||'Entrée externe'} → ${flow.dst||'Sortie externe'}`:'';if(title){tooltip.textContent=title;tooltip.style.display='block';tooltip.style.left=`${Math.min(ev.offsetX+12,stage.clientWidth-260)}px`;tooltip.style.top=`${Math.max(62,ev.offsetY+12)}px`;hovered=hit.object;}});
renderer.domElement.addEventListener('pointerleave',()=>{tooltip.style.display='none';});
renderer.domElement.addEventListener('dblclick',resetCamera);
renderer.domElement.addEventListener('click',()=>{if(!hovered)return;const unit=hovered.userData.equipment;if(unit)selectEquipment(unit,true);else if(hovered.userData.flow)selectFlow(hovered.userData.flow);});
document.getElementById('resetView').addEventListener('click',resetCamera);
document.getElementById('savePng').addEventListener('click',()=>{const old=renderer.getSize(new THREE.Vector2());const pr=renderer.getPixelRatio();renderer.setPixelRatio(1);renderer.setSize(3840,2160,false);camera.aspect=16/9;camera.updateProjectionMatrix();renderer.render(scene,camera);renderer.domElement.toBlob(blob=>{if(blob){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='flowsheet_zld_threejs_4k.png';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000);}renderer.setPixelRatio(pr);renderer.setSize(old.x,old.y,false);camera.aspect=old.x/old.y;camera.updateProjectionMatrix();renderer.render(scene,camera);},'image/png');});
function resize(){const w=stage.clientWidth,h=stage.clientHeight;if(!w||!h)return;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();}
new ResizeObserver(resize).observe(stage);
loading.style.display='none';let previousFrame=performance.now();
renderer.setAnimationLoop(now=>{const dt=Math.min((now-previousFrame)/1000,.05);previousFrame=now;if(playing){elapsed+=dt;for(const record of flowRecords.values()){const active=!traceTag||record.stream.tag===traceTag;for(let j=0;j<PARTICLES_PER_FLOW;j++){const index=record.particleStart+j;if(!active){particlePositions.set([0,-100,0],index*3);continue;}const progress=(record.phase+j/PARTICLES_PER_FLOW+elapsed*speed*1.15/record.curveLength)%1;const point=record.curve.getPointAt(progress);const tangent=record.curve.getTangentAt(progress);const towardCamera=camera.position.clone().sub(point);towardCamera.addScaledVector(tangent,-towardCamera.dot(tangent));if(towardCamera.lengthSq()<1e-6){towardCamera.set(0,1,0).addScaledVector(tangent,-tangent.y);if(towardCamera.lengthSq()<1e-6)towardCamera.set(1,0,0).addScaledVector(tangent,-tangent.x);}point.addScaledVector(towardCamera.normalize(),.12);particlePositions.set(point.toArray(),index*3);}}particleGeometry.attributes.position.needsUpdate=true;}controls.update();renderer.render(scene,camera);});

