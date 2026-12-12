// POST /tap counts presses of an App Store button (WEBSITE_TOOLS.md section 4), and arrivals from a source.
// Body: {"path": "/tools/milk-timer", "button": "website_tool_milk_timer", "source": "milkology"}.
// button "visit" = a visit arriving from that source (a partner ?ref= link, a utm_source, or a referring site),
// sent once per visit on the landing page. "source" is optional (older pages send none).
// Stores only "date|path|button|source -> count". No IP address, no user agent, no cookie, no identifier.
// Needs a KV namespace bound as TAP_COUNTS. Without that binding it does nothing and answers 204.
// Called from analytics.js with sendBeacon on every App Store button press.

const PATH = /^\/[a-z0-9\/_-]{0,120}$/;
const BUTTON = /^[a-z0-9_]{1,60}$/;
const SOURCE = /^[a-z0-9_.-]{1,60}$/;

export async function onRequestPost({ request, env }) {
  const kv = env.TAP_COUNTS;
  if (!kv) return new Response(null, { status: 204 });
  let body;
  try {
    body = JSON.parse(await request.text());
  } catch {
    return new Response(null, { status: 400 });
  }
  const path = String(body?.path || "");
  const button = String(body?.button || "");
  const source = String(body?.source || "").toLowerCase();
  if (!PATH.test(path) || !BUTTON.test(button)) return new Response(null, { status: 400 });
  if (source && !SOURCE.test(source)) return new Response(null, { status: 400 });
  const day = new Date().toISOString().slice(0, 10);
  const key = source ? `${day}|${path}|${button}|${source}` : `${day}|${path}|${button}`;
  // KV has no atomic increment, so two presses in the same instant can count as one. Fine for a press count.
  const count = parseInt((await kv.get(key)) || "0", 10) + 1;
  await kv.put(key, String(count), { expirationTtl: 60 * 60 * 24 * 400 });
  return new Response(null, { status: 204 });
}

export function onRequest() {
  return new Response(null, { status: 405, headers: { Allow: "POST" } });
}
