// P24 固定基线。仅使用 Node.js 内置模块，所有输入来自同一版本。
function audit(read) {
const check=(ok,msg)=>{if(!ok) throw Error(msg)}
function csv(name){
 const lines=read('data/'+name+'.csv').trimEnd().split(/\r?\n/)
 const parse=l=>{check(l.startsWith('"')&&l.endsWith('"'),name);return l.slice(1,-1).split('","').map(x=>x.replaceAll('""','"'))}
 const head=parse(lines.shift())
 return lines.map(l=>{const v=parse(l);check(v.length===head.length,name+' CSV');return Object.fromEntries(head.map((k,i)=>[k,v[i]]))})
}
const key=(rows,k)=>{const m=new Map(rows.map(r=>[r[k],r]));check(m.size===rows.length&&!m.has(''),'重复或空字段 '+k);return m}
const rows=csv('behaviors'),sources=csv('sources'),byId=key(rows,'behavior_id'),refs=key(sources,'source_id')
key(sources,'url')
const geo=key(csv('P23-combined'),'market'),cells=csv('P23-member-topics')
const inputs=['P17-A-community-practices','P17-B-community-practices','P17-C-within-market','P17-D-motives','P17-E-digital-help','P18-lived-experiences','P19-scenes','P20-lives','P21-lives','P22-lives','P23-lives']
const batch=new Map(),terms=new Set(),from=new Map()
for(const name of inputs){
 const n=name.slice(0,3)
 for(const r of csv(name)){
  const id=r.behavior_id,b=byId.get(id)
  check(b&&b.market===r.market&&b.sources===r.source_ids,id+' 关联')
  if(r.reported_result)check(b.fact.includes(r.reported_result),id+' 转述')
  if(batch.has(id)){check(name==='P17-C-within-market'&&from.get(id)===name,id+' 重复');continue}
  batch.set(id,n);from.set(id,name)
  if(r.indicator){
   const k=r.market+'|'+r.indicator
   check(!terms.has(k)&&r.source_location&&r.date_scope&&r.interpretation_limit&&r.followup_question&&r.indicator===b.candidate_terms,id+' 题项')
   terms.add(k)
  }
 }
}
const reviews=csv('P23-review'),personal=new Set(reviews.filter(r=>r.evidence_form.includes('访谈')).map(r=>r.behavior_id))
const covered=new Set(),paired=new Set()
for(const r of cells){
 const k=r.market+'|'+r.theme
 check(!covered.has(k)&&geo.get(r.market).scope==='联合国会员国',k)
 covered.add(k)
 const ids=r.behavior_ids.split(',')
 check(ids.length===+r.count,k)
 for(const id of ids){
  const b=byId.get(id)
  check(!paired.has(id)&&b.market===r.market&&b.domain===r.theme,id+' 归组')
  paired.add(id)
 }
}
const direct=new Set(csv('P19-scenes').filter(r=>r.verification==='原文段落').map(r=>r.behavior_id))
// 以下按档案编号整体留出。涉及重复主题、偏好及本次不能打开的原文，详见 P24 报告。
const skip=new Set('KE-004 VC-008 VC-010 GH-004 US-015 IN-009 IN-011 SG-002 TH-011 TH-012 KH-001 ID-010 LK-002 DE-016 GB-019 CA-013 US-019 US-020 KE-002 ET-001 PK-001 CA-016 US-031 LK-003 BD-002 SG-004 ZA-004 PE-002 US-036'.split(' '))
const meta=new Map(),counts={},byBatch={},used=new Set(),groups={},proof=[],dups=[],seen=new Set()
function classify(n,r) {
 const t=r.candidate_terms,id=r.behavior_id
 if(skip.has(id))return
 if(n==='P17'||n==='P18'||n==='P19'){
  if(n==='P19'&&!direct.has(id))return
  return ['场景',r.local_name]
 }
 if(n==='P20'){
  if('adolescent-birth methods postpone'.split(' ').includes(t))return ['人口指标',t]
  if('connected lonely partner romance loved'.split(' ').includes(t))return ['感受',t]
  if('borrow retirement distance meals neighbour shared-interest work-school early-union extended muslim-faith muslim-friends remit saving-circle decision caregiver transfers later-neighbours first-birth senegal-care friends-ethnicity'.split(' ').includes(t))return ['行为与处境',t]
 }
 if(n==='P21'){
  if(/^joint-(A008|A170|A173)$/.test(t))return ['感受',t]
  if(/^joint-(F028B_WVS7|F066_EVS5)$/.test(t))return ['行为与处境','prayer']
  if(/^joint-(X007|X011|X013|X026_01|E025|E026|E027|F028|A074)$/.test(t))return ['行为与处境',t]
  if(!t.startsWith('joint-')&&!['asian-marriage','mh-before18','asian-friends'].includes(t))return ['补充调查',t]
 }
 if(n==='P22'&&'bw-status ab-money-choice km-cash-control st-safety st-meeting ab-money-earnings'.split(' ').includes(t))return ['补充调查',t]
 if(n==='P23'&&!personal.has(id)&&!(/^(gyts-|unicef-justify|mc-norms|df-prefer|nr-discipline|gq-support|cv-Q85B|er-post|li-vote|retirement)/.test(t)))return ['补充调查',t]
}
for(const b of rows){
 const id=b.behavior_id,cc=b.market,n=batch.get(id)
 check(id.startsWith(cc+'-')&&b.fact&&b.segment&&b.counterevidence&&geo.has(cc),id+' 内容')
 for(const s of b.sources.split(','))check(/^https?:\/\//.test(refs.get(s)?.url),id+' 来源 '+s)
 if(!meta.has(cc))meta.set(cc,{all:0,pass:0})
 const m=meta.get(cc);m.all++
 const sel=classify(n,b)
 if(!sel)continue
 const [cl,term]=sel,unit=cc+'|'+term
 if(seen.has(unit)){check(term==='prayer',unit);dups.push([id,unit]);continue}
 seen.add(unit)
 m.pass++;m[cl]=(m[cl]||0)+1
 for(const s of b.sources.split(','))used.add(s)
 counts[cl]=(counts[cl]||0)+1
 byBatch[n]=(byBatch[n]||0)+1
 const {region,scope}=geo.get(cc)
 const z=groups[region]??={areas:0,members:0,pass:0}
 if(m.pass===1){z.areas++;if(scope==='联合国会员国')z.members++}
 z.pass++
 proof.push([id,cc,n,cl,term,b.sources])
}
for(const [cc,m] of meta)check(m.all===+geo.get(cc).all_cards,cc+' 数目')
check(skip.size===Array.from(skip).filter(id=>batch.has(id)).length,'排除项')
check(rows.length===11443&&sources.length===1556&&terms.size===10907&&batch.size===11217,'基线已变，须切回 P24')
check(cells.length===1351&&covered.size===1351&&paired.size===10461,'覆盖表')
check(proof.length>=4000&&!proof.some(x=>personal.has(x[0])),'验收')
const fields=Object.keys(counts)
const area=[['market','market_zh','scope','region','全部档案','纳入','未纳入',...fields,'纳入编号']]
for(const [cc,m] of [...meta].sort(([x],[y])=>x.localeCompare(y))){
 const a=geo.get(cc)
 area.push([cc,a.market_zh,a.scope,a.region,m.all,m.pass,m.all-m.pass,...fields.map(k=>m[k]||0),proof.filter(x=>x[1]===cc).map(x=>x[0]).join(',')])
}
const encode=a=>a.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\n')+'\n'
const result={total:rows.length,sources:sources.length,areas:meta.size,matched:batch.size,topics:terms.size,paired:paired.size,cells:covered.size,individuals:[...personal],accepted:proof.length,urls:used.size,counts,byBatch,groups,dups,thin:area.slice(1).filter(r=>r[5]<5).map(r=>r[0])}
return {result,area:encode(area),proof:encode([['behavior_id','market','batch','group','unit','source_ids'],...proof])}
}

const fs = require('node:fs')
const {result,area,proof} = audit(p=>fs.readFileSync(p,'utf8'))
for(const [p,v] of [['data/P24-areas.csv',area],['data/P24-reviewed.csv',proof]]){
 if(fs.readFileSync(p,'utf8')!==v)throw Error(p+' 与复算结果不一致')
}
console.log(JSON.stringify(result,null,2))
