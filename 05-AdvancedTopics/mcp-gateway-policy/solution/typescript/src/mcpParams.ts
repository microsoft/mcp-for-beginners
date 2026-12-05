// Mcp-Param-* helpers for the 2026-07-28 Streamable HTTP "custom headers from tool parameters" rules.
// The TypeScript SDK keeps its own copies internal, so the gateway and host carry these small versions.
export const MCP_PARAM_PREFIX = "Mcp-Param-";
const RFC9110_TOKEN = /^[!#$%&'*+\-.^_`|~0-9A-Za-z]+$/;
const PERMITTED_TYPES = new Set(["string", "integer", "boolean"]);
const UNREACHABLE = [
  "items", "prefixItems", "contains", "additionalProperties", "unevaluatedProperties", "unevaluatedItems",
  "propertyNames", "patternProperties", "dependentSchemas", "oneOf", "anyOf", "allOf", "not", "if", "then",
  "else", "$defs", "definitions"
];
const NAMED_SUBSCHEMAS = new Set(["patternProperties", "dependentSchemas", "$defs", "definitions"]);
const SENTINEL_PREFIX = "=?base64?";
const SENTINEL_SUFFIX = "?=";
const CANONICAL_BASE64 = /^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/;

export interface Declaration {
  path: string[];
  header: string;
  type: string;
}

export type Scan = { valid: true; declarations: Declaration[] } | { valid: false; reason: string };

export interface Mismatch {
  code: -32020;
  message: string;
  data: { mismatch: { header: string; body: string } };
}

/** Collect a tool's x-mcp-header declarations, or explain why the tool definition is invalid. */
export function scanDeclarations(schema: unknown): Scan {
  const declarations: Declaration[] = [];
  const seen = new Set<string>();
  const visit = (node: unknown, path: string[], reachable: boolean): string | undefined => {
    if (node === null || typeof node !== "object") return undefined;
    const record = node as Record<string, unknown>;
    if ("x-mcp-header" in record) {
      const header = record["x-mcp-header"];
      const where = path.join(".") || "<root>";
      if (!reachable || path.length === 0) return `${where}: x-mcp-header must sit on a property reached only through 'properties'`;
      if (typeof header !== "string" || !RFC9110_TOKEN.test(header)) return `${where}: x-mcp-header must be a non-empty RFC 9110 token`;
      if (typeof record.type !== "string" || !PERMITTED_TYPES.has(record.type)) return `${where}: x-mcp-header needs a string, integer, or boolean property`;
      if (seen.has(header.toLowerCase())) return `x-mcp-header '${header}' isn't case-insensitively unique`;
      seen.add(header.toLowerCase());
      declarations.push({ path, header, type: record.type });
    }
    const properties = record.properties;
    if (properties !== null && typeof properties === "object") {
      for (const [key, child] of Object.entries(properties)) {
        const fault = visit(child, [...path, key], reachable);
        if (fault) return fault;
      }
    }
    for (const keyword of UNREACHABLE) {
      const sub = record[keyword];
      if (sub === undefined) continue;
      const branches = Array.isArray(sub) ? sub : NAMED_SUBSCHEMAS.has(keyword) && typeof sub === "object" && sub !== null ? Object.values(sub) : [sub];
      for (const branch of branches) {
        const fault = visit(branch, [...path, `<${keyword}>`], false);
        if (fault) return fault;
      }
    }
    return undefined;
  };
  const reason = visit(schema, [], true);
  return reason ? { valid: false, reason } : { valid: true, declarations };
}

function valueAt(root: unknown, path: readonly string[]): unknown {
  let node = root;
  for (const key of path) {
    if (node === null || typeof node !== "object") return undefined;
    node = (node as Record<string, unknown>)[key];
  }
  return node;
}

function asString(value: unknown): string | undefined {
  if (typeof value === "string") return value;
  if (typeof value === "boolean") return value ? "true" : "false";
  if (typeof value === "number" && Number.isFinite(value) && (!Number.isInteger(value) || Number.isSafeInteger(value))) {
    return String(value);
  }
  return undefined;
}

/** Plain visible ASCII passes through. Anything else travels as =?base64?{UTF-8 bytes}?=. */
export function encodeValue(value: string): string {
  const plain = value.length > 0 && value === value.trim() && /^[\t\x20-\x7e]*$/.test(value) &&
    !(value.startsWith(SENTINEL_PREFIX) && value.endsWith(SENTINEL_SUFFIX));
  return plain ? value : `${SENTINEL_PREFIX}${Buffer.from(value, "utf8").toString("base64")}${SENTINEL_SUFFIX}`;
}

export function decodeValue(value: string): string | undefined {
  if (!(value.startsWith(SENTINEL_PREFIX) && value.endsWith(SENTINEL_SUFFIX))) return value;
  const payload = value.slice(SENTINEL_PREFIX.length, -SENTINEL_SUFFIX.length);
  if (!CANONICAL_BASE64.test(payload)) return undefined;
  try {
    return new TextDecoder("utf-8", { fatal: true }).decode(Buffer.from(payload, "base64"));
  } catch {
    return undefined;
  }
}

/** Build the headers a client must send for one tools/call. Null or absent values get no header. */
export function buildParamHeaders(declarations: readonly Declaration[], args: Record<string, unknown>): Record<string, string> {
  const headers: Record<string, string> = {};
  for (const declaration of declarations) {
    const text = asString(valueAt(args, declaration.path));
    if (text !== undefined) headers[`${MCP_PARAM_PREFIX}${declaration.header}`] = encodeValue(text);
  }
  return headers;
}

function mismatch(header: string, body: string): Mismatch {
  return {
    code: -32020,
    message: `Bad Request: the request headers and body disagree: ${body}`,
    data: { mismatch: { header, body } }
  };
}

/** Compare each annotated argument with its Mcp-Param-* header. Return undefined when they agree. */
export function validateParamHeaders(
  declarations: readonly Declaration[],
  args: Record<string, unknown>,
  header: (name: string) => string | undefined
): Mismatch | undefined {
  for (const declaration of declarations) {
    const name = `${MCP_PARAM_PREFIX}${declaration.header}`;
    const raw = valueAt(args, declaration.path);
    const expected = asString(raw);
    if (expected === undefined) continue;
    const sent = header(name.toLowerCase());
    if (sent === undefined) return mismatch(name, `the body carries ${declaration.path.join(".")} but the ${name} header is absent`);
    const decoded = decodeValue(sent);
    if (decoded === undefined) return mismatch(name, `the ${name} header carries an invalid Base64 sentinel value`);
    const numeric = declaration.type === "integer" && typeof raw === "number" && /^-?\d+(\.\d+)?$/.test(decoded);
    if (numeric ? Number(decoded) !== raw : decoded !== expected) {
      return mismatch(name, `the ${name} header decodes to ${JSON.stringify(decoded)} but the body carries ${JSON.stringify(raw)}`);
    }
  }
  return undefined;
}
