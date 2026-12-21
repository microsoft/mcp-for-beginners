# Assignment for di Rock-paper-scissors App

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis na stdio starter, no be set of files wey you go copy enter another project.

## Wetin you go learn

Extend how MCP App dey present result from tool.

## Wetin you need first

Go over di [MCP Apps lesson](../../README.md) and use Node.js 26.14.0 LTS
wey get full repository clone.

## Build and run am

From dis directory:

```sh
cd my-app
npm ci
npm run build
```

From `my-app`, set up modern MCP Apps-capable host make e start di server
with `node --import tsx main.ts`, or use Inspector make e start and call am:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Di result dey show win, loss, or tie; di server dey choose randomly.
Di host or Inspector dey start di server through standard input and output
(stdio), so no run another separate `npm start` for dat connection.

## Extend di app

Di `play-rps` tool dey link to di bundled `ui://get-time/mcp-app.html` resource.
Extend how di result dey show inside `src/mcp-app.ts`, then build am again. Use di
[complete HTTP example](../../code/typescript/README.md) to connect di
browser host wey dey inside, instead of setting up desktop stdio host.

## How to solve problems

If di UI resource no fit load, build am again from `my-app` to generate its HTML.
If Inspector no fit install from your registry, see di
[alternative wey build from source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Check wetin you don understand

Dis stdio starter get browser host inside? No. Use di HTTP
example and its host to test am for browser.

## Summary

Di host dey render app resource wey link to di `play-rps` tool.

## Wetin to do next

Compare your changes with di [complete HTTP example](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->