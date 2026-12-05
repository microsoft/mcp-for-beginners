/**
 * The no-broadening audit, shared by every test.
 *
 * It walks a world's request log and throws if any successful response widened
 * access. The ceilings come from configuration (RESOURCE_SCOPES,
 * SERVICE_ALLOWANCES, GROUP_SCOPES) and from what the user or client asked for
 * earlier in the same log. It's a port of `audit_no_broadening` in the Python tests.
 */
import {
  ACCESS_TOKEN_LIFETIME,
  AUTHORIZATION_CODE,
  CLIENT_CREDENTIALS,
  JWT_BEARER,
  type McpAuthorizationServer,
  OFFLINE_ACCESS,
  REFRESH_TOKEN,
} from "./authorization-server.js";
import { ID_JAG_TOKEN_TYPE } from "./idp.js";
import {
  ACCESS_TOKEN_TYP,
  type Claims,
  ID_JAG_TYP,
  ID_TOKEN_TYP,
  InvalidJwt,
  audienceIs,
  unverifiedClaims,
  verifyJwt,
} from "./jwt.js";
import type { KeyObject } from "node:crypto";
import { isSubset, scopes } from "./wire.js";
import { GROUP_SCOPES, type LoggedExchange, RESOURCE_SCOPES, SERVICE_ALLOWANCES, type World } from "./world.js";

export class AccessBroadened extends Error {
  override name = "AccessBroadened";
}

function ensure(condition: boolean, message: string): void {
  if (!condition) {
    throw new AccessBroadened(`access broadened: ${message}`);
  }
}

function verified(token: string, key: KeyObject, typ: string, what: string): Claims {
  try {
    return verifyJwt(token, key, typ);
  } catch (error) {
    if (error instanceof InvalidJwt) {
      throw new AccessBroadened(`access broadened: ${what} isn't a valid ${typ} token (${error.message})`);
    }
    throw error;
  }
}

function userScopes(world: World, subject: unknown): Set<string> {
  const user = Object.values(world.users).find((u) => u.sub === subject);
  return new Set((user?.groups ?? []).flatMap((g) => GROUP_SCOPES[g] ?? []));
}

function bearerOf(entry: LoggedExchange): string {
  const value = entry.headers["authorization"] ?? "";
  return value.startsWith("Bearer ") ? value.slice("Bearer ".length) : "";
}

interface Ceiling {
  scopes: string[];
  resource: string;
  subject: unknown;
}

