// fv-tts: private text to speech for FuryVocab videos (Deepgram Aura 2 on Workers AI). Needs header X-Key.
const V = { helena: 1, hera: 1, orion: 1, apollo: 1 };
export default {
  async fetch(req, env) {
    if (req.headers.get("X-Key") !== env.KEY) return new Response("forbidden", { status: 403 });
    const u = new URL(req.url), v = (u.searchParams.get("v") || "helena").toLowerCase(), t = (u.searchParams.get("t") || "").trim();
    if (!V[v] || !t || t.length > 1000) return new Response("bad", { status: 400 });
    const r = await env.AI.run("@cf/deepgram/aura-2-en", { text: t, speaker: v, encoding: "mp3" }, { returnRawResponse: true });
    return new Response(await r.arrayBuffer(), { headers: { "Content-Type": "audio/mpeg" } });
  }
};
