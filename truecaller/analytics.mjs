export const themes = [
 ['Caller identification',/caller ident|caller id|unknown (number|caller)|identif(y|ies|ying)|wrong name|number lookup/i],
 ['Spam protection',/spam|unwanted calls|block(ing|ed)? calls/i],
 ['Privacy & data',/privacy|data collection|permission/i],
 ['Performance & reliability',/crash|slow|battery|drain|bug|performance|load|freeze|flawless/i],
 ['Updates & changes',/update|new version/i],
 ['Ads & subscription',/\bad(s|vertisements)?\b|subscription|premium|pay|expensive/i]
];
export const topicMatches=(r,name)=>themes.find(t=>t[0]===name)?.[1].test(r.text)??false;
export function select(rows,f={}){let x=rows.filter(r=>(!f.year||r.date.startsWith(f.year))&&(!f.country||r.country===f.country)&&(!f.sentiment||r.sentiment===f.sentiment)&&(!f.rating||r.rating===+f.rating)&&(!f.search||r.text.toLowerCase().includes(f.search.toLowerCase()))&&(!f.theme||topicMatches(r,f.theme)));if(f.unique){const seen=new Set();x=[...x].sort((a,b)=>a.date.localeCompare(b.date)||a.id.localeCompare(b.id)).filter(r=>{const t=r.text.trim().toLowerCase();if(seen.has(t))return false;seen.add(t);return true})}return x}
export function summarize(rows){const total=rows.length,counts={Positive:0,Negative:0,Neutral:0};let sum=0,spam=0;for(const r of rows){counts[r.sentiment]++;sum+=r.rating;spam+=Number(r.spam)}return {total,counts,avg:total?sum/total:null,spam,unique:new Set(rows.map(r=>r.text.trim().toLowerCase())).size}}
export function rankThemes(rows){return themes.map(([name,re])=>{const group=rows.filter(r=>re.test(r.text));return {name,count:group.length,negative:group.filter(r=>r.sentiment==='Negative').length}}).sort((a,b)=>b.count-a.count)}
export const csvCell=x=>'"'+String(x??'').replace(/^[\s]*[=+@-]/,m=>"'"+m).replaceAll('"','""')+'"';
