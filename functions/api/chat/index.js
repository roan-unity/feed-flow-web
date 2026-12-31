/* POST /api/chat: the site chat is SWITCHED OFF (2026-12-31, founder's decision) until the privacy page
   describes it. Nothing a visitor types is forwarded anywhere. To bring it back, restore this file from git history:
   it called handleChat in functions/_chat/chat-core.js. */

export function onRequest() {
  return new Response(JSON.stringify({ code: 'chat_off', message: 'The chat is switched off. Write to support@tryfeedflow.app.' }), {
    status: 503,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}
