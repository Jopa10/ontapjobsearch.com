import evidenceData from "@/generated/published-job-advert-evidence.json";

const labels = {
  qualification: "Qualifications mentioned",
  experience: "Experience mentioned",
  work_arrangement: "Working arrangements mentioned",
  facility_mention: "Facilities mentioned (not verified employers)",
} as const;
const note = "Automatically selected excerpts from the published advert, not verified requirements. Read the full description for context; missing information does not mean a requirement is absent.";

export function AdvertEvidence({ jobId }: { jobId: string }) {
  const data = evidenceData as unknown as Record<string, Record<string, unknown>>;
  const record = Object.prototype.hasOwnProperty.call(data, jobId) ? data[jobId] : undefined;
  if (!record) return null;
  const fields = Object.fromEntries(Object.keys(labels).flatMap((key) => {
    const vals = record[key];
    return Array.isArray(vals) && vals.length && vals.every(v => typeof v === "string") ? [[key, vals]] : [];
  })) as Record<keyof typeof labels, string[]>;
  if (!Object.keys(fields).length) return null;
  const validStatuses = new Set(["required", "preferred", "not_essential", "conditional_or_conflict", "unspecified"]);
  const criteriaStatus: Record<string, string[]> = {};
  const raw = record.criteria_status;
  if (raw && typeof raw === "object" && !Array.isArray(raw)) {
    for (const key of ["qualification", "experience"] as const) {
      const values = (raw as Record<string, unknown>)[key];
      if (Array.isArray(values) && fields[key] && values.length === fields[key].length &&
          values.every(v => typeof v === "string" && validStatuses.has(v))) {
        criteriaStatus[key] = values;
      }
    }
  }
  const payload = { version: 1, source: "published_advert_description", interpretation: "unverified_excerpts_not_eligibility", note, fields,
    ...(Object.keys(criteriaStatus).length ? { criteria_status: criteriaStatus } : {}) };
  return (
    <section id="ontap-advert-evidence-section" aria-label="Advert evidence" style={{ marginTop: 20, color: "#374151" }}>
      <h2 style={{ fontSize: 21, fontWeight: 800, marginBottom: 8 }}>Advert evidence</h2>
      <p style={{ fontSize: 13, lineHeight: 1.5 }}>{note}</p>
      {Object.entries(fields).map(([key, excerpts]) => (
        <div key={key} style={{ marginTop: 12 }}>
          <h3 style={{ fontWeight: 700 }}>{labels[key as keyof typeof labels]}</h3>
          <ul data-evidence-field={key} style={{ listStyleType: "disc", paddingLeft: 20, lineHeight: 1.5 }}>
            {excerpts.map(quote => <li key={quote}>{quote}</li>)}
          </ul>
        </div>
      ))}
      <script id="ontap-advert-evidence" type="application/json" dangerouslySetInnerHTML={{__html: JSON.stringify(payload).replace(/</g, "\\u003c")}} />
    </section>
  );
}
