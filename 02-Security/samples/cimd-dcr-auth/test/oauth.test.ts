import assert from "node:assert/strict";
import { createServer } from "node:http";
import { test } from "node:test";

import { OAuthError } from "@modelcontextprotocol/server";
import { exportJWK, generateKeyPair, SignJWT } from "jose";

import { requireSecureUrl } from "../src/config.js";
import { createTokenVerifier, loadAuthorizationServerMetadata } from "../src/oauth.js";

test("verifies signature, issuer, audience, client ID, expiry, and scopes", async (context) => {
  const { publicKey, privateKey } = await generateKeyPair("RS256", { extractable: true });
  const publicJwk = await exportJWK(publicKey);
  publicJwk.kid = "course-test-key";
  publicJwk.alg = "RS256";

  const jwksServer = createServer((_request, response) => {
    response.writeHead(200, { "content-type": "application/json" });
    response.end(JSON.stringify({ keys: [publicJwk] }));
  });
  await new Promise<void>((resolve) => jwksServer.listen(0, "127.0.0.1", resolve));
  context.after(() => jwksServer.close());
  const address = jwksServer.address();
  assert(address && typeof address !== "string");

  const issuer = "https://issuer.example.com/";
  const audience = "http://127.0.0.1:3001/mcp";
  const token = await new SignJWT({
    client_id: "https://client.example.com/oauth/metadata.json",
    scope: "tool:greet profile"
  })
    .setProtectedHeader({ alg: "RS256", kid: publicJwk.kid })
    .setIssuer(issuer)
    .setAudience(audience)
    .setSubject("course-user")
    .setIssuedAt()
    .setExpirationTime("5m")
    .sign(privateKey);

  const verifier = createTokenVerifier({
    issuer,
    audience,
    jwksUri: `http://127.0.0.1:${address.port}/jwks`,
    algorithm: "RS256"
  });
  const authInfo = await verifier.verifyAccessToken(token);
  assert.equal(authInfo.clientId, "https://client.example.com/oauth/metadata.json");
  assert.deepEqual(authInfo.scopes, ["tool:greet", "profile"]);

  const wrongAudienceVerifier = createTokenVerifier({
    issuer,
    audience: "https://wrong.example.com/mcp",
    jwksUri: `http://127.0.0.1:${address.port}/jwks`,
    algorithm: "RS256"
  });
  await assert.rejects(() => wrongAudienceVerifier.verifyAccessToken(token), OAuthError);
});

test("validates discovered metadata issuer and all advertised endpoints", async (context) => {
  let metadata: unknown;
  const server = createServer((_request, response) => {
    response.writeHead(200, { "content-type": "application/json" });
    response.end(JSON.stringify(metadata));
  });
  await new Promise<void>((resolve) => server.listen(0, "127.0.0.1", resolve));
  context.after(() => server.close());
  const address = server.address();
  assert(address && typeof address !== "string");
  const issuer = `http://127.0.0.1:${address.port}`;
  const url = new URL(`${issuer}/metadata`);
  const valid = {
    issuer,
    authorization_endpoint: `${issuer}/authorize`,
    token_endpoint: `${issuer}/token`,
    jwks_uri: `${issuer}/jwks`,
    registration_endpoint: `${issuer}/register`
  };
  metadata = valid;
  assert.equal((await loadAuthorizationServerMetadata(url, issuer)).issuer, issuer);
  for (const invalid of [
    null,
    [],
    { ...valid, issuer: `${issuer}/` },
    { ...valid, jwks_uri: undefined },
    { ...valid, token_endpoint: "http://remote.example.com/token" },
    { ...valid, registration_endpoint: "http://remote.example.com/register" },
    { ...valid, registration_endpoint: 42 }
  ]) {
    metadata = invalid;
    await assert.rejects(() => loadAuthorizationServerMetadata(url, issuer));
  }
  assert.throws(() => requireSecureUrl(new URL("https://user:password@example.com"), "endpoint"));
  assert.throws(() => requireSecureUrl(new URL("https://example.com/#fragment"), "endpoint"));
  assert.equal(requireSecureUrl(new URL("http://[::1]:3000"), "endpoint").hostname, "[::1]");
});

test("surfaces JWKS service failures rather than misreporting an invalid user token", async (context) => {
  const server = createServer((_request, response) => response.writeHead(503).end());
  await new Promise<void>((resolve) => server.listen(0, "127.0.0.1", resolve));
  context.after(() => server.close());
  const address = server.address();
  assert(address && typeof address !== "string");
  const { privateKey } = await generateKeyPair("RS256");
  const token = await new SignJWT({ client_id: "course-client" })
    .setProtectedHeader({ alg: "RS256" })
    .setIssuer("https://issuer.example.com")
    .setAudience("https://mcp.example.com")
    .setExpirationTime("5m")
    .sign(privateKey);
  const verifier = createTokenVerifier({
    issuer: "https://issuer.example.com", audience: "https://mcp.example.com",
    jwksUri: `http://127.0.0.1:${address.port}/jwks`, algorithm: "RS256"
  });
  await assert.rejects(() => verifier.verifyAccessToken(token),
    (error: unknown) => error instanceof Error && !(error instanceof OAuthError));
});
