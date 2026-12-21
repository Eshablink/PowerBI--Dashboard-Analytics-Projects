import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {select,summarize,rankThemes,csvCell} from './analytics.mjs';
const rows=JSON.parse(readFileSync(new URL('./data.json',import.meta.url)));
test('source counts and labels',()=>{const s=summarize(rows);assert.equal(s.total,1000);assert.equal(s.unique,262);assert.deepEqual(s.counts,{Positive:521,Negative:344,Neutral:135})});
test('dedup deterministic after filters',()=>{assert.equal(select(rows,{unique:true}).length,262);assert.deepEqual(select([...rows].reverse(),{unique:true}),select(rows,{unique:true}));});
test('combined filters and no results',()=>{const x=select(rows,{year:'2021',country:'India',sentiment:'Negative'});assert.ok(x.length>0);assert.ok(x.every(r=>r.date.startsWith('2021')&&r.country==='India'&&r.sentiment==='Negative'));assert.equal(select(rows,{search:'zzzzzzzzzzzz'}).length,0)});
test('theme grouping and safe export',()=>{const a=rankThemes(rows);assert.ok(a.every(t=>t.count>=t.negative));assert.equal(select(rows,{theme:a[0].name}).length,a[0].count);assert.equal(csvCell('=1+1'),'"\'=1+1"')});
