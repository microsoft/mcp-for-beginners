import { readFileSync } from "node:fs";
import { parse } from "dotenv";

export function readGeneratedToken(): string {
  const token = parse(readFileSync(".env.token")).token;
  if (!token) throw new Error("Run npm run generate first to create a local JWT");
  return token;
}
