import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { test } from "node:test";

import {
  auth,
  Client,
  StreamableHTTPClientTransport,
  type OAuthClientInformationContext,
  type OAuthClientProvider,
  type OAuthDiscoveryState,
  type StoredOAuthClientInformation,
  type StoredOAuthTokens
} from "@modelcontextprotocol/client";

import { createClientMetadata } from "../src/registration.js";
import { startFixture } from "./fixture.js";

function createProvider(clientId: string, redirectUri: string) {
  const clients = new Map<string, StoredOAuthClientInformation>();
  const savedTokens = new Map<string, StoredOAuthTokens>();
  let latestTokens: StoredOAuthTokens | undefined;
  let discovery: OAuthDiscoveryState | undefined;
  let verifier: string | undefined;
  let authorizationUrl: URL | undefined;
  const state = randomUUID();
  const provider: OAuthClientProvider = {
    redirectUrl: redirectUri,
    clientMetadataUrl: clientId,
    clientMetadata: createClientMetadata(new URL(clientId), [redirectUri]),
    state: () => state,
    clientInformation: (ctx?: OAuthClientInformationContext) =>
      ctx ? clients.get(ctx.issuer) : undefined,
    saveClientInformation: (value, ctx) => {
      assert(ctx);
      assert.equal(value.issuer, ctx.issuer);
      clients.set(ctx.issuer, value);
    },
    tokens: (ctx) => ctx ? savedTokens.get(ctx.issuer) : latestTokens,
    saveTokens: (value, ctx) => {
      assert(ctx);
      assert.equal(value.issuer, ctx.issuer);
      savedTokens.set(ctx.issuer, value);
      latestTokens = value;
    },
    saveCodeVerifier: (value) => { verifier = value; },
    codeVerifier: () => {
      assert(verifier);
      return verifier;
    },
    redirectToAuthorization: (url) => { authorizationUrl = url; },
    saveDiscoveryState: (value) => { discovery = value; },
    discoveryState: () => discovery
  };
  return {
    provider, clients, savedTokens, state,
    authorizationUrl: () => {
      assert(authorizationUrl);
      return authorizationUrl;
    },
    clearDiscovery: () => { discovery = undefined; }
  };
}

test("completes S256 authorization-code exchange and uses the resulting JWT over MCP", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const flow = createProvider(fixture.clientId, fixture.redirectUri);
  assert.equal(await auth(flow.provider, { serverUrl: fixture.resource }), "REDIRECT");
  assert.equal(fixture.requests.registration, 0, "CIMD must take priority over DCR");
  const authorizationUrl = flow.authorizationUrl();
  assert.equal(authorizationUrl.searchParams.get("code_challenge_method"), "S256");
  assert.equal(authorizationUrl.searchParams.get("resource"), fixture.resource);
  const authorize = await fetch(authorizationUrl, { redirect: "manual" });
  assert.equal(authorize.status, 302);
  const callback = new URL(authorize.headers.get("location")!);
  assert.equal(callback.searchParams.get("state"), flow.state);
  const options = {
    serverUrl: fixture.resource,
    authorizationCode: callback.searchParams.get("code")!,
    iss: callback.searchParams.get("iss")!
  };
  const before = fixture.requests.token;
  await assert.rejects(() => auth(flow.provider, { ...options, iss: `${fixture.issuer}/wrong` }));
  assert.equal(fixture.requests.token, before, "issuer mismatch must stop before token exchange");
  await assert.rejects(() => auth(flow.provider, { ...options, iss: undefined }));
  assert.equal(fixture.requests.token, before, "advertised issuer must be present");
  assert.equal(await auth(flow.provider, options), "AUTHORIZED");
  assert.equal(fixture.requests.token, before + 1);
  const tokens = flow.savedTokens.get(fixture.issuer);
  assert(tokens);
  assert.equal(tokens.issuer, fixture.issuer);
  const client = new Client(
    { name: "pkce-course-test", version: "1.0.0" },
    { versionNegotiation: { mode: { pin: "2026-07-28" } } }
  );
  context.after(() => client.close());
  await client.connect(new StreamableHTTPClientTransport(new URL(fixture.resource), {
    requestInit: { headers: { authorization: `Bearer ${tokens.access_token}` } }
  }));
  const result = await client.callTool({ name: "greet", arguments: { name: "Learner" } });
  assert.deepEqual(result.content, [{ type: "text", text: "Hello, Learner." }]);
  await assert.rejects(() => auth(flow.provider, options), "authorization codes are single use");
});

test("compares a present response issuer even without metadata advertisement", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  fixture.metadata.authorization_response_iss_parameter_supported = false;
  const flow = createProvider(fixture.clientId, fixture.redirectUri);
  await auth(flow.provider, { serverUrl: fixture.resource });
  const response = await fetch(flow.authorizationUrl(), { redirect: "manual" });
  const callback = new URL(response.headers.get("location")!);
  await assert.rejects(() => auth(flow.provider, {
    serverUrl: fixture.resource,
    authorizationCode: callback.searchParams.get("code")!,
    iss: `${fixture.issuer}/`
  }));
  assert.equal(fixture.requests.token, 0);
  fixture.omitResponseIssuer();
  const withoutIssuer = await fetch(flow.authorizationUrl(), { redirect: "manual" });
  const withoutIssuerCallback = new URL(withoutIssuer.headers.get("location")!);
  assert.equal(withoutIssuerCallback.searchParams.has("iss"), false);
  assert.equal(await auth(flow.provider, {
    serverUrl: fixture.resource,
    authorizationCode: withoutIssuerCallback.searchParams.get("code")!
  }), "AUTHORIZED", "absence is allowed when not advertised");
});

test("keeps client registration and tokens issuer-keyed when the authorization server changes", async (context) => {
  const first = await startFixture();
  const second = await startFixture();
  context.after(() => Promise.all([first.close(), second.close()]));
  first.metadata.client_id_metadata_document_supported = false;
  second.metadata.client_id_metadata_document_supported = false;
  const flow = createProvider(first.clientId, first.redirectUri);
  flow.provider.clientMetadataUrl = undefined;
  await auth(flow.provider, { serverUrl: first.resource });
  assert.equal(first.requests.registration, 1);
  assert(flow.clients.has(first.issuer));
  flow.clearDiscovery();
  await auth(flow.provider, { serverUrl: second.resource });
  assert.equal(second.requests.registration, 1);
  assert(flow.clients.has(second.issuer));
  assert.notEqual(flow.clients.get(first.issuer)?.client_id, flow.clients.get(second.issuer)?.client_id);
  assert.equal(flow.savedTokens.size, 0);
});
