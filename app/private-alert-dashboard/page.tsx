"use client";
import { useEffect, useState, type FormEvent } from "react";

type Job = {id:string;title:string;employer:string;location:string;region:string;salary:string};
type Dashboard = {date:string;recipient:string;status:string;closesAt:string|null;editable:boolean;active:boolean;preferences:{role:string;location:string;region?:string;salary:string}[];automatic:Job[]|null;manual:Job[]};
const endpoint="/api/job-alerts/private-dashboard";
const jobLink=(id:string)=>"/jobs/"+encodeURIComponent(id);

export default function PrivateAlertDashboard() {
  const [data,setData]=useState<Dashboard|null>(null);
  const [chosen,setChosen]=useState<Job[]>([]);
  const [query,setQuery]=useState("Leeds");
  const [results,setResults]=useState<Job[]>([]);
  const [error,setError]=useState("");
  const [notice,setNotice]=useState("");
  const [busy,setBusy]=useState(false);
  const [now,setNow]=useState(0);
  const [dirty,setDirty]=useState(false);
  async function refresh() {
    setBusy(true);setError("");
    try {
      const r=await fetch(endpoint,{cache:"no-store"});
      if (!r.ok) throw Error(r.status===403?"Enable your private test browser first.":"Dashboard unavailable.");
      const d:Dashboard=await r.json();
      setData(d);setChosen(d.manual);setDirty(false);
    } catch(e){setError(e instanceof Error?e.message:"Dashboard unavailable.");}
    finally{setBusy(false);}
  }
  useEffect(()=>{void refresh(); const timer=setInterval(()=>setNow(Date.now()),1000);setNow(Date.now());return()=>clearInterval(timer);},[]);
  async function search(e:FormEvent){e.preventDefault();setBusy(true);setError("");try{const r=await fetch(endpoint+"?q="+encodeURIComponent(query),{cache:"no-store"});if(!r.ok)throw Error("Search unavailable.");setResults((await r.json()).jobs);}catch{setError("Search unavailable.");}finally{setBusy(false);}}
  async function save(){setBusy(true);setError("");setNotice("");try{const r=await fetch(endpoint,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({ids:chosen.map(j=>j.id)})});if(!r.ok)throw Error((await r.json()).error||"Unable to save.");const d:Dashboard=await r.json();setData(d);setChosen(d.manual);setDirty(false);setNotice("Selections saved. The sender will use them when the window closes.");}catch(e){setError(e instanceof Error?e.message:"Unable to save.");}finally{setBusy(false);}}
  const seconds=data?.closesAt?Math.max(0,Math.ceil((Date.parse(data.closesAt)-now)/1000)):0;
  const editable=Boolean(data?.editable&&seconds>0);
  const automatic=(data?.automatic||[]).filter(j=>!chosen.some(c=>c.id===j.id));
  const combined=[...chosen,...automatic].slice(0,20);
  const box={border:"1px solid #dbe3ee",borderRadius:8,padding:16,margin:"16px 0"};
  function row(j:Job,action?:()=>void,label?:string){return <div key={j.id} style={{padding:"10px 0",borderBottom:"1px solid #e2e8f0"}}><a href={jobLink(j.id)} target="_blank" rel="noreferrer">{j.title}</a><div>{[j.employer,j.location,j.salary].filter(Boolean).join(" · ")}</div>{action&&<button disabled={!editable||busy} onClick={action}>{label}</button>}</div>;}
  return <main style={{maxWidth:1120,margin:"30px auto",padding:20}}><h1>Ontap job alerts — private dashboard</h1><p>Private Leeds trial only. Public alerts remain disabled.</p><p><a href="/private-alert-test">Enable private browser</a> · <button disabled={busy} onClick={()=>{if(!dirty||window.confirm("Discard unsaved selections?"))void refresh();}}>Refresh</button></p>
    {error&&<p role="alert" style={{color:"#b91c1c"}}>{error}</p>}{notice&&<p role="status">{notice}</p>}
    {data&&<><section style={box}><h2>{data.date} · {data.status.replaceAll("_"," ")}</h2><p>{editable?"Time remaining: "+Math.floor(seconds/60)+":"+String(seconds%60).padStart(2,"0"):"Selection window is not open for editing."}</p><p>{data.recipient} — {data.active?"Active":"No active consent"}</p>{data.preferences.map((p,i)=><p key={i}>{[p.role,p.location,p.region,p.salary||"Any salary"].filter(Boolean).join(" · ")}</p>)}</section>
    <section style={box}><h2>Automatic matches</h2>{data.automatic===null?<p>Matcher snapshot not available for this deployment.</p>:data.automatic.length===0?<p>No automatic matches.</p>:data.automatic.map(j=>row(j))}</section>
    <section style={box}><h2>Find additional vacancies</h2><form onSubmit={search}><input aria-label="Search jobs" value={query} onChange={e=>setQuery(e.target.value)} maxLength={120} placeholder="Role, employer or location" /> <button disabled={busy}>Search</button></form>{results.map(j=>row(j,()=>{setChosen(old=>old.length<20&&!old.some(c=>c.id===j.id)?[...old,j]:old);setDirty(true);},chosen.some(c=>c.id===j.id)?"Already selected":"Add"))}</section>
    <section style={box}><h2>Manual additions ({chosen.length}/20)</h2>{chosen.map(j=>row(j,()=>{setChosen(old=>old.filter(c=>c.id!==j.id));setDirty(true);},"Remove"))}<button disabled={!editable||busy||!dirty} onClick={()=>void save()}>{busy?"Working…":"Save selections"}</button>{dirty&&<p role="status">Unsaved changes — save before the window closes.</p>}</section>
    <section style={box}><h2>Proposed email ({combined.length} jobs)</h2><p>Manual additions first, then automatic matches, up to 20. Final delivery rechecks consent, inventory and matches.</p>{combined.map(j=>row(j))}</section></>}
  </main>;
}
