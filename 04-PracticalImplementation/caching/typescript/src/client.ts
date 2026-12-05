// Show which reads the client serves from its response cache.
import { fileURLToPath } from 'node:url';
import type { CacheMode, ReadResourceResult } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';
import { createCatalogClient, readWithInput } from './cache-client.js';

const firstText = (result: ReadResourceResult): string => {
    const content = result.contents[0];
    return content !== undefined && 'text' in content ? content.text : '';
};

// Test fixtures. Real middleware fills these after validating the credential.
const client = createCatalogClient({
    issuer: 'https://issuer.example', subject: 'alice', tenant: 'team-a',
    audience: 'https://contoso.example/mcp', scopes: ['profile:read'],
    credentialId: 'fixture-credential-1', policyRevision: 'fixture-policy-1'
});
await client.connect(new StdioClientTransport({
    command: process.execPath, args: [fileURLToPath(new URL('./server.js', import.meta.url))]
}));
try {
    const text = async (uri: string, cacheMode?: CacheMode) =>
        firstText(await client.readResource({ uri }, cacheMode ? { cacheMode } : undefined));
    const report = async (format: 'csv' | 'json') =>
        firstText(await readWithInput(client, 'report://export', () => ({ action: 'accept', content: { format } })));
    const catalog = await client.listResources();
    const item = 'catalog://items/001';
    console.log(JSON.stringify({
        protocol_version: client.getNegotiatedProtocolVersion(),
        catalog: { ttl_ms: catalog.ttlMs, cache_scope: catalog.cacheScope, resources: catalog.resources.length },
        item_reads: [await text(item), await text(item)],
        live_reads: [await text('status://live'), await text('status://live')],
        profile_reads: [
            await text('account://profile'),
            await text('account://profile'),
            await text('account://profile', 'refresh'),
            await text('account://profile')
        ],
        report_reads: [await report('csv'), await report('json')]
    }, null, 2));
} finally {
    await client.close();
}
