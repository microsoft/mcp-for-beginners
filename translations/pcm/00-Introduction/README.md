# Introduction to Model Context Protocol (MCP)

[![Optional video: introduction to Model Context Protocol](../../../translated_images/pcm/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video no be compulsory; dis lesson wey dem write get all di information wey you need.
Di video get automatic English captions, but dem never
confirm say dem correct. E fit dey describe older version of di protocol.

Dis lesson follow [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI assistant fit need to find document or calculate result before e
answer. How e go connect to dese features without
building different integration for each one? MCP provide one shared way for
di application to communicate with software wey get dem.

**Estimated time:** 20–40 minutes for di concepts, no include setup. You no
need installation, account, API key, or programming experience to read
di lesson or do di thought exercise. E go help if you don sabi AI assistant,
but e no be compulsory. Di optional local practice for di end go take
another 45–90 minutes, no include package downloads.

## Learning objectives

After dis lesson, you go fit:

- Explain wetin MCP dey connect and why common protocol dey help.
- Identify di host, client, server, and model for simple interaction.
- Know di difference between tools, resources, and prompts.
- Describe where permissions and user approval enter tool request.

## Wetin be Model Context Protocol?

Di **Model Context Protocol (MCP)** na **open protocol** wey AI
applications dey use to connect to data and operations. A **protocol** na set of rules
for exchanging messages. A **large language model (LLM)** na model wey dem train
to understand and generate language. A **tool** na operation wey application
fit request, like search or calculation. MCP **server** na program
wey dey provide tools or data. MCP **client** na part of di application wey
dey send requests to server. Application programming interface (API) na
way wey software fit use to request wetin another component fit do. LLM fit
suggest action, but na di application dey decide whether to do am and wetin
results e go share with di model.

---

## Why shared protocol dey matter

As AI applications dey grow, shared protocol fit make integrations easier to
build, change, and use again. MCP dey help by:

- Providing one common interface between application clients and servers
- Reducing fragile, one-off custom solutions
- Making compatible servers reusable across different host applications

Follow di
[official MCP repository](https://github.com/modelcontextprotocol/modelcontextprotocol)
for protocol changes and governance. Say protocol dey open no mean
say every implementation support di same version or optional features.

## How MCP dey reduce repeated integration work

If no shared protocol dey, application fit need separate integration
for every tool or data source. MCP dey replace part of dat repeated work with
common messages. Each server still need its own integration with di service
wey e dey expose, and compatibility and maintenance still matter.

### Benefits of shared protocol

| Benefit | Description |
| --- | --- |
| Compatibility | Common way for different applications to communicate |
| Consistency | Common message formats |
| Reuse | Hosts wey get permission fit share servers |
| Development speed | Shared libraries dey reduce repeated integration work |

---

## MCP architecture

MCP dey follow **client-server model**, wey:

- **MCP hosts** na applications, like code editor or assistant, wey dey coordinate
  model access, user interaction, and permissions. Host fit use local model
  or remote model provider.
- **MCP clients** na protocol components inside host wey dey send requests to
  MCP servers.
- **MCP servers** dey provide tools, resources, prompts, and other protocol features.

### Wetin server fit provide

- **Resources** – Data wey client fit read, like document.
- **Prompts** – Message templates wey dem fit use again to help users or applications
  guide model.
- **Tools** – Operations wey client fit request, like search or calculation.

You no need di following optional protocol details for di exercise:

- **Additional input** – If server need more information to finish
  operation, e fit ask host to request dat information. Host fit ask
  di user, check im rules, and send new request with di approved answer.
- **Sampling** – Older feature wey allow server to ask host to use im
  model. Sampling don deprecate (dem no dey recommend am again for new
  implementations) for MCP `2026-07-28`. New servers no suppose use Sampling.
  Server wey need model fit use separate, approved connection to
  service wey dey provide model. MCP no dey run models.
- **Roots** – Older feature for sharing filesystem locations with server.
  Roots don deprecate (dem no dey recommend am again for new implementations) for MCP
  `2026-07-28`. Use tool inputs, resource identifiers, or trusted server
  configuration instead.

### How messages dey travel

MCP dey define both di messages and how dem dey travel:

- **Messages**: MCP dey use JSON-RPC 2.0, common way for software to send
  requests and responses.
- **Transport**: Standard input and output (stdio) dey let host communicate
  with local program. Streamable HTTP dey connect to server through HTTP; di
  server fit dey run for di same computer or another one. E fit use server-sent
  events (SSE) to send response bit by bit as each part ready. Di older HTTP+SSE
  transport don deprecate (dem no dey recommend am again for new implementations).

You no need memorize message details yet. For MCP `2026-07-28`, each
request dey include protocol and client details for metadata (additional
information wey dem attach to request). Server fit tell client di
features wey e support. If dem no get di same protocol versions, di server
go return error. Di application still dey responsible to track im own
state and decide who fit do each action.

---

## How MCP request dey work

For example, assistant fit use calculator server to answer question:

1. User ask di host question. Di host check di features wey di server
   provide and list available tools through im MCP client.
2. Di model receive permitted context and tool descriptions and fit suggest
   tool call.
3. Di host check im rules for actions wey dem allow, get any approval wey dem need,
   and send di call through di client. Di server check by itself
   whether dem allow di request.
4. Di server do di operation and send di result back to host. Di
   host fit share am with di model, then show di answer to di user.

Di diagram wey follow dey show optional second server too. Di host
dey communicate with im model separately from im MCP clients.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Text alternative:** Di application dey talk to AI model separately. E
dey use one MCP client to talk to local calculator server and another MCP client
to talk to remote search server. User send question to di application
and receive im answer.

## Build server later

MCP servers dey let AI applications use more tools and data.

After di lesson about di main concepts, di getting-started lessons go guide you
make you build server and client. Software development kit (SDK) dey provide
libraries and examples for working with MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Di [first-server lesson](../03-GettingStarted/01-first-server/README.md) na
di hands-on place to start after di main concepts. Di
[practical implementations](../04-PracticalImplementation/README.md) na
optional reference for later. Follow setup and compatibility
guidance for each lesson; SDK version alone no guarantee say e compatible with protocol.

## Examples of how to use MCP

MCP dey let AI applications use different tools and data:

| Application | Description |
| --- | --- |
| Business information | Find information inside approved business systems |
| Tasks wey get many steps | Join permitted tools together to complete task |
| Text, image, and audio apps | Work with types of content wey dem support |
| Current data | Get recent information from data source |

### Shared interface, no be model API

USB-C comparison dey help explain shared interface, but e get
limits. MCP dey standardize communication between application clients and servers,
no be how language model dey create answer or how every service dey work. Server
still need code to connect to im data source, and host still need to
connect to language model, check im permissions, and support di same MCP
version as im servers.

Server fit provide plenty tools. Each tool get name, description, and
input schema (description of di information wey e expect). Compatible
client fit list di tools and request make server run one. Tool na one
operation wey server dey provide, e no be another name for di server.

### Access to information

Server fit also make information available to application. For example,
server fit let application find documents inside company library. Another
server fit provide tools for sending email or updating records. Client fit read
document as resource or ask server to run search tool; resources and
tools na different features.

After dem set up server and approve am for use, host fit find out which
features e dey provide and list tools or resources wey dem allow through standard
format. Configuration, sign-in details, user approval, or supported model fit
still dey necessary. Descriptions and content wey dem return na untrusted data, no be
permission to override host rules.

Di diagram wey follow dey show application wey dey use two servers for different
information and operations.

### Example: application wey get two servers

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Text alternative:** User ask di application question. Di application
dey use model connection for AI model and separate MCP clients for two
servers. Each server fit provide information and tools. Di application
dey control which results to share with di model.

Host dey join permitted tools and data from plenty servers. MCP no dey
automatically connect servers to each other. Server fit also use MCP
client to connect to another server, but e need im own setup,
sign-in details, permissions, and security checks.

Joining servers no dey join their permissions. Give each connection only
di access wey e need. No ever pass one service access token (na credential wey
dey prove say person get access) to another service.

### Optional: extra input during tool call

Dis optional example add more detail to di additional-input feature above. If
server no fit finish operation without more information, e go ask host
for am. Host go decide whether to ask di user and whether di answer dey
allowed. Host go then send new request to server. Server go return
di result to host, wey go decide wetin information to share with di model.

## Practical benefits and limits

MCP fit help application to:

- **Find current information**: Models fit use information from source wey dey outside
  their training data.
- **Use specialized operations**: Models fit ask tools to do tasks wey dem no fit
  do by themselves.
- **Use extra context**: Information wey dem find fit help answer question,
  but e fit no complete, e fit no correct, or e fit get bad intent, so dem need check am.
- **Control shared data**: Host fit limit di data wey go reach model.
  MCP by itself no guarantee privacy or stop sensitive data from entering
  prompts, logs, or tool results

## Optional hands-on: run local calculator server

Di thought exercise below no need any software. If you wan see MCP
client communicate with real server, run di repository Python calculator
test. Di test go start di server as local process, check im protocol
support, and call im calculator tools through standard input and output
(stdio). E no dey call cloud service or need API key. Di server
source and im tests dey inside
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requirements:** Local copy of dis repository, CPython 3.13.17, and
internet connection to download packages. Download and extract di repository,
or use checkout wey you don get. For dese commands, di repository root na di
folder wey get `03-GettingStarted`pyproject.toml
; start from there. Di example lock Python
MCP SDK to version 2.3.0. Dese commands go create virtual environment inside
di sample folder, so packages no go install inside your system Python. You

1. no need activate di environment or start di server by yourself.
   Change go di sample folder and check say Python don install. Di version `Python 3.13.17`.
2. command suppose show
   Create isolated environment, install di sample and test dependencies,

**and run di test. (PowerShell):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Windows (Bash):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**macOS and Linux:** Expected result `1 passed`Pytest go report
. Di test confirm say di `2026-07-28`client discover di server support for MCP, then e call di
calculator tools to check say addition, subtraction, multiplication, and
division dey give di results we expect, and say division by zero dey return error.

**Troubleshooting:** If Python show different version, install CPython
3.13.17 and use dat interpreter to create di environment. If you see
`ModuleNotFoundError` for `mcp` or `pytest`, run di `pip install` command
wey dey above again, then run di test wit di Python executable wey dey inside di same virtual environment.
If you no fit find di sample folder, go back to di repository root
and try again. If test fail, e go show di assertion or server error wey need
attention; no count am as test wey pass.

## Exercise: follow one request

You no need software or account for dis exercise. Imagine say you ask one assistant
to calculate `12 + 8`. E host get access to one calculator MCP server.

1. Identify di host, di client, di server, and di model for dis situation.
2. Follow di request from di user's question reach di answer. Who dey decide
   whether di calculation wey dem propose go run?
3. If di server still get one tool wey dey delete file, make model suggestion
   alone give permission for dat action?

### Check wetin you understand

1. Di assistant application na di **host**. E MCP **client** dey send
   requests go di calculator **server**. Di language **model** dey understand
   di question and fit suggest di calculation.
2. Di host dey give di model descriptions of tools wey e fit use. If di model
   suggest make calculation, di host dey check policy and any approval wey dem need,
   then e client dey send di request go di server. Di server dey return di `20`;
   result wey di host fit give di model and use show di answer. Dem no actually run server
   for dis thinking exercise.
3. No. Di host gats enforce e policy and get any approval wey dem need; di
   server dey enforce access control by itself too. Treat tool results as
   data wey you no trust, no be instruction to dodge dose checks.

If you mix up di client and server, go through [MCP architecture](#mcp-architecture)
again and read di text alternative wey dey after di diagram. If you no sure about
approval, check [How an MCP request works](#how-an-mcp-request-works).

## Important points

Na dis be di main points to remember wen you dey use MCP:

- **MCP** dey standardize how application clients dey communicate wit servers wey
  dey offer tools and data; model integration na separate matter
- E dey make am easier to **add tools and data** to one application
- E dey use **messages wey consistent** for communication
- E dey allow applications **use compatible servers again** for more tasks

## Other resources

- [MCP GitHub Repository](https://github.com/modelcontextprotocol)

## Continue di journey

Previous: [Curriculum overview](../README.md) · Next:
[Core concepts](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->