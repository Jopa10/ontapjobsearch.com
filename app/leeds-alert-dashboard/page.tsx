"use client";
import {useEffect,useState,type FormEvent} from "react";

type Job={id:string;title:string;employer:string;salary:string};
type Recipient={id:string;email:string;preferences:{role:string;location:string;salary:string}[]};
type Dashboard={window:{status:string;deadline:string;editable:boolean}|null;recipients:Recipient[];manual:{user_email_id:string;public_job_id:string}[]};
const endpoint="/api/job-alerts/leeds-dashboard";
const btn="rounded-md border border-blue-700 px-4 py-2 font-semibold text-blue-700 disabled:opacity-40";
const link=(id:string)=>"/jobs/"+encodeURIComponent(id);
export default function LeedsAlertDashboard(){
  const [data,setData]=useState<Dashboard|null>(null);
  const [recipient,setRecipient]=useState("");
  const [chosen,setChosen]=useState<string[]>([]);
  const [results,setResults]=useState<Job[]>([]);
  const [query,setQuery]=useState("Leeds");
  const [notice,setNotice]=useState("");
  const [busy,setBusy]=useState(false);
  const [dirty,setDirty]=useState(false);
  const [now,setNow]=useState(0);
  async function refresh(){
    setBusy(true);setNotice("");
    try{
      const r=await fetch(endpoint,{cache:"no-store"});
      if(!r.ok)throw Error(r.status===403?"Enable your private browser; the public pilot must also be configured.":"Dashboard unavailable.");
      const d:Dashboard=await r.json();
      const id=d.recipients.some(x=>x.id===recipient)?recipient:(d.recipients[0]?.id||"");
      setData(d);setRecipient(id);setChosen(d.manual.filter(x=>x.user_email_id===id).map(x=>x.public_job_id));setDirty(false);
    }catch(e){setNotice(e instanceof Error?e.message:"Dashboard unavailable.");}finally{setBusy(false);}
  }
  useEffect(()=>{void refresh();setNow(Date.now());const t=setInterval(()=>setNow(Date.now()),1000);return()=>clearInterval(t);},[]);
  const editable=Boolean(data?.window?.editable&&Date.parse(data.window.deadline)>now);
  const current=data?.recipients.find(x=>x.id===recipient);
  async function search(e:FormEvent){
    e.preventDefault();setBusy(true);setNotice("");
    try{const r=await fetch(endpoint+"?q="+encodeURIComponent(query),{cache:"no-store"});if(!r.ok)throw Error("Search unavailable.");setResults((await r.json()).jobs);}
    catch{setNotice("Search unavailable.");}finally{setBusy(false);}
  }
  async function save(){
    setBusy(true);setNotice("");
    try{
      const r=await fetch(endpoint,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({recipient,ids:chosen})});
      if(!r.ok)throw Error((await r.json()).error||"Save failed.");
      setData(old=>old?{...old,manual:[...old.manual.filter(x=>x.user_email_id!==recipient),...chosen.map(id=>({user_email_id:recipient,public_job_id:id}))]}:old);
      setDirty(false);setNotice("Saved for this subscriber only.");
    }catch(e){setNotice(e instanceof Error?e.message:"Save failed.");}finally{setBusy(false);}
  }
  return <main className="mx-auto max-w-5xl p-5">
    <h1 className="text-2xl font-bold">Leeds pilot — manual selections</h1>
    <p className="my-3">Select one subscriber at a time. Saved manual jobs will be included alongside automatic matches when the window closes.</p>
    <div className="flex gap-3"><a className="text-blue-700 underline" href="/private-alert-test">Enable private browser</a><button className={btn} disabled={busy} onClick={()=>{if(!dirty||window.confirm("Discard unsaved selections?"))void refresh();}}>Refresh</button></div>
    {notice&&<p role="status" className="my-3">{notice}</p>}
    {data&&<>
      <p className="my-4 font-semibold">{editable?"Window closes at "+new Date(data.window!.deadline).toLocaleTimeString("en-GB",{timeZone:"Europe/London",hour:"2-digit",minute:"2-digit"}):"No editable selection window."}</p>
      <label className="block font-semibold" htmlFor="subscriber">Subscriber ({data.recipients.length})</label>
      <select className="my-2 w-full rounded border p-2" id="subscriber" disabled={busy||!data.recipients.length} value={recipient} onChange={e=>{if(dirty&&!window.confirm("Discard unsaved selections?"))return;const id=e.target.value;setRecipient(id);setChosen(data.manual.filter(x=>x.user_email_id===id).map(x=>x.public_job_id));setDirty(false);setNotice("");}}>
        {!data.recipients.length&&<option value="">No confirmed subscribers</option>}
        {data.recipients.map(x=><option key={x.id} value={x.id}>{x.email}</option>)}
      </select>
      {current&&<><section className="my-4 rounded border p-4"><h2 className="font-bold">Saved preferences</h2>{current.preferences.map((p,i)=><p key={i}>{[p.role,p.location,p.salary||"Any salary"].join(" · ")}</p>)}</section>
        <form className="my-4 flex gap-2" onSubmit={search}><input aria-label="Search Leeds jobs" className="w-full rounded border p-2" value={query} onChange={e=>setQuery(e.target.value)} maxLength={120}/><button className={btn} disabled={busy}>Search</button></form>
        {results.map(j=><div key={j.id} className="flex items-center justify-between gap-3 border-b py-3"><div><a className="font-semibold text-blue-700 underline" target="_blank" rel="noreferrer" href={link(j.id)}>{j.title}</a><p>{[j.employer,j.salary].filter(Boolean).join(" · ")}</p></div><button className={btn} disabled={!editable||busy||chosen.includes(j.id)||chosen.length>=20} onClick={()=>{setChosen(old=>[...old,j.id]);setDirty(true);setNotice("");}}>{chosen.includes(j.id)?"Selected":"Add"}</button></div>)}
        <section className="my-4 rounded border p-4"><h2 className="font-bold">Manual additions ({chosen.length}/20)</h2>{chosen.map(id=><div key={id} className="flex items-center justify-between gap-3 py-2"><a className="text-blue-700 underline" href={link(id)} target="_blank" rel="noreferrer">{results.find(j=>j.id===id)?.title||"View job "+id}</a><button className={btn} disabled={!editable||busy} onClick={()=>{setChosen(old=>old.filter(x=>x!==id));setDirty(true);setNotice("");}}>Remove</button></div>)}<button className={btn} disabled={!editable||busy||!dirty} onClick={()=>void save()}>Save selections</button>{dirty&&<p>Unsaved changes.</p>}</section></>}
    </>}
  </main>;
}
