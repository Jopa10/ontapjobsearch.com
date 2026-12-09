import { createHmac, timingSafeEqual } from "node:crypto";

export function decodeRecommendation(token: string, secret: string, jobId: string): { send: string; job: string } | null {
  if (!secret || token.length > 1024) return null;
  const [payload, signature, extra] = token.split(".");
  if (!payload || !signature || extra || !/^[a-f0-9]{64}$/.test(signature) || !/^[A-Za-z0-9_-]+$/.test(payload)) return null;
  const expected = createHmac("sha256", secret).update("recommendation:" + payload).digest();
  if (!timingSafeEqual(expected, Buffer.from(signature, "hex"))) return null;
  try {
    const value = JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
    if (value.v !== 1 || value.job !== jobId || typeof value.send !== "string" ||
        !/^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/.test(value.send)) return null;
    return { send: value.send, job: value.job };
  } catch { return null; }
}
