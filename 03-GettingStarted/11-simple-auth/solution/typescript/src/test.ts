
// used to test the token in .env.token

import { verifyToken } from "./util.js";
import { readGeneratedToken } from "./token-file.js";

let decodedToken = verifyToken(readGeneratedToken());
console.log("Decoded Token:", decodedToken);
console.log("User exist", ["User usersson", "user1"].includes(decodedToken?.name || ""));
