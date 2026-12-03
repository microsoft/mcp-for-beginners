// mcp_sample.ts - MCP TypeScript Sample Implementation
// stdout carries the MCP messages of the stdio transport, so all logging
// in this server goes to stderr with console.error
import { EventEmitter } from 'events';
import { McpServer, ResourceTemplate } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { z } from 'zod';

interface CompletionEvent {
  model: string;
  timestamp: Date;
  type?: 'completion';
}

/**
 * Extended MCP Server implementation in TypeScript
 */
export class ExtendedMcpServer {
  private serverName: string;
  private version: string;
  private models: string[];
  private events: EventEmitter;
  private mcpServer: McpServer;

  constructor(options: {
    serverName?: string;
    version?: string;
    models?: string[];
  } = {}) {
    this.serverName = options.serverName || 'TypeScript MCP Server';
    this.version = options.version || '1.0.0';
    this.models = options.models || ['demo-model'];
    this.events = new EventEmitter();

    // Create the core MCP server
    this.mcpServer = new McpServer({
      name: this.serverName,
      version: this.version
    }, { supportedProtocolVersions: ['2026-07-28'] });

    // Register the completion tool
    this.registerCompletionTool();
    
    // Register the search resource
    this.registerSearchResource();
  }

  get name(): string {
    return this.serverName;
  }

  /**
   * Register the completion tool with the MCP server
   */
  private registerCompletionTool(): void {
    this.mcpServer.registerTool(
      'completion',
      {
        description: 'Return a simulated completion for the demonstration model.',
        inputSchema: z.object({
          model: z.string(),
          prompt: z.string(),
          options: z.object({
            temperature: z.number().optional(),
            max_tokens: z.number().optional(),
            stream: z.boolean().optional()
          }).optional()
        })
      },
      async ({ model, prompt, options }) => {
        console.error(`Processing completion request for model: ${model}`);
        
        // Validate model
        if (!this.models.includes(model)) {
          throw new Error(`Model ${model} not supported`);
        }
        
        // Emit event for monitoring/metrics
        this.events.emit('request', { 
          type: 'completion', 
          model, 
          timestamp: new Date() 
        });
        
        // In a real implementation, this would call an AI model
        // Here we just echo back parts of the request with a mock response
        const response = {
          id: `mcp-resp-${Date.now()}`,
          model,
          text: `This is a response to: ${prompt.substring(0, 30)}...`,
          usage: {
            promptTokens: prompt.split(' ').length,
            completionTokens: 20,
            totalTokens: prompt.split(' ').length + 20
          }
        };
        
        // Simulate network delay
        await new Promise(resolve => setTimeout(resolve, 500));
        
        // Emit completion event
        this.events.emit('completion', {
          model,
          timestamp: new Date()
        });
        
        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify(response)
            }
          ]
        };
      }
    );
  }
  
  /**
   * Register search resource with the MCP server
   */
  private registerSearchResource(): void {
    this.mcpServer.registerResource(
      'search',
      new ResourceTemplate("test://{query}", { list: undefined }),
      { description: 'Simulated search results.', mimeType: 'application/json' },
      async (uri, { query }) => {
        
        console.error(`Processing search request for: ${uri}`);
        
        console.error(`Processing search request for: ${query}`);
        
        
        // Simulate search processing
        await new Promise(resolve => setTimeout(resolve, 300));
        
        // Mock search results
        const results = [
          { title: 'Result 1', snippet: `Related to ${query}...` },
          { title: 'Result 2', snippet: `Information about ${query}...` },
          { title: 'Result 3', snippet: `More details on ${query}...` }
        ];
        
        return {
          contents: [
            {
              uri: uri.href,
              text: JSON.stringify(results)
            }
          ]
        };
      }
    );
  }

  /**
   * Connect the server to a transport
   * @returns Promise that resolves when connected
   */
  public async connect(): Promise<void> {
    serveStdio(() => this.mcpServer, {
      legacy: 'reject',
      onerror: error => console.error('MCP transport error:', error),
    });
    console.error(`Server connected via stdio transport`);
  }

  /**
   * Register an event listener
   * @param event - The event name
   * @param listener - The event handler function
   */
  public on(event: 'request' | 'completion', listener: (data: CompletionEvent) => void): void {
    this.events.on(event, listener);
  }
  
  /**
   * Get the MCP server instance
   * @returns The MCP server instance
   */
  public getMcpServer(): McpServer {
    return this.mcpServer;
  }

  /**
   * Get the list of supported models
   * @returns Array of supported model names
   */
  public getSupportedModels(): string[] {
    return [...this.models];
  }
}

// Demo usage

const server = new ExtendedMcpServer({
  serverName: 'TypeScript MCP Demo Server',
  version: '1.0.0'
});

// Register event handlers
server.on('request', (data) => {
  console.error(`Request received: ${JSON.stringify(data)}`);
});

server.on('completion', (data) => {
  console.error(`Completion finished: ${JSON.stringify(data)}`);
});

console.error(`MCP Server "${server.name}" initialized`);
console.error(`Supported models: ${server.getSupportedModels().join(', ')}`);

// Connect the server
server.connect().catch(error => {
  console.error('Failed to connect server:', error);
  process.exit(1);
});

