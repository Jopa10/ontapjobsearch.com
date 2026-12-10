"use client";

import { useRef, useState, type FormEvent } from "react";

export default function UnsubscribeForm({ token }: { token: string }) {
  const [pending, setPending] = useState(false);
  const submitted = useRef(false);
  function submit(event: FormEvent<HTMLFormElement>) {
    if (submitted.current) { event.preventDefault(); return; }
    submitted.current = true;
    setPending(true);
  }
  return (
    <form method="post" action="/api/job-alerts/unsubscribe" onSubmit={submit} aria-busy={pending}>
      <input type="hidden" name="token" value={token} />
      <button type="submit" disabled={pending} style={{ border: 0, borderRadius: 7, padding: "12px 16px", background: pending ? "#64748b" : "#1d4ed8", color: "#fff", font: "inherit", fontWeight: 700, cursor: pending ? "wait" : "pointer" }}>
        {pending ? "Unsubscribing…" : "Unsubscribe"}
      </button>
      <p role="status" aria-live="polite">{pending ? "Updating your email preferences…" : ""}</p>
    </form>
  );
}
