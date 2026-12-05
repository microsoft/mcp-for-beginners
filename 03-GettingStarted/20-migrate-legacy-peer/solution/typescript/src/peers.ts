/**
 * Start the frozen Python peers from `../python`. They use only the Python
 * standard library, so an SDK upgrade on either side can't change their wire.
 */
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import { Client } from '@modelcontextprotocol/client';
import type { VersionNegotiationMode } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';
import type { StdioServerParameters } from '@modelcontextprotocol/client/stdio';

/** The folder that holds the frozen peers (`solution/python`). */
export const PEER_DIR = fileURLToPath(new URL('../../../python/', import.meta.url));

/** The Python interpreter to run the peers with. Set `PYTHON=python3` if `python` isn't on your PATH. */
export const PYTHON = process.env.PYTHON ?? 'python';

/** The credential `auth_error_peer.py` expects in its environment. */
export const WEATHER_TOKEN = 'let-me-in';

/** What `get_forecast` returns for Seattle, in both eras. */
export const FORECAST = { city: 'Seattle', temperature_c: 21.5, conditions: 'sunny' } as const;

/** What `--bad-output` returns instead: a string temperature and no `conditions`. */
export const BAD_FORECAST = { city: 'Seattle', temperature_c: 'warm' } as const;

export type StdioPeerScript = 'legacy_peer.py' | 'auth_error_peer.py' | 'broken_peer.py';

/** Spawn parameters for a frozen stdio peer. Only `env` plus the SDK's safe defaults reach the child. */
export function peerParameters(
    script: StdioPeerScript,
    args: readonly string[] = [],
    env: Record<string, string> = {}
): StdioServerParameters {
    return { command: PYTHON, args: [path.join(PEER_DIR, script), ...args], env, cwd: PEER_DIR };
}

/**
 * An empty subclass of the SDK's stdio transport. SDK 2.4.0 runs the
 * `server/discover` probe on a short-lived sibling process only for the base
 * `StdioClientTransport`; a subclass is probed in place, on the session
 * process. That puts the probe in the same wire trace as the session, which is
 * what you need to prove from the wire which revision ran.
 */
export class InPlaceStdioClientTransport extends StdioClientTransport {}

export type ProbePlacement = 'in-place' | 'sibling';

export function stdioTransport(
    script: StdioPeerScript,
    options: { args?: readonly string[]; env?: Record<string, string>; probe?: ProbePlacement } = {}
): StdioClientTransport {
    const parameters = peerParameters(script, options.args, options.env);
    return options.probe === 'sibling' ? new StdioClientTransport(parameters) : new InPlaceStdioClientTransport(parameters);
}

/**
 * A client for the lab. Leave `mode` undefined to get the SDK default, which
 * is `'legacy'`: a plain 2025-11-25 `initialize` handshake with no probe.
 */
export function labClient(mode?: VersionNegotiationMode, probeTimeoutMs = 3_000): Client {
    return new Client(
        { name: 'migration-lab', version: '1.0.0' },
        mode === undefined ? {} : { versionNegotiation: { mode, probe: { timeoutMs: probeTimeoutMs } } }
    );
}

export interface HttpPeer {
    readonly url: URL;
    close(): Promise<void>;
}

/** Start `http_peer.py` on an ephemeral 127.0.0.1 port and wait for its `Serving <url>` line. */
export async function startHttpPeer(discoverStatus: 400 | 401 | 403): Promise<HttpPeer> {
    const child = spawn(PYTHON, ['-u', path.join(PEER_DIR, 'http_peer.py'), '--discover-status', String(discoverStatus)], {
        cwd: PEER_DIR,
        stdio: ['ignore', 'pipe', 'inherit'],
        windowsHide: true
    });
    const close = async (): Promise<void> => {
        if (child.exitCode === null && child.signalCode === null) {
            const exited = once(child, 'exit');
            child.kill();
            await exited;
        }
        child.stdout.destroy();
    };
    try {
        const url = await new Promise<URL>((resolve, reject) => {
            let output = '';
            const timer = setTimeout(() => reject(new Error('http_peer.py did not report its URL within 10 seconds')), 10_000);
            child.stdout.setEncoding('utf8');
            child.stdout.on('data', (chunk: string) => {
                output += chunk;
                const match = /Serving (http:\/\/\S+)/.exec(output);
                if (match?.[1] !== undefined) {
                    clearTimeout(timer);
                    resolve(new URL(match[1]));
                }
            });
            child.once('error', error => {
                clearTimeout(timer);
                reject(error);
            });
            child.once('exit', code => {
                clearTimeout(timer);
                reject(new Error(`http_peer.py exited with code ${code} before it started serving`));
            });
        });
        return { url, close };
    } catch (error) {
        await close();
        throw error;
    }
}
