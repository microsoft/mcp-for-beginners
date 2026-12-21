# Simple Calculator MCP Service

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) together wit di official C# SDK 2.4.1.

Dis service dey provide basic calculator operations through di Model Context Protocol (MCP). Dem design am as one simple example for beginners wey dey learn about MCP implementations.

For more information, see [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Wetín you go learn

Connect one host to local calculator, then inspect one tool result.

## Wetin you need beforehand and automated tests

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). From one full repository clone, follow [di .NET test instructions](../../tests/dotnet/README.md) to build di sample, run arithmetic unit tests, and do one strict `2026-07-28` stdio smoke test.
Check [first-server lesson](../../01-first-server/README.md).

Di SDK dey handle discovery, metadata for each request, and result envelopes. Di smoke test dey call every tool and check say division by zero return tool error.

## Features

Dis calculator service get these capabilities:

1. **Basic arithmetic operations**:
   - Add two numbers
   - Subtract one number from another
   - Multiply two numbers
   - Divide one number by another (wey check say divisor no be zero)

## Configuration

For new Copilot session, follow di [VS Code lesson](../../04-vscode/README.md)
to add one **Command (stdio)** server. Use `dotnet run --project` wey dem follow
di absolute path to `03-GettingStarted/samples/csharp/src/calculator.csproj`
inside your checkout. Put quotation marks around di path if e get spaces.

Di following configuration wey editor dey manage na for di deprecated Local
harness. E no fit forward its input prompt to Copilot. See di
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
before you use am again.

1. **Set up one legacy MCP server**:
   - Open your workspace for VS Code.
   - Create one `.vscode/mcp.json` file inside your workspace folder to configure MCP servers. Example configuration:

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

   - Dem go ask you to enter di GitHub repository root, wey you fit get from di command, `git rev-parse --show-toplevel`.

## How to Use di Service

Di service dey provide these API endpoints through MCP protocol:

- `add(numberA, numberB)`: Add two numbers together
- `subtract(numberA, numberB)`: Subtract di second number from di first
- `multiply(numberA, numberB)`: Multiply two numbers
- `divide(numberA, numberB)`: Divide di first number by di second (wey check say divisor no be zero)
- `is_prime(number)`: Check whether one number na prime number

## Test am wit Github Copilot Chat for VS Code

1. Try make request to di service using MCP protocol. For example, you fit ask:
   - "Add 5 and 3"
   - "Subtract 10 from 4"
   - "Multiply 6 and 7"
   - "Divide 8 by 2"
   - "Is 37854 prime?"
2. Select di tools for di configured calculator server inside Copilot. Check di
   details and result of di tool call to confirm say di tool run.


## Container Version

Di solution wey come before dey work well if you get .NET SDK installed and all di dependencies dey ready. But if you wan share di solution or run am for another environment, you fit use di container version.

1. Start Docker and make sure say e dey run.
1. From terminal, go inside di folder `03-GettingStarted\samples\csharp\src` 
1. To build local Docker image for di calculator service, run:
   ```bash
   docker build -t mcp-calculator .
   ``` 

To publish image na optional, and e need registry plus di correct access.
Di local example no need upload.

## Use di Docker Version wit legacy configuration

Di following `servers` and `envFile` example na one wey editor dey manage, and e no be
native Copilot configuration. For new Copilot session, add di command
`docker run --rm -i mcp-calculator` using **MCP: Add Server** instead.

1. Inside di `.vscode/mcp.json` file, replace di server configuration wit di following:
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
   Di `--rm` flag dey remove di container after e stop, and `-i` dey keep
   standard input open for MCP messages. Di last argument na di local image.

## Test di Docker Version

Inside di legacy configuration wey editor dey manage, start di server using its
**Start** action. For Copilot session, use di configured command instead.
Den ask di calculator to do one operation and inspect di tool result.

## How to Fix Problems

If di server no start, check di project path and di .NET SDK wey you select.
For di container option, confirm say Docker dey run and say dem
build di local image successfully.

## Check wetín you don understand

Why Docker command dey use `-i`? E dey keep standard input open for MCP
messages.

## Summary

Di local calculator dey provide arithmetic and prime-checking tools through stdio.

## Wetin next

Continue wit [your first client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->