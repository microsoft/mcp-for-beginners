# Lab 3: Build and debug weather server

Publish one typed weather tool, resource, and prompt wit MCP SDK **2.3.0**,
then check how dem dey behave over stdio and Streamable HTTP.
Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Level:** Intermediate. **Time:** 45–90 minutes, no include setup, downloads,
and cloud provisioning.

## Wetin you go learn

- Declare input limits and structured tool outputs.
- Know di difference between tool execution errors and JSON-RPC protocol errors.
- Expose one resource and prompt alongside one tool.
- Debug one current-protocol server without di legacy handshake.
- Connect one compatible desktop host without assuming say generated Toolkit files dey available.

## Wetin you need before you start

Complete [Lab 2](../lab2/README.md). Use CPython **3.13.17**, if you want
debugpy **1.8.22**, and Inspector if you want **2.18.0** wit Node.js **26.14.0 LTS**.
All install/run commands dey for di [weather sample README](code/weather_mcp/README.md).

## Check di server

One MCP **tool** dey run one operation, one **resource** dey provide data wey URI identify, and one
prompt **dey** one message template wey you fit reuse. Schema describe
di fields and limits wey client fit inspect before e call one tool.

Open [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` na di high-level server class for SDK 2.x; e replace di 1.x
`FastMCP` name. Di `get_weather` function accept one location wey get limit and no fit empty
and return one Pydantic `Weather` model. Di SDK dey generate both input
and output schemas and dey produce `structuredContent`.

Di tool dey return fixed teaching data instead of random forecast.
E `source` field dey show say di result no be live weather. Empty or whitespace-only
locations dey cause errors; dem no dey return error as successful string.

Di `weather://guide` resource explain dis limitation. Di `weather_report`
prompt dey ask di model to disclose am. List and call all three capability types
wit Inspector; no mistake prompt template for instruction to run
tool automatically.

## Run and connect

Follow [sample setup](code/weather_mcp/README.md#install-and-run).
Di entry point support `stdio`, `http`, and di `streamable-http` alias.
HTTP dey listen for `http://127.0.0.1:3001/mcp`, wit clear Host/Origin checks,
JSON responses, and stateless requests.

Inside current-protocol Toolkit Agent Builder, add dis endpoint as custom
Streamable HTTP MCP server and select one model deployment wey dey available. Ask:
`What does the Seattle weather fixture say, and is it a live forecast?`
Check say di answer disclose say di data na synthetic.

If you no get approved deployment, skip Agent Builder and use
Inspector or di automated tests wey dey below. Di sample no provide
automatic Agent Builder launch profile.

## Debug and check

Use [Inspector source setup and CLI commands](../inspector/README.md).
Find di server, list tools/resources/prompts, call `get_weather`, read
`weather://guide`, and retrieve `weather_report` wit one location argument.
Check di structured tool content and cache hints wey dey available. Inspector CLI
fit leave out di wire envelope `resultType: "complete"`.
For Seattle, expect `temperature_c` 21, `condition` `Sunny`, and one `source`
wey show say di result na teaching fixture. Di same values no be
forecast for any city.

Di [sample debugging instructions](code/weather_mcp/README.md#debug-and-test)
dey start debugpy for loopback only. Set breakpoint inside `get_weather`, attach
VS Code, and call am from your client. Say debugger process don start no
mean say visual host don connect.

From di module-root validation environment, run:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Dis na real SDK routes, no be calls to di Python function alone. Tests dey check
current metadata and routing headers, resources/prompts, invalid inputs,
missing-resource error `-32602`, and separate HTTP requests without
initialization or session ID.

## Check and solve wahala

Why expose both tool and resource? Di tool dey return structured
observation for one location; di resource dey explain how to understand am. Di
prompt na template and e no call di tool by itself. Empty location na
error, no be forecast.

If HTTP port dey busy or Inspector no fit connect, stop di other listener
and check di URL and transport for di
[sample troubleshooting](code/weather_mcp/README.md#troubleshooting).

You don explore all three capability types and wetin dem fit do. Go back to
[di lesson before dis one: Lab 2](../lab2/README.md), or continue go
[Lab 4: Automate one development workflow](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->