import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation
import { createInterface } from "node:readline/promises";
import { pathToFileURL } from "node:url";
import path from "node:path";

type Approval = (name: string, args: Record<string, unknown>) => Promise<boolean>;

async function confirmTool(name: string, args: Record<string, unknown>): Promise<boolean> {
    if (!process.stdin.isTTY || !process.stdout.isTTY) return false;
    const prompt = createInterface({ input: process.stdin, output: process.stdout });
    try {
        const answer = await prompt.question(`Approve tool call ${JSON.stringify({ tool: name, arguments: args })}? [y/N] `);
        return answer.trim().toLowerCase() === "y";
    } finally {
        prompt.close();
    }
}

export async function executeToolCalls(
    client: Client,
    toolCalls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[],
    allowed: Set<string>,
    approve: Approval = confirmTool,
): Promise<void> {
    for (const call of toolCalls) {
        if (call.type !== "function" || !allowed.has(call.function.name)) {
            throw new Error("Model requested an unadvertised tool");
        }
        const args = z.record(z.string(), z.unknown()).parse(JSON.parse(call.function.arguments));
        if (!await approve(call.function.name, args)) {
            throw new Error("Tool call was not approved");
        }
        const result = await client.callTool({ name: call.function.name, arguments: args });
        console.log("Tool result: ", result);
    }
}

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });

       
        
        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }
    
    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });
    
        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await executeToolCalls(this.client, message.tool_calls, new Set(toolsResult.tools.map(tool => tool.name)));
          }
        }
    }
    
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
 const client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

 await client.connectToServer(transport);
}