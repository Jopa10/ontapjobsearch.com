"use client";
import { useState, type FormEvent } from "react";

export default function PrivateAlertTestPage() {
  const [code, setCode] = useState("");
  const [message, setMessage] = useState("");
  async function activate(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const response = await fetch("/api/job-alerts/private-browser", {method:"POST", headers:{"content-type":"application/json"}, body:JSON.stringify({code})});
      if (!response.ok) { setMessage("Private test unavailable or incorrect code."); return; }
      sessionStorage.setItem("ontap_private_alert_test", "1");
      setCode("");
      setMessage("Private browser enabled. Open a Leeds vacancy in this same tab.");
    } catch { setMessage("Could not enable private testing."); }
  }
  return <main style={{maxWidth:500,margin:"40px auto",padding:24}}><h1>Private email test</h1><form onSubmit={activate}><label>Access code <input type="password" required value={code} onChange={e=>setCode(e.target.value)} /></label><button type="submit">Enable private test</button></form><p role="status">{message}</p><a href="/">Continue to Ontap</a></main>;
}
