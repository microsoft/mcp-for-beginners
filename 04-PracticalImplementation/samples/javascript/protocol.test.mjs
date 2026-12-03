import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createInterface } from 'node:readline';
import { fileURLToPath } from 'node:url';
import test from 'node:test';
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';
import {
  CLIENT_CAPABILITIES_META_KEY,
  CLIENT_INFO_META_KEY,
  PROTOCOL_VERSION_META_KEY,
  SERVER_INFO_META_KEY,
} from '@modelcontextprotocol/server';

const SPEC = '2026-07-28';
const samples = [
  ['JavaScript', new URL('./index.js', import.meta.url), 'search://audit'],
  ['TypeScript', new URL('../typescript/build/index.js', import.meta.url), 'test://audit'],
];

for (const [language, entrypoint, resourceUri] of samples) {
  test(`${language}: modern discovery, every feature and validation`, { timeout: 20000 }, async () => {
    const sent = [];
    const transport = new StdioClientTransport({
      command: process.execPath,
      args: [fileURLToPath(entrypoint)],
      stderr: 'pipe',
    });
    const send = transport.send.bind(transport);
    transport.send = async (message, options) => {
      sent.push(structuredClone(message));
      await send(message, options);
    };
    const client = new Client(
      { name: 'practical-sample-tests', version: '1.0.0' },
      { versionNegotiation: { mode: { pin: SPEC } } },
    );
    try {
      await client.connect(transport, { timeout: 5000 });
      const discovery = await client.discover();
      assert.deepEqual(discovery.supportedVersions, [SPEC]);
      const tools = await client.listTools();
      assert.deepEqual(tools.tools.map(tool => tool.name), ['completion']);
      assert.deepEqual((await client.listTools()).tools, tools.tools);
      const result = await client.callTool({
        name: 'completion',
        arguments: { model: 'demo-model', prompt: 'dependency compatibility check' },
      });
      assert.notEqual(result.isError, true);
      assert.equal(JSON.parse(result.content[0].text).model, 'demo-model');
      const invalid = await client.callTool({
        name: 'completion', arguments: { model: 'unsupported', prompt: 'must fail' },
      });
      assert.equal(invalid.isError, true);
      const templates = await client.listResourceTemplates();
      assert.equal(templates.resourceTemplates.length, 1);
      const resource = await client.readResource({ uri: resourceUri });
      assert.equal(JSON.parse(resource.contents[0].text).length, 3);
      assert.deepEqual((await client.listResources()).resources, []);
      assert.equal(client.getServerCapabilities().prompts, undefined);
      assert.equal(sent.some(message => message.method === 'initialize'), false);
      assert.equal(sent.some(message => message.method === 'notifications/initialized'), false);
      const request = sent.find(message => message.method === 'tools/call');
      assert.equal(request.params._meta[PROTOCOL_VERSION_META_KEY], SPEC);
      assert.equal(request.params._meta[CLIENT_INFO_META_KEY].name, 'practical-sample-tests');
      assert.ok(request.params._meta[CLIENT_CAPABILITIES_META_KEY]);
    } finally {
      await client.close();
      await transport.close();
    }
  });

  test(`${language}: raw result metadata and unsupported version`, { timeout: 15000 }, async () => {
    const child = spawn(process.execPath, [fileURLToPath(entrypoint)], {
      stdio: ['pipe', 'pipe', 'pipe'],
    });
    child.stderr.resume();
    const lines = createInterface({ input: child.stdout });
    const pending = new Map();
    lines.on('line', line => {
      const message = JSON.parse(line);
      pending.get(message.id)?.resolve(message);
    });
    child.on('error', error => {
      for (const waiting of pending.values()) waiting.reject(error);
    });
    child.on('exit', code => {
      for (const waiting of pending.values()) waiting.reject(new Error(`Server exited: ${code}`));
    });
    const request = (id, method, version) => new Promise((resolve, reject) => {
      const finish = (callback, value) => {
        clearTimeout(timer);
        pending.delete(id);
        callback(value);
      };
      const timer = setTimeout(() => finish(reject, new Error(`No reply to ${method}`)), 5000);
      pending.set(id, {
        resolve: message => finish(resolve, message),
        reject: error => finish(reject, error),
      });
      child.stdin.write(`${JSON.stringify({
        jsonrpc: '2.0', id, method,
        params: {
          _meta: {
            [PROTOCOL_VERSION_META_KEY]: version,
            [CLIENT_INFO_META_KEY]: { name: 'raw-practical-test', version: '1.0.0' },
            [CLIENT_CAPABILITIES_META_KEY]: {},
          },
        },
      })}\n`);
    });
    try {
      const unsupported = await request(1, 'tools/list', '2099-01-01');
      assert.equal(unsupported.error.code, -32022);
      const listed = await request(2, 'tools/list', SPEC);
      assert.equal(listed.result.resultType, 'complete');
      assert.equal(listed.result.ttlMs, 0);
      assert.equal(listed.result.cacheScope, 'private');
      assert.equal(listed.result._meta[SERVER_INFO_META_KEY].version, '1.0.0');
    } finally {
      lines.close();
      if (child.exitCode === null && child.signalCode === null) {
        const exited = once(child, 'exit');
        child.kill();
        await exited;
      }
    }
  });
}
