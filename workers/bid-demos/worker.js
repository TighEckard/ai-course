const BASE = "https://raw.githubusercontent.com/TighEckard/ai-course/claude/project-thread-exop36/bid-demos/";
// Folders served as whole static sites. Every other demo is a single index.html.
const MULTI = ["larl-v2"];
const TYPES = { html: "text/html; charset=utf-8", js: "text/javascript; charset=utf-8", css: "text/css; charset=utf-8", webp: "image/webp", jpg: "image/jpeg", png: "image/png", svg: "image/svg+xml", woff2: "font/woff2", txt: "text/plain; charset=utf-8" };
const notFound = () => new Response("Not found", { status: 404 });
export default {
  async fetch(request) {
    const url = new URL(request.url);
    let dir = url.hostname.endsWith(".ovoa.ai") ? url.hostname.split(".")[0] : url.searchParams.get("d");
    let parts = url.pathname.split("/").filter(Boolean);
    if (url.hostname === "demos.ovoa.ai") dir = parts.shift();
    if (!dir || !/^[a-z0-9-]+$/.test(dir)) return notFound();
    let file = "index.html";
    let ext = "html";
    if (MULTI.includes(dir)) {
      if (parts[0] === dir) parts.shift();
      if (parts.some((p) => !/^[A-Za-z0-9_][A-Za-z0-9._-]*$/.test(p))) return notFound();
      const last = parts[parts.length - 1] || "";
      if (!last.includes(".")) parts.push("index.html");
      file = parts.join("/");
      ext = file.split(".").pop().toLowerCase();
      if (!TYPES[ext]) return notFound();
    }
    const r = await fetch(BASE + dir + "/" + file, { cf: { cacheTtl: 300, cacheEverything: true } });
    if (!r.ok) return notFound();
    return new Response(r.body, { headers: { "content-type": TYPES[ext], "cache-control": "public, max-age=300" } });
  },
};
