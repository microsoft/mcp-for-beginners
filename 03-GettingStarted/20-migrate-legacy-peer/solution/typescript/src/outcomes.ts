/**
 * Unsupported isn't a failure. A missing capability or tool is something you
 * can learn without sending the request; an error from a request you did send
 * is a failure, and it never selects a protocol era.
 */
import { ProtocolError } from '@modelcontextprotocol/client';
import type { Client } from '@modelcontextprotocol/client';

export interface Outcome {
    readonly status: 'ok' | 'unsupported' | 'failed';
    readonly detail: string;
    readonly structured?: unknown;
}

function failure(error: unknown): Outcome {
    if (error instanceof ProtocolError) {
        return { status: 'failed', detail: `JSON-RPC error ${error.code}: ${error.message}` };
    }
    return { status: 'failed', detail: error instanceof Error ? error.message : String(error) };
}

/**
 * Call a tool, reporting a missing capability or tool as unsupported. It
 * always lists tools first: SDK 2.4.0 checks `structuredContent` against a
 * tool's `outputSchema` only when an earlier `listTools()` cached that schema.
 */
export async function tryTool(client: Client, name: string, args: Record<string, unknown>): Promise<Outcome> {
    if (client.getServerCapabilities()?.tools === undefined) {
        return { status: 'unsupported', detail: "the peer doesn't advertise the tools capability" };
    }
    let listed;
    try {
        listed = await client.listTools();
    } catch (error) {
        return failure(error);
    }
    if (!listed.tools.some(tool => tool.name === name)) {
        return { status: 'unsupported', detail: `the peer doesn't list a tool named '${name}'` };
    }
    let result;
    try {
        result = await client.callTool({ name, arguments: args });
    } catch (error) {
        return failure(error);
    }
    if (result.isError === true) {
        return { status: 'failed', detail: 'the tool reported an error' };
    }
    return { status: 'ok', detail: 'structured content matched the output schema', structured: result.structuredContent };
}

/** List resources, or report unsupported without sending anything. */
export async function tryResources(client: Client): Promise<Outcome> {
    if (client.getServerCapabilities()?.resources === undefined) {
        return { status: 'unsupported', detail: "the peer doesn't advertise the resources capability" };
    }
    try {
        const listed = await client.listResources();
        return { status: 'ok', detail: `${listed.resources.length} resources` };
    } catch (error) {
        return failure(error);
    }
}
