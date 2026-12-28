"use client";

import { useEffect, useRef, useState, type FormEvent, type MouseEvent } from "react";
import { googleAiUkDiagnosticEventName, sessionReferralForApplyClick } from "@/lib/session-referral";
import { buildApplyClickParameters, type ApplyClickDetails } from "@/lib/apply-click-tracking";
import { isCpcJobAlertEligible } from "@/lib/cpc-job-alerts";
import { JOB_ALERT_CONSENT_TEXT } from "@/lib/job-alert-consent";
import { isWhatJobs, WHATJOBS_APPLY_PATH, WHATJOBS_ANALYTICS_ORIGIN } from "@/lib/whatjobs-apply";

type AlertState = "editing" | "saving" | "saved" | "failed";

function minimumPayFromAdvert(value: string): string {
  const text = value.trim();
  if (!text || /\b(?:salary not stated|competitive|negotiable|up to)\b/i.test(text)) return "";
  const match = text.match(/£?\s*(\d[\d,]*(?:\.\d+)?)\s*(k)?(?:\s*(?:-|–|—|to)\s*£?\s*(\d[\d,]*(?:\.\d+)?)\s*(k)?)?/i);
  if (!match) return "";

  const lower = Number(match[1].replace(/,/g, ""));
  if (!Number.isFinite(lower) || lower <= 0) return "";
  const thousands = match[2] || (match[4] && lower < 1000 ? "k" : "");
  const unit = text.match(/\bper\s+(?:hour|day|week|month|year)\b|\b(?:ph|pa)\b|(?<=\d)ph\b|(?<=\d)pa\b|p\.a\./i)?.[0];
  const period = unit || (lower * (thousands ? 1000 : 1) >= 1000 ? "per year" : "");
  if (!period) return "";
  return `£${match[1]}${thousands} ${period}`;
}

