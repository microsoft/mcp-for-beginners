import { createSampleApp } from "./app.js";
import { loadConfig } from "./config.js";
import { loadAuthorizationServerMetadata } from "./oauth.js";

async function main(): Promise<void> {
  const config = loadConfig();
  const oauthMetadata = await loadAuthorizationServerMetadata(
    config.authorizationServerMetadataUrl,
    config.authorizationServerIssuer
  );
  const { app, close } = createSampleApp(config, oauthMetadata);

  const httpServer = app.listen(config.port, config.host, () => {
    console.log(`MCP server: ${config.mcpServerUrl.href}`);
    console.log(`Client metadata: ${config.clientMetadataUrl.href}`);
  });

  process.on("SIGINT", async () => {
    await close();
    httpServer.close(() => process.exit(0));
  });
}

main().catch((error: unknown) => {
  console.error(error);
  process.exitCode = 1;
});