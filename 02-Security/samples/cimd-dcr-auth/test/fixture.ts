import assert from "node:assert/strict";
import { createHash, randomUUID } from "node:crypto";
import { createServer, type Server } from "node:http";

import express from "express";
import { exportJWK, generateKeyPair, SignJWT, type JWTPayload } from "jose";

import { createSampleApp } from "../src/app.js";
import type { SampleConfig } from "../src/config.js";
import { loadAuthorizationServerMetadata } from "../src/oauth.js";

async function listen(server: Server): Promise<string> {
  await new Promise<void>((resolve) => server.listen(0, "127.0.0.1", resolve));
  const address = server.address();
  assert(address && typeof address !== "string");
  return `http://127.0.0.1:${address.port}`;
}

async function stop(server: Server): Promise<void> {
  await new Promise<void>((resolve, reject) =>
    server.close((error) => error ? reject(error) : resolve())
  );
}

// An isolated test issuer, never imported by the application or used for real sign-in.
export async function startFixture() {
  const { publicKey, privateKey } = await generateKeyPair("RS256", { extractable: true });
  const jwk = { ...await exportJWK(publicKey), kid: "local-test-key", alg: "RS256" };
  const issuerApp = express();
  issuerApp.use(express.urlencoded({ extended: false }));
  issuerApp.use(express.json());
  const issuerServer = createServer(issuerApp);
  const issuer = await listen(issuerServer);
  const resourceServer = createServer();
  const resourceOrigin = await listen(resourceServer);
  const resource = `${resourceOrigin}/mcp`;
  const clientId = "https://client.example.com/client-metadata.json";
  const redirectUri = "http://127.0.0.1:6274/oauth/callback";
  const codes = new Map<string, URLSearchParams>();
  const registrations = new Set([clientId]);
  const requests = { token: 0, registration: 0, discovery: 0 };
  let includeResponseIssuer = true;
  const metadata = {
    issuer,
    authorization_endpoint: `${issuer}/authorize`,
    token_endpoint: `${issuer}/token`,
    jwks_uri: `${issuer}/jwks`,
    registration_endpoint: `${issuer}/register`,
    response_types_supported: ["code"],
    grant_types_supported: ["authorization_code", "refresh_token"],
    token_endpoint_auth_methods_supported: ["none"],
    code_challenge_methods_supported: ["S256"],
    authorization_response_iss_parameter_supported: true,
    client_id_metadata_document_supported: true
  };
  const issueToken = async (claims: JWTPayload = {}) =>
    new SignJWT({
      iss: issuer,
      aud: resource,
      sub: "local-course-user",
      exp: Math.floor(Date.now() / 1000) + 300,
      client_id: clientId,
      scope: "tool:greet",
      ...claims
    })
      .setProtectedHeader({ alg: "RS256", kid: jwk.kid })
      .setIssuedAt()
      .sign(privateKey);

  issuerApp.get("/.well-known/oauth-authorization-server", (_request, response) => {
    requests.discovery++;
    response.json(metadata);
  });
  issuerApp.get("/jwks", (_request, response) => response.json({ keys: [jwk] }));
  issuerApp.post("/register", (request, response) => {
    requests.registration++;
    assert.deepEqual(request.body.redirect_uris, [redirectUri]);
    assert.equal(request.body.token_endpoint_auth_method, "none");
    const id = `dcr_${randomUUID()}`;
    registrations.add(id);
    response.status(201).json({ ...request.body, client_id: id });
  });
  issuerApp.get("/authorize", (request, response) => {
    const params = new URL(request.originalUrl, issuer).searchParams;
    if (
      !registrations.has(params.get("client_id") ?? "") ||
      params.get("redirect_uri") !== redirectUri ||
      params.get("resource") !== resource ||
      params.get("response_type") !== "code" ||
      params.get("code_challenge_method") !== "S256" ||
      !params.get("code_challenge") ||
      !params.get("state")
    ) {
      response.status(400).json({ error: "invalid_request" });
      return;
    }
    const code = randomUUID();
    codes.set(code, params);
    const callback = new URL(redirectUri);
    callback.searchParams.set("code", code);
    callback.searchParams.set("state", params.get("state")!);
    if (includeResponseIssuer) callback.searchParams.set("iss", issuer);
    response.redirect(callback.href);
  });
  issuerApp.post("/token", async (request, response) => {
    requests.token++;
    const params = new URLSearchParams(request.body);
    const original = codes.get(params.get("code") ?? "");
    codes.delete(params.get("code") ?? "");
    const challenge = createHash("sha256")
      .update(params.get("code_verifier") ?? "").digest("base64url");
    if (
      !original ||
      params.get("grant_type") !== "authorization_code" ||
      params.get("client_id") !== original.get("client_id") ||
      params.get("redirect_uri") !== original.get("redirect_uri") ||
      params.get("resource") !== resource ||
      challenge !== original.get("code_challenge")
    ) {
      response.status(400).json({ error: "invalid_grant" });
      return;
    }
    response.json({
      access_token: await issueToken({ client_id: original.get("client_id")! }),
      token_type: "Bearer",
      expires_in: 300,
      scope: "tool:greet"
    });
  });

  const config: SampleConfig = {
    host: "127.0.0.1",
    port: Number(new URL(resourceOrigin).port),
    mcpServerUrl: new URL(resource),
    authorizationServerIssuer: issuer,
    authorizationServerMetadataUrl: new URL(`${issuer}/.well-known/oauth-authorization-server`),
    jwtAlgorithm: "RS256",
    clientMetadataUrl: new URL(clientId),
    redirectUris: [redirectUri],
    dcrClientIdPrefix: "dcr_"
  };
  const discovered = await loadAuthorizationServerMetadata(
    config.authorizationServerMetadataUrl, issuer
  );
  const sample = createSampleApp(config, discovered);
  resourceServer.on("request", sample.app);

  return {
    config, metadata, issuer, resource, clientId, redirectUri, requests, issueToken,
    omitResponseIssuer: () => { includeResponseIssuer = false; },
    close: async () => {
      await sample.close();
      await Promise.all([stop(resourceServer), stop(issuerServer)]);
    }
  };
}

export function rpcRequest(method: string, params: Record<string, unknown> = {}) {
  return {
    jsonrpc: "2.0",
    id: 1,
    method,
    params: {
      ...params,
      _meta: {
        "io.modelcontextprotocol/protocolVersion": "2026-07-28",
        "io.modelcontextprotocol/clientInfo": { name: "course-http-test", version: "1.0.0" },
        "io.modelcontextprotocol/clientCapabilities": {}
      }
    }
  };
}

export function rpcHeaders(method: string, token: string, name?: string): Headers {
  const headers = new Headers({
    "content-type": "application/json",
    accept: "application/json, text/event-stream",
    authorization: `Bearer ${token}`,
    "MCP-Protocol-Version": "2026-07-28",
    "Mcp-Method": method
  });
  if (name) headers.set("Mcp-Name", name);
  return headers;
}
