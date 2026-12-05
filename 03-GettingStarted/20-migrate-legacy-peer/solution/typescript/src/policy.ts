/**
 * The lab's one deliberate departure from the letter of the spec, as
 * engineering practice: a permission error on the `server/discover` probe is
 * no evidence of either era, so the client stops instead of falling back.
 * SDK 2.4.0's `'auto'` mode reads an unrecognized JSON-RPC error on the
 * stdio probe, such as `-32010`, as legacy evidence and sends `initialize`;
 * this guard refuses that send.
 */
import type { Transport } from '@modelcontextprotocol/client';

import type { WireTrace } from './trace.js';

/** The implementation-defined code the frozen peers use for "permission denied". */
export const PERMISSION_DENIED = -32010;

export class PermissionDeniedError extends Error {
    override readonly name = 'PermissionDeniedError';
}

/**
 * Refuse to send `initialize` after the in-place probe was denied. It needs
 * the probe in the same trace, so use it with an in-place stdio transport,
 * not the base `StdioClientTransport`, which probes on a sibling process.
 */
export function refusePermissionFallback(transport: Transport, trace: WireTrace): void {
    const send = transport.send.bind(transport);
    transport.send = async (message, options) => {
        const probe = trace.replyTo('server/discover');
        if ('method' in message && message.method === 'initialize' && probe?.error?.code === PERMISSION_DENIED) {
            throw new PermissionDeniedError(
                `server/discover was denied (${probe.error.code}: ${probe.error.message}); fix the credentials instead of falling back`
            );
        }
        return send(message, options);
    };
}
