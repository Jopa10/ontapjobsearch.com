"use client";
import { useEffect, useState, type FormEvent } from "react";

type Job = {id:string;title:string;employer:string;location:string;region:string;salary:string};
type Dashboard = {date:string;recipient:string;status:string;closesAt:string|null;editable:boolean;active:boolean;preferences:{role:string;location:string;region?:string;salary:string;signupDate?:string|null;signupEmployer?:string|null;signupJobPublicId?:string|null}[];automatic:Job[]|null;manual:Job[]};
const endpoint="/api/job-alerts/private-dashboard";
const jobLink=(id:string)=>"/jobs/"+encodeURIComponent(id);
const salaryText=(value:string)=>value.replace(/£(\d{4,})(?![\d.,])/g,(_,n:string)=>"£"+Number(n).toLocaleString("en-GB"));
const signupDate=(value?:string|null)=>value&&!Number.isNaN(Date.parse(value))?new Intl.DateTimeFormat("en-GB",{day:"numeric",month:"long",year:"numeric",timeZone:"Europe/London"}).format(new Date(value)):"Not recorded";
const buttonClass="inline-flex items-center justify-center rounded-md border border-blue-700 bg-white px-4 py-2 text-sm font-semibold text-blue-700 hover:bg-blue-50 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700 disabled:cursor-not-allowed disabled:border-slate-300 disabled:text-slate-500 disabled:bg-slate-100";
const primaryClass="inline-flex items-center justify-center rounded-md bg-blue-700 px-5 py-2.5 font-semibold text-white hover:bg-blue-800 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700 disabled:cursor-not-allowed disabled:bg-slate-200 disabled:text-slate-500";
const linkClass="font-semibold text-blue-700 underline underline-offset-2 hover:text-blue-900";
const headingClass="mb-3 text-lg font-bold text-slate-900";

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
  function row(j:Job,action?:()=>void,label?:string){
    const alreadySelected=label==="Already selected";
    return <div key={j.id} className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-200 py-3 last:border-b-0">
      <div className="min-w-0 flex-1"><a className={linkClass} href={jobLink(j.id)} target="_blank" rel="noreferrer">{j.title}</a><div className="mt-1 text-sm text-slate-700">{[j.employer,j.location,salaryText(j.salary||"")].filter(Boolean).join(" · ")}</div></div>
      {action&&(alreadySelected?<span className="text-sm font-medium text-slate-600">Already selected</span>:<button type="button" className={buttonClass} disabled={!editable||busy||(label==="Add"&&chosen.length>=20)} onClick={action}>{label}</button>)}
    </div>;
  }
  return <main style={{maxWidth:1120,margin:"30px auto",padding:20}}>
    <h1 className="text-2xl font-bold text-slate-900">Ontap job alerts — private dashboard</h1>
    <p className="mt-2 text-slate-700">Private Leeds trial only. Public alerts remain disabled.</p>
    <div className="mt-3 flex flex-wrap items-center gap-4"><a className={linkClass} href="/private-alert-test">Enable private browser</a><button type="button" className={buttonClass} disabled={busy} onClick={()=>{if(!dirty||window.confirm("Discard unsaved selections?"))void refresh();}}>Refresh</button></div>
    {error&&<p role="alert" className="mt-3 rounded-md bg-red-50 p-3 text-red-800">{error}</p>}
    {notice&&<p role="status" className="mt-3 rounded-md bg-green-50 p-3 text-green-800">{notice}</p>}
    {data&&<>
      <section style={box}>
        <h2 className={headingClass}>{data.date} · {data.status.replaceAll("_"," ")}</h2>
        <p className="font-semibold">{editable?"Time remaining: "+Math.floor(seconds/60)+":"+String(seconds%60).padStart(2,"0"):"Selection window is not open for editing."}</p>
        <p className="mt-2">{data.recipient} — {data.active?"Active":"No active consent"}</p>
        {data.preferences.map((p,i)=><div className="mt-3 border-t border-slate-200 pt-3" key={i}><p><strong>Signed up as:</strong> {[p.role,p.signupEmployer||"Employer not recorded",p.location,p.region,salaryText(p.salary||"Any salary")].filter(Boolean).join(" · ")}</p><p className="mt-1 text-sm text-slate-700"><strong>Signup date:</strong> {signupDate(p.signupDate)}</p></div>)}
      </section>
      <section style={box}><h2 className={headingClass}>Automatic matches</h2>{data.automatic===null?<p>Matcher snapshot not available for this deployment.</p>:data.automatic.length===0?<p>No automatic matches.</p>:data.automatic.map(j=>row(j))}</section>
      <section style={box}><h2 className={headingClass}>Find additional vacancies</h2>
        <form onSubmit={search} className="flex flex-wrap items-center gap-3"><input className="min-w-0 flex-1 rounded-md border border-slate-400 bg-white px-3 py-2 text-slate-900 focus:outline focus:outline-2 focus:outline-blue-700" aria-label="Search jobs" value={query} onChange={e=>setQuery(e.target.value)} maxLength={120} placeholder="Role, employer or location" /> <button type="submit" className={primaryClass} disabled={busy}>Search</button></form>
        <p className="mt-2 text-sm text-slate-600">Open a job title to review it, then use Add to include it in your manual selections.</p>
        {results.map(j=>row(j,()=>{setChosen(old=>old.length<20&&!old.some(c=>c.id===j.id)?[...old,j]:old);setDirty(true);setNotice("");},chosen.some(c=>c.id===j.id)?"Already selected":"Add"))}
      </section>
      <section style={box}><h2 className={headingClass}>Manual additions ({chosen.length}/20)</h2>
        {chosen.map(j=>row(j,()=>{setChosen(old=>old.filter(c=>c.id!==j.id));setDirty(true);setNotice("");},"Remove"))}
        <div className="mt-4 border-t border-slate-200 pt-4"><button type="button" className={primaryClass} disabled={!editable||busy||!dirty} onClick={()=>void save()}>{busy?"Working…":"Save selections"}</button>
          {dirty?<p className="mt-2 font-medium text-amber-800" role="status">Unsaved changes — save before the window closes.</p>:notice?<p className="mt-2 font-medium text-green-800" role="status">{notice}</p>:<p className="mt-2 text-sm text-slate-600">No unsaved changes.</p>}
        </div>
      </section>
      <section style={box}><h2 className={headingClass}>Proposed email ({combined.length} jobs)</h2><p className="text-sm text-slate-700">Manual additions first, then automatic matches, up to 20. Final delivery rechecks consent, inventory and matches.</p>{combined.map(j=>row(j))}</section>
    </>}
  </main>;
}
