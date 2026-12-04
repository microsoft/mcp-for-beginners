import { createInterface } from 'node:readline/promises';
import { fileURLToPath } from 'node:url';
import { Client, isInputRequiredResult, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'note-learner', version: '1.0.0' }, {
    versionNegotiation: { mode: { pin: '2026-07-28' } },
    capabilities: { elicitation: { form: {} } }, inputRequired: { autoFulfill: false }
});
const urlIndex = process.argv.indexOf('--url');
const transport = urlIndex < 0
    ? new StdioClientTransport({ command: process.execPath, args: [fileURLToPath(new URL('./server.js', import.meta.url))] })
    : new StreamableHTTPClientTransport(new URL(process.argv[urlIndex + 1]!), {
        requestInit: { headers: { Authorization: 'Bearer local-alice' } }
    });
let terminal: ReturnType<typeof createInterface> | undefined;
try {
    await client.connect(transport);
    const parameters = { name: 'preview_note', arguments: { topic: 'MCP' } };
    const pending = await client.request({ method: 'tools/call', params: parameters }, { allowInputRequired: true });
    if (!isInputRequiredResult(pending)) throw new Error('Expected input_required');
    terminal = createInterface({ input: process.stdin, output: process.stdout });
    console.log('input_required: original request has ended');
    const responses: Record<string, unknown> = {};
    for (const [key, request] of Object.entries(pending.inputRequests ?? {})) {
        if (request.method !== 'elicitation/create' || request.params.mode === 'url') throw new Error('Unsupported request');
        console.log(request.params.message);
        const answer = (await terminal.question('brief / detailed / decline / cancel: ')).trim();
        responses[key] = answer === 'brief' || answer === 'detailed'
            ? { action: 'accept', content: { style: answer } }
            : { action: answer === 'decline' ? 'decline' : 'cancel' };
    }
    // The SDK assigns a fresh id. Echo the opaque token byte-for-byte.
    const complete = await client.request({ method: 'tools/call', params: {
        ...parameters, inputResponses: responses, requestState: pending.requestState
    } }, { allowInputRequired: true });
    if (isInputRequiredResult(complete)) throw new Error('Another input round requested; restart the exercise');
    console.log('complete: ' + JSON.stringify(complete.content));
} finally {
    terminal?.close();
    await client.close();
}
