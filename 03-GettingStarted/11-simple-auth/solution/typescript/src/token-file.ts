import { readFileSync } from "node:fs";
import { parse } from "dotenv";

export function readGeneratedToken(): string {
  let contents: Buffer;
  try {
    contents = readFileSync(".env.token");
  } catch (error) {
    if (!(error instanceof Error && "code" in error && error.code === "ENOENT")) {
      throw error;
    }
    throw new Error("Run npm run generate first to create a local JWT");
  }
  const token = parse(contents).token;
  if (!token) throw new Error("Run npm run generate first to create a local JWT");
  return token;
}
