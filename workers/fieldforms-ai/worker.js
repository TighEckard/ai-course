// fieldforms-ai: live demonstration model for fieldforms.ovoa.ai (sample data only).
// Bindings needed: AI (Workers AI), CAPS (KV namespace). No secrets.
// Hard caps keep daily use well inside the Workers AI free allocation (10,000 neurons/day).
const DAILY = { summarize: 200, extract: 40 };   // whole site per day
const PER_IP = { summarize: 15, extract: 5 };    // per visitor per day
const ORIGINS = ["https://fieldforms.ovoa.ai", "https://bid-demos.ovoa.workers.dev"];
const TEXT_MODEL = "@cf/meta/llama-3.1-8b-instruct-fp8";
const VISION_MODEL = "@cf/meta/llama-3.2-11b-vision-instruct";

const SUM_SYS = `You turn a child welfare caseworker's rough visit notes into a clear, professional case-note summary.
Rules:
- Use ONLY facts stated in the notes. Never add names, ages, dates, services, findings or conclusions that are not in the notes.
- If something is unclear, keep it vague rather than guessing.
- Third person, past tense, plain professional language, no headings, no bullet points.
- One paragraph of findings (who was seen, where, what was observed, what was said, any concerns).
- Then a blank line and "Follow-up: ..." only if the notes mention a follow-up task, and "Next visit: ..." only if the notes mention one.
- If the notes are not about a home or placement visit, reply exactly: NOT_A_VISIT_NOTE
- Output only the summary text.`;

const EXT_PROMPT = `This is a scanned court order. Read it and return ONLY a JSON object with these keys, using exact text from the page, or null if not present:
{"cause_number":"","placement":"","parenting_time":"","report_due":"","next_hearing":"","order_date":""}`;

function cors(origin) {
  const o = ORIGINS.includes(origin) ? origin : ORIGINS[0];
  return { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Vary": "Origin" };
}
const j = (obj, status, h) => new Response(JSON.stringify(obj), { status, headers: { ...h, "Content-Type": "application/json" } });

async function take(env, kind, ip) {
  const day = new Date().toISOString().slice(0, 10);
  const ipHash = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(ip + day)))].slice(0, 8).map(b => b.toString(16).padStart(2, "0")).join("");
  const gk = `g:${kind}:${day}`, ik = `i:${kind}:${day}:${ipHash}`;
  const [g, i] = await Promise.all([env.CAPS.get(gk), env.CAPS.get(ik)]);
  if (+g >= DAILY[kind]) return "daily";
  if (+i >= PER_IP[kind]) return "visitor";
  await Promise.all([env.CAPS.put(gk, String(+g + 1), { expirationTtl: 172800 }), env.CAPS.put(ik, String(+i + 1), { expirationTtl: 172800 })]);
  return null;
}

export default {
  async fetch(req, env) {
    const h = cors(req.headers.get("Origin") || "");
    if (req.method === "OPTIONS") return new Response(null, { headers: h });
    if (req.method !== "POST") return j({ ok: true, service: "fieldforms demo model" }, 200, h);
    if (!ORIGINS.includes(req.headers.get("Origin") || "")) return j({ error: "origin" }, 403, h);
    const path = new URL(req.url).pathname;
    const ip = req.headers.get("CF-Connecting-IP") || "unknown";
    let body; try { body = await req.json(); } catch { return j({ error: "bad json" }, 400, h); }
    try {
      if (path === "/summarize") {
        const notes = String(body.notes || "").slice(0, 3000).trim();
        if (notes.length < 20) return j({ error: "too short" }, 400, h);
        const cap = await take(env, "summarize", ip); if (cap) return j({ error: "cap", cap }, 429, h);
        const r = await env.AI.run(TEXT_MODEL, { messages: [{ role: "system", content: SUM_SYS }, { role: "user", content: "Visit notes:\n" + notes }], max_tokens: 450, temperature: 0.2 });
        return j({ text: (r.response || "").trim(), model: "demonstration model" }, 200, h);
      }
      if (path === "/extract") {
        const b64 = String(body.image || "").replace(/^data:image\/\w+;base64,/, "");
        if (!b64 || b64.length > 1400000) return j({ error: "image" }, 400, h);
        const cap = await take(env, "extract", ip); if (cap) return j({ error: "cap", cap }, 429, h);
        const bytes = [...Uint8Array.from(atob(b64), c => c.charCodeAt(0))];
        const r = await env.AI.run(VISION_MODEL, { prompt: EXT_PROMPT, image: bytes, max_tokens: 300, temperature: 0 });
        const m = (r.response || "").match(/\{[\s\S]*\}/);
        return j({ fields: m ? JSON.parse(m[0]) : null, raw: m ? undefined : r.response, model: "demonstration model" }, 200, h);
      }
      return j({ error: "not found" }, 404, h);
    } catch (e) { return j({ error: "model", detail: String(e).slice(0, 200) }, 502, h); }
  }
};
