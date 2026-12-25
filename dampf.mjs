// R141: Modelldaten eindampfen (Konsole). Normalen als 4 Byte, Farben als 8 Byte statt 12 bzw. 16, gleiche Eckpunkte nur einmal.
// Reine Rechnung auf Feldern, damit sie ohne Browser pruefbar ist: {name:{array,itemSize}} -> {attrs,index,vorher,nachher}
const kl=v=>v<-1?-1:v>1?1:v;
export function normalen(a){const n=a.length/3,o=new Int8Array(n*4);for(let i=0;i<n;i++){o[i*4]=Math.round(kl(a[i*3])*127);o[i*4+1]=Math.round(kl(a[i*3+1])*127);o[i*4+2]=Math.round(kl(a[i*3+2])*127);}return o;}
// Farben ueber 1 (Leuchten) passen nicht in 0..1 - dann bleibt das Feld, wie es ist
export function farben(a){for(let i=0;i<a.length;i++)if(!(a[i]>=0&&a[i]<=1))return null;const o=new Uint16Array(a.length);for(let i=0;i<a.length;i++)o[i]=Math.round(a[i]*65535);return o;}
export function eindampfen(ein,mitIndex=true){const n=ein.position.array.length/3,attrs={};let vorher=0;
 for(const [k,{array,itemSize}] of Object.entries(ein)){vorher+=array.byteLength;let q=null;
  if(k==='normal'&&itemSize===3&&array instanceof Float32Array)q={array:normalen(array),itemSize:4,normalized:true};
  else if(k==='color'&&itemSize===4&&array instanceof Float32Array){const f=farben(array);if(f)q={array:f,itemSize:4,normalized:true};}
  attrs[k]=q||{array,itemSize,normalized:!!ein[k].normalized};}
 let index=null;
 if(mitIndex){const L=Object.values(attrs).map(q=>({q,w:q.array.BYTES_PER_ELEMENT*q.itemSize/4}));
  if(L.every(l=>Number.isInteger(l.w))){for(const l of L)l.u=new Uint32Array(l.q.array.buffer,l.q.array.byteOffset,n*l.w);
   let m=1;while(m<n*2)m<<=1;const tab=new Int32Array(m).fill(-1),erst=new Uint32Array(n),idx=new Uint32Array(n);let z=0;
   for(let i=0;i<n;i++){let h=2166136261;for(const {u,w} of L)for(let j=0;j<w;j++){h=Math.imul(h^u[i*w+j],16777619);h^=h>>>15;}
    let s=(h>>>0)&(m-1);for(;;s=(s+1)&(m-1)){const e=tab[s];if(e<0){tab[s]=z;erst[z]=i;idx[i]=z++;break;}const p=erst[e];let gleich=true;for(const {u,w} of L){for(let j=0;j<w;j++)if(u[p*w+j]!==u[i*w+j]){gleich=false;break;}if(!gleich)break;}if(gleich){idx[i]=e;break;}}}
   const st=L.reduce((a,l)=>a+l.w*4,0),ib=z>65535?4:2;
   if(z*st+n*ib<n*st){for(const {q,u,w} of L){const o=new q.array.constructor(z*q.itemSize),ou=new Uint32Array(o.buffer);for(let i=0;i<z;i++){const p=erst[i];for(let j=0;j<w;j++)ou[i*w+j]=u[p*w+j];}q.array=o;}index=ib===2?new Uint16Array(idx):idx;}}}
 let nachher=index?index.byteLength:0;for(const q of Object.values(attrs))nachher+=q.array.byteLength;return {attrs,index,vorher,nachher};}
