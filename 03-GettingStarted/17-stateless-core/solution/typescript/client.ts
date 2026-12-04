import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const version = '2026-07-28';
const urlIndex = process.argv.indexOf('--url');
const client = new Client({ name: 'stateless-learner', version: '1.0.0' }, {
    // Auto probes a disposable stdio process; this list forbids legacy fallback.
    versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } },
    supportedProtocolVersions: [version]
});
const transport = urlIndex < 0
    ? new StdioClientTransport({ command: process.execPath, args: [fileURLToPath(new URL('./server.js', import.meta.url))] })
    : new StreamableHTTPClientTransport(new URL(process.argv[urlIndex + 1]!), {
        requestInit: { headers: { Authorization: 'Bearer local-alice' } }
    });
try {
    await client.connect(transport);
    assert.equal(client.getProtocolEra(), 'modern');
    console.log(`Discovered ${version}: modern`);
    const tools = await client.listTools();
    console.log('Tools: ' + tools.tools.map(tool => tool.name).join(', '));
    const basket = await client.callTool({ name: 'create_basket', arguments: {} });
    assert.equal(basket.isError, undefined);
    const data = basket.structuredContent;
    assert.ok(data && typeof data === 'object' && !Array.isArray(data) && 'basket_id' in data);
    assert.ok(typeof data.basket_id === 'string');
    const result = await client.callTool({
        name: 'add_document', arguments: { basket_id: data.basket_id, document: 'guide' }
    });
    assert.equal(result.isError, undefined);
    console.log(JSON.stringify(result.structuredContent));
} finally {
    await client.close();
}