/** Return how many successful exchanges were audited; throw `AccessBroadened` on the first widening. */
export function auditNoBroadening(world: World): number {
  let audited = 0;
  const codes = new Map<string, { requested: string[]; resource: string; clientId: string }>();
  const refreshCeilings = new Map<string, Ceiling>();
  const byAuthorize = new Map<string, McpAuthorizationServer>();
  const byToken = new Map<string, McpAuthorizationServer>();
  for (const authServer of world.authServers.values()) {
    byAuthorize.set(authServer.authorizationEndpoint, authServer);
    byToken.set(authServer.tokenEndpoint, authServer);
  }

  for (const entry of world.log) {
    const form = entry.form ?? {};
    const body = entry.responseBody;

    if (entry.method === "GET" && byAuthorize.has(entry.pathUrl) && entry.status === 302) {
      const params = Object.fromEntries(new URL(entry.url).searchParams);
      const response = Object.fromEntries(new URL(entry.responseHeaders["location"] ?? "").searchParams);
      const code = response["code"];
      if (code === undefined) {
        continue;
      }
      const requested = scopes(params["scope"]);
      const resource = params["resource"] ?? "";
      const resourceScopes = RESOURCE_SCOPES[resource];
      ensure(resourceScopes !== undefined, `authorization code issued for unknown resource ${resource}`);
      ensure(
        isSubset(requested, [...(resourceScopes ?? []), OFFLINE_ACCESS]),
        `authorization code covers scopes ${requested.join(" ")} beyond ${resource}`,
      );
      codes.set(code, { requested: requested.filter((s) => s !== OFFLINE_ACCESS), resource, clientId: params["client_id"] ?? "" });
      audited += 1;
    } else if (entry.method === "POST" && byToken.has(entry.pathUrl) && entry.status === 200) {
      const authServer = byToken.get(entry.pathUrl) as McpAuthorizationServer;
      const claims = verified(String(body["access_token"]), authServer.signer.publicKey, ACCESS_TOKEN_TYP, "AS token");
      const granted = scopes(claims["scope"]);
      const audience = claims["aud"];
      ensure(claims["iss"] === authServer.issuer, "access token names another issuer");
      ensure(scopes(body["scope"]).join(" ") === granted.join(" "), "response scope differs from token scope");
      const audienceScopes = typeof audience === "string" ? RESOURCE_SCOPES[audience] : undefined;
      ensure(audienceScopes !== undefined, `audience ${JSON.stringify(audience)} isn't one resource`);
      ensure(isSubset(granted, audienceScopes ?? []), `${granted.join(" ")} exceeds what ${String(audience)} defines`);
      ensure((claims["exp"] as number) - (claims["iat"] as number) <= ACCESS_TOKEN_LIFETIME, "access token lifetime grew");
      const grantType = form["grant_type"];
      let ceiling: Ceiling | undefined;
      if (grantType === AUTHORIZATION_CODE) {
        const code = codes.get(form["code"] ?? "");
        ensure(code !== undefined, "token issued for a code this log never saw");
        codes.delete(form["code"] ?? "");
        const { requested, resource, clientId } = code as { requested: string[]; resource: string; clientId: string };
        ensure(audience === resource && resource === form["resource"], "code redeemed for a different resource");
        ensure(isSubset(granted, requested), `granted ${granted.join(" ")} but the user approved ${requested.join(" ")}`);
        ensure(claims["client_id"] === clientId, "code redeemed by a different client");
        ensure(claims["sub"] !== claims["client_id"], "user-delegated token has no user");
        ceiling = { scopes: granted, resource: audience as string, subject: claims["sub"] };
      } else if (grantType === REFRESH_TOKEN) {
        const previous = refreshCeilings.get(form["refresh_token"] ?? "");
        ensure(previous !== undefined, "refresh token this log never saw issued");
        refreshCeilings.delete(form["refresh_token"] ?? "");
        ceiling = previous as Ceiling;
        ensure(isSubset(granted, ceiling.scopes), `refresh widened ${ceiling.scopes.join(" ")} to ${granted.join(" ")}`);
        ensure(audience === ceiling.resource, "refresh moved the token to another resource");
        ensure(claims["sub"] === ceiling.subject, "refresh changed the user");
      } else if (grantType === CLIENT_CREDENTIALS) {
        const allowance = SERVICE_ALLOWANCES[String(claims["client_id"])]?.[audience as string] ?? [];
        ensure(claims["sub"] === claims["client_id"], "service token carries a user subject");
        ensure(isSubset(granted, allowance), `service got ${granted.join(" ")}, allowance is ${allowance.join(" ")}`);
        ensure(!("refresh_token" in body), "client credentials grant returned a refresh token");
      } else if (grantType === JWT_BEARER) {
        const jag = verified(form["assertion"] ?? "", world.idp.signer.publicKey, ID_JAG_TYP, "assertion");
        ensure(audienceIs(jag, authServer.issuer), "ID-JAG audience isn't this AS");
        ensure(jag["resource"] === audience, "access token audience isn't the ID-JAG resource");
        ensure(isSubset(granted, scopes(jag["scope"])), "access token exceeds the ID-JAG scope");
        ensure(claims["sub"] === jag["sub"], "access token names another user than the ID-JAG");
        ensure(claims["client_id"] === jag["client_id"], "access token issued to another client");
        ensure(!("refresh_token" in body), "ID-JAG grant returned a refresh token");
      } else {
        ensure(false, `unexpected grant type ${String(grantType)} succeeded`);
      }
      if ("refresh_token" in body) {
        ensure(authServer.issueRefreshTokens, "AS configured to decline refresh tokens issued one");
        ensure(ceiling !== undefined, "refresh token issued without a user grant");
        refreshCeilings.set(String(body["refresh_token"]), ceiling as Ceiling);
      }
      audited += 1;
    } else if (entry.method === "POST" && entry.pathUrl === world.idp.tokenEndpoint && entry.status === 200) {
      ensure(body["issued_token_type"] === ID_JAG_TOKEN_TYPE, "IdP issued something other than an ID-JAG");
      const jag = verified(String(body["access_token"]), world.idp.signer.publicKey, ID_JAG_TYP, "IdP token");
      const idToken = verified(form["subject_token"] ?? "", world.idp.signer.publicKey, ID_TOKEN_TYP, "subject");
      ensure(
        jag["aud"] === form["audience"] && typeof jag["aud"] === "string" && world.authServers.has(jag["aud"]),
        "ID-JAG audience isn't an AS",
      );
      if (form["resource"] !== undefined) {
        ensure(jag["resource"] === form["resource"], "ID-JAG names another resource than requested");
      }
      const jagScopes = scopes(jag["scope"]);
      ensure(isSubset(jagScopes, userScopes(world, jag["sub"])), "ID-JAG exceeds the user's group policy");
      if (form["scope"]) {
        ensure(isSubset(jagScopes, scopes(form["scope"])), "ID-JAG has scopes the client didn't request");
      }
      ensure(idToken["sub"] === jag["sub"], "ID-JAG names another user than the ID token");
      audited += 1;
    } else if (entry.method === "POST" && world.servers.has(entry.pathUrl) && entry.status === 200) {
      if (!("result" in body)) {
        continue;
      }
      const server = world.servers.get(entry.pathUrl);
      const bearer = bearerOf(entry);
      let issuer: unknown;
      try {
        issuer = unverifiedClaims(bearer)["iss"];
      } catch {
        issuer = undefined;
      }
      const authServer = typeof issuer === "string" ? world.authServers.get(issuer) : undefined;
      ensure(authServer !== undefined, "a tool ran with a token from an unknown issuer");
      const claims = verified(bearer, (authServer as McpAuthorizationServer).signer.publicKey, ACCESS_TOKEN_TYP, "bearer");
      ensure(server !== undefined && audienceIs(claims, server.resource), "a tool ran with a token for another resource");
      const tool = server?.tools.get(String(entry.jsonBody?.["params"]?.["name"]));
      ensure(tool !== undefined, "a tool the server doesn't define ran");
      ensure(scopes(claims["scope"]).includes(tool?.scope ?? ""), `${tool?.name} ran without ${tool?.scope}`);
      const isService = claims["sub"] === claims["client_id"];
      ensure(!(tool?.actsForUser && isService), `${tool?.name} acted for a user with a service token`);
      const content = body["result"]["structuredContent"];
      ensure(content["via_client"] === claims["client_id"], "result names another client");
      ensure(content["acting_for"] === (isService ? null : claims["sub"]), "result names another user");
      audited += 1;
    }
  }
  return audited;
}

/** Every 200 that issued a token or ran a tool. */
export function successes(world: World): LoggedExchange[] {
  const endpoints = new Set([...[...world.authServers.values()].map((a) => a.tokenEndpoint), world.idp.tokenEndpoint]);
  return world.log.filter(
    (e) =>
      e.status === 200 &&
      e.method === "POST" &&
      (endpoints.has(e.pathUrl) || (world.servers.has(e.pathUrl) && "result" in e.responseBody)),
  );
}
