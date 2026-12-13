import test from 'node:test';
import assert from 'node:assert/strict';
import { startStack, research, OPENAI_KEY, SERP_KEY } from './helpers.js';

// With OPENAI_API_KEY and SERPAPI_API_KEY set on the server, visitors search and draft without keys.

async function serverKeyStack(t, config = {}) {
  const stack = await startStack({ config: { openaiApiKey: OPENAI_KEY, serpapiApiKey: SERP_KEY, ...config } });
  t.after(() => stack.close());
  return stack;
}

test('server keys: session reports keys present and never returns them', async (t) => {
  const stack = await serverKeyStack(t);
  const r = await stack.client().get('/api/session');
  assert.equal(r.status, 200);
  assert.deepEqual(
    { hasOpenAI: r.json.hasOpenAI, hasSerpapi: r.json.hasSerpapi, serverKeys: r.json.serverKeys },
    { hasOpenAI: true, hasSerpapi: true, serverKeys: true },
  );
  assert.ok(!r.text.includes(OPENAI_KEY) && !r.text.includes(SERP_KEY));
});

test('server keys: a visitor with no saved keys can research and draft', async (t) => {
  const stack = await serverKeyStack(t);
  const client = stack.client();
  const res = await research(client);
  assert.ok(client.cookie, 'research starts a session to hold its results');
  assert.ok(res.ideas.length >= 3);
  const items = res.ideas.slice(0, 3).map((idea) => ({ ideaId: idea.id, notes: '', ctaUrl: '' }));
  const d = await client.post('/api/draft/linkedin', { runId: res.runId, items });
  assert.equal(d.status, 200, d.text);
  assert.equal(d.json.results.length, 3);
});

test('without server keys, research still asks for keys', async (t) => {
  const stack = await startStack();
  t.after(() => stack.close());
  const client = stack.client();
  const r = await client.post('/api/research', { mode: '24h' });
  assert.equal(r.status, 401);
  assert.equal(r.json.error.code, 'keys_missing');
  assert.equal((await client.get('/api/session')).json.serverKeys, false);
  assert.equal(client.cookie, '');
});
