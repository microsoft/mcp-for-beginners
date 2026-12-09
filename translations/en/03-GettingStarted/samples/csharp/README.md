# Basic Calculator MCP Service

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

This service provides basic calculator operations through the Model Context Protocol (MCP). It's designed as a simple example for beginners learning about MCP implementations.

For more information, see [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## What you'll learn

Connect a host to a local calculator and inspect a tool result.

## Prerequisites and automated tests

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). From a full repository clone, follow [the .NET test instructions](../../tests/dotnet/README.md) to build the sample and run arithmetic unit tests and a strict `2026-07-28` stdio smoke test.
Review the [first-server lesson](../../01-first-server/README.md).

The SDK handles discovery, per-request metadata, and result envelopes. The smoke test calls every tool and verifies that division by zero returns a tool error.

## Features

This calculator service offers the following capabilities:

1. **Basic Arithmetic Operations**:
   - Addition of two numbers
   - Subtraction of one number from another
   - Multiplication of two numbers
   - Division of one number by another (with zero division check)

## Configuration

For a new Copilot session, follow the [VS Code lesson](../../04-vscode/README.md)
to add a **Command (stdio)** server. Use `dotnet run --project` followed by
the absolute path to `03-GettingStarted/samples/csharp/src/calculator.csproj`
in your checkout. Quote the path if it contains spaces.

The following editor-managed configuration is for the deprecated Local
harness. Its input prompt cannot be forwarded to Copilot. See the
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
before reusing it.

1. **Configure a legacy MCP server**:
   - Open your workspace in VS Code.
   - Create a `.vscode/mcp.json` file in your workspace folder to configure MCP servers. Example configuration:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - You will be asked to enter the GitHub repository root, which can be fetched from the command, `git rev-parse --show-toplevel`.

## Using the Service

The service exposes the following API endpoints through the MCP protocol:

- `add(numberA, numberB)`: Add two numbers together
- `subtract(numberA, numberB)`: Subtract the second number from the first
- `multiply(numberA, numberB)`: Multiply two numbers
- `divide(numberA, numberB)`: Divide the first number by the second (with zero check)
- `is_prime(number)`: Check if a number is prime

## Test with Github Copilot Chat in VS Code

1. Try making a request to the service using the MCP protocol. For example, you can ask:
   - "Add 5 and 3"
   - "Subtract 10 from 4"
   - "Multiply 6 and 7"
   - "Divide 8 by 2"
   - "Is 37854 prime?"
2. Select the configured calculator server's tools in Copilot. Review the
   tool-call details and result to confirm that the tool ran.


## Containerized Version

The previous solution is great when you have the .NET SDK installed, and all the dependencies are in place. However, if you would like to share the solution or run it in a different environment, you can use the containerized version.

1. Start Docker and make sure it's running.
1. From a terminal, navigate in the folder `03-GettingStarted\samples\csharp\src` 
1. To build a local Docker image for the calculator service, run:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publishing an image is optional and requires a registry and appropriate access.
The local example doesn't require an upload.

## Use the Dockerized Version with legacy configuration

The following `servers` and `envFile` example is editor-managed and isn't a
native Copilot configuration. For a new Copilot session, add the command
`docker run --rm -i mcp-calculator` using **MCP: Add Server** instead.

1. In the `.vscode/mcp.json` file, replace the server configuration by the following:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   The `--rm` flag removes the container after it stops, and `-i` keeps
   standard input open for MCP messages. The last argument is the local image.

## Test the Dockerized Version

In the legacy editor-managed configuration, start the server using its
**Start** action. In a Copilot session, use the configured command instead.
Then ask the calculator to perform an operation and inspect the tool result.

## Troubleshooting

If the server doesn't start, check the project path and the selected .NET SDK.
For the container option, verify that Docker is running and the local image
was built successfully.

## Check your understanding

Why does the Docker command use `-i`? It keeps standard input open for MCP
messages.

## Summary

The local calculator exposes arithmetic and prime-checking tools over stdio.

## What's next

Continue with [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->