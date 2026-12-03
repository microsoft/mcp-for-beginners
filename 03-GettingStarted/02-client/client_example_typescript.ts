import { Client, type CallToolResult } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

async function runClient(): Promise<void> {
    const client = new Client(
        { name: "calculator-client", version: "1.0.0" },
        { versionNegotiation: { mode: { pin: "2026-07-28" } } },
    );
    try {
        await client.connect(new StdioClientTransport({
            command: process.execPath,
            args: ["build/index.js"],
        }));
        const discovery = await client.discover();
        console.log("Supported versions:", discovery.supportedVersions);

        const tools = await client.listTools();
        for (const tool of tools.tools) {
            console.log(`Tool: ${tool.name}: ${tool.description ?? "(no description)"}`);
        }
        const result = await client.callTool({
            name: "add",
            arguments: { a: 5, b: 3 },
        });
        console.log(`Add 5 + 3 = ${extractTextResult(result)}`);

        const templates = await client.listResourceTemplates();
        for (const template of templates.resourceTemplates) {
            console.log(`Resource template: ${template.name}: ${template.uriTemplate}`);
        }
        const resource = await client.readResource({ uri: "greeting://World" });
        for (const content of resource.contents) {
            if ("text" in content) console.log(`Resource content: ${content.text}`);
        }

        const prompts = await client.listPrompts();
        for (const prompt of prompts.prompts) console.log(`Prompt: ${prompt.name}`);
        const prompt = await client.getPrompt({
            name: "review-code",
            arguments: { code: "console.log('Hello, MCP!');" },
        });
        console.log("Prompt result:", JSON.stringify(prompt.messages));
    } finally {
        await client.close();
    }
}

function extractTextResult(result: CallToolResult): string {
    const text = result.content
        .filter(content => content.type === "text")
        .map(content => content.text)
        .join("\n");
    if (result.isError || !text) throw new Error(`Tool call failed: ${JSON.stringify(result)}`);
    return text;
}

runClient().catch(error => {
    console.error("Error running MCP client:", error);
    process.exitCode = 1;
});