export default function ApplyButton({
  apply_url, job_id, title, employer, location, region, source, slice_path, salary_text = "",
}: ApplyClickDetails) {
  const gatedWhatJobs = isWhatJobs(source);
  const [open, setOpen] = useState(false);
  const [state, setState] = useState<AlertState>("editing");
  const [email, setEmail] = useState("");
  const [role, setRole] = useState(title);
  const [alertLocation, setAlertLocation] = useState(location);
  const [includeRegion, setIncludeRegion] = useState(Boolean(region && region !== location));
  const [salary, setSalary] = useState(minimumPayFromAdvert(salary_text));
  const [errorMessage, setErrorMessage] = useState("");
  const [website, setWebsite] = useState("");
  const [consent, setConsent] = useState(false);
  const [signupAttemptId, setSignupAttemptId] = useState("");
  const emailRef = useRef<HTMLInputElement>(null);
  const [privateBrowser, setPrivateBrowser] = useState(false);
  const recommendation = useRef("");
  const recordRecommendation = (event: "email_job_click" | "apply_click") => {
    if (!recommendation.current) return;
    void fetch("/api/job-alerts/recommendation", { method: "POST", keepalive: true,
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ token: recommendation.current, job: job_id, event }) }).catch(() => {});
  };
  useEffect(() => {
    recommendation.current = new URLSearchParams(window.location.hash.slice(1)).get("ontap-rec") || "";
    if (recommendation.current) recordRecommendation("email_job_click");
  }, [job_id]);
  useEffect(() => {
    if (!sessionStorage.getItem("ontap_private_alert_test")) return;
    let active = true;
    fetch("/api/job-alerts/private-browser", { cache: "no-store" }).then(r => r.ok ? r.json() : null).then(r => { if (active && r?.enabled === true) setPrivateBrowser(true); }).catch(() => {});
    return () => { active = false; };
  }, []);
  const eligible = (process.env.NEXT_PUBLIC_CPC_JOB_ALERTS_ENABLED === "true" || privateBrowser) && isCpcJobAlertEligible(source, apply_url);

  useEffect(() => { if (open && window.matchMedia("(min-width: 701px)").matches) emailRef.current?.focus(); }, [open]);

  useEffect(() => {
    if (!open) return;
    const handleEscape = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      closeDialog();
    };
    window.addEventListener("keydown", handleEscape);
    return () => window.removeEventListener("keydown", handleEscape);
  }, [open]);

  const trackClick = (eventName: string = "apply_click") => {
    const gtag = (window as Window & { gtag?: (...args: unknown[]) => void }).gtag;
    if (typeof gtag !== "function") return;
    const referral = sessionReferralForApplyClick(sessionStorage, document.referrer, window.location.search);
    const parameters = {
      ...buildApplyClickParameters(
        { apply_url: gatedWhatJobs ? WHATJOBS_ANALYTICS_ORIGIN : apply_url, job_id, title, employer, location, region, source, slice_path },
        window.location.pathname
      ),
      ...referral,
    };
    gtag("event", eventName, parameters);
    const diagnostic = googleAiUkDiagnosticEventName(eventName, referral);
    if (diagnostic) gtag("event", diagnostic, parameters);
  };

  const continueToEmployer = () => {
    trackClick("apply_onward_click");
    recordRecommendation("apply_click");
    window.open(apply_url, "_blank", "noopener,noreferrer");
    setOpen(false);
  };

  const handleApplyClick = (event: MouseEvent<HTMLAnchorElement>) => {
    if (!eligible) { trackClick(); trackClick("apply_onward_click"); recordRecommendation("apply_click"); return; }
    event.preventDefault();
    trackClick();
    setRole(title);
    setAlertLocation(location);
    setIncludeRegion(Boolean(region && region !== location));
    setSalary(minimumPayFromAdvert(salary_text));
    setConsent(false);
    setSignupAttemptId(window.crypto.randomUUID());
    setState("editing");
    setErrorMessage("");
    trackClick("alert_box_shown");
    setOpen(true);
  };

  const closeDialog = () => {
    trackClick("alert_box_dismissed");
    setOpen(false);
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!consent || !signupAttemptId) {
      setErrorMessage("Please confirm you want Ontap job-alert emails before saving.");
      setState("failed");
      return;
    }
    setState("saving");
    setErrorMessage("");
    try {
      const response = await fetch("/api/job-alerts", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ email, jobId: job_id, role, location: alertLocation, salary, includeRegion, website, consent, signupAttemptId }),
      });
      if (!response.ok) {
        const result = (await response.json().catch(() => null)) as { error?: string } | null;
        throw new Error(result?.error || "We couldn’t save your alert right now.");
      }
      trackClick("alert_signup_saved");
      setState("saved");
    } catch (error) {
      setErrorMessage(error instanceof Error ? error.message : "We couldn’t save your alert right now.");
      setState("failed");
    }
  };

  // A native submit opens the supplier destination in a new tab even without JS.
  // No browser-visible tracking URL, prefetchable redirect or extra confirmation.
  if (gatedWhatJobs) {
    return (
      <form action={WHATJOBS_APPLY_PATH} method="post" target="_blank" rel="noopener"
        onSubmit={() => { trackClick(); trackClick("apply_onward_click"); recordRecommendation("apply_click"); }}
        style={{ display: "inline-block", margin: 0 }}>
        <input type="hidden" name="job_id" value={job_id} />
        <button type="submit"
          style={{ display: "inline-block", background: "#2563eb", color: "#fff", border: "none", borderRadius: 8, padding: "10px 16px", cursor: "pointer", fontSize: 16, fontFamily: "inherit" }}>
          Apply Now
        </button>
      </form>
    );
  }

  return (
    <>
      <a href={apply_url} target="_blank" rel="noopener noreferrer" onClick={handleApplyClick}
        style={{ display: "inline-block", background: "#2563eb", color: "#fff", border: "none", borderRadius: 8, padding: "10px 16px", cursor: "pointer", fontSize: 16, textDecoration: "none" }}>
        Apply Now
      </a>
      {open ? (
        <div className="cpc-job-alert-backdrop" onMouseDown={event => { if (event.target === event.currentTarget) closeDialog(); }}>
          <section className="cpc-job-alert-dialog" role="dialog" aria-modal="true"
            aria-labelledby={state === "editing" || state === "saving" ? "job-alert-title" : "job-alert-result"}>
            <button type="button" aria-label="Close alert signup" onClick={closeDialog}
              style={{ position: "absolute", right: 17, top: 13, width: 36, height: 36, border: 0, borderRadius: "50%", background: "#f1f5f9", color: "#475569", fontSize: 23, cursor: "pointer" }}>×</button>
            {state === "saved" || state === "failed" ? (
              <div style={{ paddingTop: 22 }}>
                <h2 id="job-alert-result" style={{ margin: "0 42px 8px 0", fontSize: 25, lineHeight: 1.25 }}>
                  {state === "saved" ? "Your alert is saved" : "Your alert wasn’t saved"}
                </h2>
                <p role="status" style={{ color: "#475569", lineHeight: 1.5 }}>
                  {state === "saved" ? "Your alert is saved alongside your existing alerts. Matches are combined into one daily email, with duplicate jobs removed. Unsubscribe stops all alerts." : errorMessage + " You can still continue to the employer without an alert."}
                </p>
                {state === "failed" ? <button type="button" onClick={() => setState("editing")} style={{ marginRight: 14, padding: "11px 15px", border: "1px solid #cbd5e1", borderRadius: 7, background: "#fff", color: "#1d4ed8", font: "inherit", cursor: "pointer" }}>Try again</button> : null}
                <button type="button" onClick={continueToEmployer} style={{ marginTop: 10, border: 0, borderRadius: 7, padding: "12px 15px", background: "#1d4ed8", color: "#fff", font: "inherit", fontWeight: 700, cursor: "pointer" }}>Continue to the employer</button>
              </div>
            ) : (
              <form className="cpc-job-alert-form" onSubmit={handleSubmit}>
                <div className="cpc-job-alert-fields">
                <div className="cpc-job-alert-eyebrow" style={{ color: "#64748b", fontSize: 12, fontWeight: 700, letterSpacing: ".045em" }}>BEFORE YOU CONTINUE TO THE EMPLOYER</div>
                <h2 id="job-alert-title" style={{ margin: "8px 42px 8px 0", fontSize: 25, lineHeight: 1.25 }}>Get alerts for this job + similar roles</h2>
                
                <label htmlFor="job-alert-email" style={{ display: "block", margin: "12px 0 5px", fontSize: 14, fontWeight: 600 }}>Email address</label>
                <input ref={emailRef} id="job-alert-email" type="email" autoComplete="email" required disabled={state === "saving"} maxLength={254} value={email} onChange={event => { setEmail(event.target.value); setConsent(false); setSignupAttemptId(window.crypto.randomUUID()); }} placeholder="you@example.com"
                  style={{ width: "100%", height: 42, padding: "9px 11px", border: "1px solid #cbd5e1", borderRadius: 6, background: "#fff", color: "#171717", font: "inherit" }} />
                <div className="cpc-job-alert-preference-panel" style={{ margin: "10px 0", padding: "10px 12px", background: "#f8fafc", border: "1px solid #dbe3ee", borderRadius: 8 }}>
                  <div style={{ marginBottom: 6, fontSize: 14, fontWeight: 600 }}>New alert preferences — change anything</div>
                  <div className="cpc-job-alert-preferences">
                    {([["Job clicked on + similar roles", role, setRole], ["Location", alertLocation, setAlertLocation], ["Minimum pay (optional)", salary, setSalary]] as const).map(([label, value, setValue]) => (
                      <label key={label} style={{ display: "block", margin: "4px 0", color: "#475569", fontSize: 14 }}>
                        {label}
                        <input type="text" required={label === "Job clicked on + similar roles" || label === "Location"} disabled={state === "saving"} maxLength={120} value={value} onChange={event => { setValue(event.target.value); setConsent(false); setSignupAttemptId(window.crypto.randomUUID()); }} placeholder={label === "Minimum pay (optional)" ? "e.g. £13 per hour or £32,000 per year" : undefined}
                          style={{ display: "block", width: "100%", height: 38, marginTop: 3, padding: "8px 10px", border: "1px solid #cbd5e1", borderRadius: 6, background: "#fff", color: "#171717", font: "inherit" }} />
                        {label === "Minimum pay (optional)" ? <span style={{ display: "block", marginTop: 3, color: "#64748b", fontSize: 11, lineHeight: 1.3 }}>Leave blank for any pay, or enter the minimum pay you’d consider.</span> : null}
                      </label>
                    ))}
                  </div>
                </div>
                {region && region !== location ? <label style={{ display: "flex", gap: 9, alignItems: "flex-start", margin: "8px 0 2px", color: "#334155", fontSize: 14, lineHeight: 1.4 }}><input type="checkbox" checked={includeRegion} disabled={state === "saving"} onChange={event => { setIncludeRegion(event.target.checked); setConsent(false); setSignupAttemptId(window.crypto.randomUUID()); }} style={{ width: 26, height: 26, flex: "0 0 26px", marginTop: 0, accentColor: "#2563eb" }} /><span>Also include the wider region: <strong>{region === "Yorkshire - West" ? "West Yorkshire" : region}</strong></span></label> : null}
                </div>
                <div className="cpc-job-alert-actions">
                <label style={{ display: "flex", gap: 9, alignItems: "flex-start", margin: "10px 0 8px", color: "#334155", fontSize: 13, lineHeight: 1.45 }}>
                  <input type="checkbox" required checked={consent} disabled={state === "saving"} onChange={event => { setConsent(event.target.checked); setSignupAttemptId(window.crypto.randomUUID()); }} style={{ width: 26, height: 26, flex: "0 0 26px", marginTop: 0, accentColor: "#2563eb" }} />
                  <span>{JOB_ALERT_CONSENT_TEXT}</span>
                </label>
                {!consent ? <p style={{ margin: "4px 0 8px", color: "#64748b", fontSize: 12, lineHeight: 1.4 }}>Tick the box above to save an alert. “No thanks” continues without one.</p> : null}
                <button type="submit" disabled={state === "saving" || !consent} style={{ width: "100%", border: 0, borderRadius: 7, padding: "12px 15px", background: state === "saving" ? "#94a3b8" : consent ? "#1d4ed8" : "#94a3b8", color: "#fff", font: "inherit", fontWeight: 700, cursor: state === "saving" ? "wait" : consent ? "pointer" : "not-allowed" }}>
                  {state === "saving" ? "Saving your alert…" : "Yes — save alert and continue to apply"}
                </button>
                <button type="button" disabled={state === "saving"} onClick={continueToEmployer} style={{ display: "block", width: "fit-content", margin: "4px auto 0", padding: "8px 0", border: 0, background: "transparent", color: "#1d4ed8", font: "inherit", textDecoration: "underline", cursor: "pointer" }}>No thanks — continue to apply</button>
                <p style={{ margin: "6px 0 0", color: "#64748b", fontSize: 12, lineHeight: 1.4 }}>Save up to 10 different alerts per email. New preferences add an alert. Matches arrive in one daily email. Unsubscribe stops all alerts.</p>
                </div>
                <label aria-hidden="true" style={{ position: "absolute", left: -10000, width: 1, height: 1, overflow: "hidden" }}>Leave this field empty<input tabIndex={-1} autoComplete="off" name="website" value={website} onChange={event => setWebsite(event.target.value)} /></label>
              </form>
            )}
          </section>
        </div>
      ) : null}
    </>
  );
}
