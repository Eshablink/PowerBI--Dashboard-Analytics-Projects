export const avg=(rows,k)=>rows.length?rows.reduce((s,r)=>s+r[k],0)/rows.length:null;
export function decode(data){
 if(!data?.columns||!Array.isArray(data.rows)||!data.meta)throw Error("Invalid catalog file");
 return data.rows.map(row=>Object.fromEntries(data.columns.map((k,i)=>[k,row[i]])));
}
export function filterRows(rows,{genre="",search="",explicit="",min=0}={}){
 const q=search.trim().toLowerCase();
 return rows.filter(r=>(!genre||r.genre===genre)&&(!q||(r.track+" "+r.artist).toLowerCase().includes(q))&&(explicit===""||r.explicit===Number(explicit))&&r.popularity>=Number(min));
}
export function summary(rows){return {n:rows.length,mean:avg(rows,"popularity"),high:rows.length?rows.filter(r=>r.popularity>=70).length/rows.length:null,artists:new Set(rows.map(r=>r.lead)).size};}
export function rank(rows,key,min=1){const map=new Map();for(const r of rows){const g=map.get(r[key])||{name:r[key],n:0,total:0,high:0};g.n++;g.total+=r.popularity;g.high+=Number(r.popularity>=70);map.set(r[key],g);}return [...map.values()].filter(x=>x.n>=min).map(x=>({...x,mean:x.total/x.n,share:x.high/x.n})).sort((a,b)=>b.mean-a.mean||b.n-a.n||a.name.localeCompare(b.name));}
export function histogram(rows){const bins=Array(10).fill(0);for(const r of rows)bins[Math.min(9,Math.floor(r.popularity/10))]++;return bins;}
export function correlation(rows,key){if(rows.length<5)return null;const x=avg(rows,key),y=avg(rows,"popularity");let num=0,xx=0,yy=0;for(const r of rows){const a=r[key]-x,b=r.popularity-y;num+=a*b;xx+=a*a;yy+=b*b;}return xx&&yy?num/Math.sqrt(xx*yy):null;}
export function sortedRows(rows,key){return [...rows].sort((a,b)=>key==="track"?a.track.localeCompare(b.track)||a.id.localeCompare(b.id):b[key]-a[key]||a.id.localeCompare(b.id));}
export function csv(rows){const keys=["track","artist","genre","popularity","energy","danceability","valence","tempo","duration_min","explicit"];const quote=value=>{let s=String(value??"");if(typeof value==="string"&&/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"';};return [keys.join(","),...rows.map(r=>keys.map(k=>quote(r[k])).join(","))].join("\r\n");}
