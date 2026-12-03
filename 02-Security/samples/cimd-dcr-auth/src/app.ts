import {
  createMcpExpressApp,
  getOAuthProtectedResourceMetadataUrl,
  mcpAuthMetadataRouter,
  requireBearerAuth
} from "@modelcontextprotocol/express";
import { toNodeHandler } from "@modelcontextprotocol/node";
import { createMcpHandler } from "@modelcontextprotocol/server";

import { mcpRoutePath, type SampleConfig } from "./config.js";
import { buildServer } from "./mcp.js";
import { createTokenVerifier, type ValidatedOAuthMetadata } from "./oauth.js";
import { createClientMetadata } from "./registration.js";

export function createSampleApp(config: SampleConfig, oauthMetadata: ValidatedOAuthMetadata) {
  const clientMetadata = createClientMetadata(config.clientMetadataUrl, config.redirectUris);
  const verifier = createTokenVerifier({
    issuer: config.authorizationServerIssuer,
    audience: config.mcpServerUrl.href,
    jwksUri: oauthMetadata.jwks_uri,
    algorithm: config.jwtAlgorithm
  });
  const handler = createMcpHandler(
    ({ authInfo }) => buildServer(authInfo, config.dcrClientIdPrefix),
    { legacy: "reject" }
  );
  const nodeHandler = toNodeHandler(handler);
  const app = createMcpExpressApp({
    host: config.host,
    allowedHosts: [config.mcpServerUrl.hostname, config.clientMetadataUrl.hostname, config.host],
    allowedOrigins: [config.mcpServerUrl.hostname, "127.0.0.1", "localhost", "[::1]"]
  });

  app.get("/health", (_request, response) => response.json({ status: "ok" }));
  app.get(config.clientMetadataUrl.pathname, (_request, response) =>
    response.json(clientMetadata)
  );
  app.use(
    mcpAuthMetadataRouter({
      oauthMetadata,
      resourceServerUrl: config.mcpServerUrl,
      scopesSupported: ["tool:greet"]
    })
  );
  const auth = requireBearerAuth({
    verifier,
    requiredScopes: [],
    resourceMetadataUrl: getOAuthProtectedResourceMetadataUrl(config.mcpServerUrl),
    expectedResource: config.mcpServerUrl
  });
  app.use(mcpRoutePath(config.mcpServerUrl), (request, response, next) => {
    const header = request.headers.authorization;
    if (header !== undefined) {
      const bearer = /^Bearer +([A-Za-z0-9._~+/-]+=*)$/i.exec(header);
      if (!bearer) {
        response.status(401).set("WWW-Authenticate",
          `Bearer error="invalid_token", resource_metadata="${getOAuthProtectedResourceMetadataUrl(config.mcpServerUrl)}"`
        ).json({ error: "invalid_token", error_description: "Expected one Bearer token" });
        return;
      }
      request.headers.authorization = `Bearer ${bearer[1]}`;
    }
    next();
  });
  app.all(mcpRoutePath(config.mcpServerUrl), auth, (request, response, next) => {
    void nodeHandler(request, response, request.body).catch(next);
  });

  return { app, close: () => handler.close() };
}
