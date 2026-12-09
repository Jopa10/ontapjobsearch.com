import assert from "node:assert/strict";
import test from "node:test";
import { createHmac } from "node:crypto";
import { decodeRecommendation } from "../lib/email-recommendation-token";

test("only an authentic token for the selected job is accepted", () => {
  const send = "12345678-1234-4234-8234-123456789abc";
  const payload = Buffer.from(JSON.stringify({ v: 1, send, job: "job-1" })).toString("base64url");
  const signature = createHmac("sha256", "test-secret").update("recommendation:" + payload).digest("hex");
  const token = payload + "." + signature;
  assert.deepEqual(decodeRecommendation(token, "test-secret", "job-1"), { send, job: "job-1" });
  assert.equal(decodeRecommendation(token, "wrong-secret", "job-1"), null);
  assert.equal(decodeRecommendation(token, "test-secret", "job-2"), null);
  assert.equal(decodeRecommendation(payload + "." + "0".repeat(64), "test-secret", "job-1"), null);
  assert.equal(decodeRecommendation(token + ".extra", "test-secret", "job-1"), null);
});
