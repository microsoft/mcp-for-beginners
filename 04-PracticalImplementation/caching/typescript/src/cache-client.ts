// Cache catalog results per authorization context, and keep MRTR rounds out of the cache.
import { createHash } from 'node:crypto';
import {
    Client, isInputRequiredResult, type ElicitRequest, type ElicitResult, type ReadResourceResult,
    type ResponseCacheStore
} from '@modelcontextprotocol/client';

export const SPEC = '2026-07-28';

/** Context supplied by trusted middleware after it validates a credential. Not a token validator. */
export interface AuthorizationContext {
    issuer: string;
    subject: string;
    tenant: string;
    audience: string;
    scopes: readonly string[];
    credentialId: string;
    policyRevision: string;
}

/** Separate credentials and effective permissions, even for one subject. */
export function cachePartition(context: AuthorizationContext): string {
    const fields = [
        context.issuer, context.subject, context.tenant, context.audience,
        [...context.scopes].sort(), context.credentialId, context.policyRevision
    ];
    return createHash('sha256').update(JSON.stringify(fields)).digest('hex');
}

/**
 * Create a client whose private cache entries belong to one authorization context.
 *
 * Auto-fulfilment is off. SDK 2.4.0 `readResource()` would otherwise store a result
 * reached through `input_required` rounds; the specification forbids caching it.
 */
export function createCatalogClient(context: AuthorizationContext, store?: ResponseCacheStore): Client {
    return new Client({ name: 'cache-learner', version: '1.0.0' }, {
        versionNegotiation: { mode: { pin: SPEC } },
        capabilities: { elicitation: { form: {} } },
        inputRequired: { autoFulfill: false },
        ...(store ? { responseCacheStore: store } : {}),
        cachePartition: cachePartition(context)
    });
}

/**
 * Read a resource that may ask for input. Every round goes through `client.request()`,
 * which never reads or writes the response cache, so no MRTR retry is cached.
 */
export async function readWithInput(
    client: Client,
    uri: string,
    answer: (request: ElicitRequest) => ElicitResult | Promise<ElicitResult>,
    maxRounds = 3
): Promise<ReadResourceResult> {
    let params: { uri: string; inputResponses?: Record<string, ElicitResult>; requestState?: string } = { uri };
    for (let round = 0; round < maxRounds; round++) {
        const result = await client.request({ method: 'resources/read', params }, { allowInputRequired: true });
        if (!isInputRequiredResult(result)) return result;
        const responses: Record<string, ElicitResult> = {};
        for (const [key, request] of Object.entries(result.inputRequests ?? {})) {
            if (request.method !== 'elicitation/create') throw new Error(`Unsupported input request: ${request.method}`);
            responses[key] = await answer(request);
        }
        params = { uri, inputResponses: responses, ...(result.requestState === undefined ? {} : { requestState: result.requestState }) };
    }
    throw new Error(`The server asked for input more than ${maxRounds} times`);
}
