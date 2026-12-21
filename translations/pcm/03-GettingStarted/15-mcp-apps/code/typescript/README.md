# Run di MCP App sample

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run one local MCP server wey dey provide interactive app interfaces to one compatible
host.

## Wetin you go learn

Start di server, connect one host, and check one tool result and im interface.

## Wetin you need before you start

Complete di [MCP Apps lesson](../../README.md), use Node.js 26.14.0 LTS, and
start from one full repository clone. You go need VS Code with Copilot or di
basic host wey dey inside and one browser.

## Install

1. Go to di *my-app* folder
1. Run `npm ci` make you install di locked frontend and backend dependencies.

Build di backend declarations and frontend UI before you start di server:

```sh
npm run build
```

Di build dey type-check di backend and write di UI bundle to `dist/mcp-app.html`.
Generated output no dey committed. Run `npm test` make you build am again and test di
server without host wey fit show UI.

## Run di backend

`npm start` dey run two processes: Vite dey rebuild di app UI (`mcp-app.html`)
when changes happen, and `tsx` dey run di server (`main.ts`). Di script dey work for
Windows.

Dis app get two parts: one backend part and one host part.

Start di backend by calling:

```sh
npm start
```

Dis go start di backend for `http://127.0.0.1:3001/mcp`. E dey expose `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, and di application
tool wey dem call `ping` (no be di protocol ping method wey dem don remove). Everything except `ping`
dey link to one UI resource (`ui://...`) wey host go render.

Di sample na loopback-only, and e dey allow browser origins `http://127.0.0.1:8080`
and `http://localhost:8080`. No make forwarded port public. One remote
deployment need explicit trusted Host/and Origin settings, HTTPS, plus
authentication; deployment no dey part of dis local exercise.

## Option 1: Test di app for Visual Studio Code

As di backend dey run, choose **Copilot** as di VS Code session target.
Run **MCP: Add Server**, choose **HTTP**, and enter
`http://127.0.0.1:3001/mcp`. Give di server name, choose **Global** >
**Copilot Global**, and check any trust prompts.

Ask Copilot make e use di server `get-faq` tool and check di tool result.
One host wey fit handle MCP Apps fit render di interface wey dey associated, like dis
earlier VS Code example:

![FAQ interface wey dey show one warranty response and one query field.](../../../../../../translated_images/pcm/vscode-ui.f2771dcfce25ca0f.webp)

## Option 2: Test di app wit one host

Dis lesson get one copy of di basic host from
<https://github.com/modelcontextprotocol/ext-apps> wey dey inside
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
E dey install and build by itself, so you no need clone di upstream
repo. Dat repo get more hosts if you wan try oda ones.

Keep di backend from di previous step dey run, then open one separate terminal:

1. Go to *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Install di dependencies:

    ```sh
    npm ci
    ```

1. Build and start di host:

    ```sh
    npm start
    ```

    Dis go serve di host for `http://localhost:8080` (and im sandbox for port
    8081). Open am for your browser; e go connect to di backend for
    `http://127.0.0.1:3001/mcp`. Di host dey show one server selector and tool selector:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/pcm/mcp-app.50dd20a779bea32f.webp)

Di host wey dey inside dey pin `2026-07-28` and e no dey retry wit legacy SSE
transport. Use Node.js 26.14.0 LTS and one MCP Apps host wey support dis
protocol revision.

## Test di app

Try di app dis way:

- Choose di **Call Tool** button wit `get-time` selected. Di result wey e return
  get timestamp wey dey change:

    ![Tool result wey dey show one timestamp and one loading indicator for di interface.](../../../../../../translated_images/pcm/tool-result.cfec4814ce8e0146.webp)

Check di tool result and di interface wey e render before you continue.

## Troubleshooting

If di host no fit connect, check say di backend still dey run for
`http://127.0.0.1:3001/mcp`. If di interface no show, make sure say
your host dey support MCP Apps and check di tool result.

## Check wetin you don understand

Di local app example dey provide authentication for production? No. E dey bind to
loopback and e need extra controls before remote deployment.

## Summary

One MCP Apps host fit render di UI resource wey dey associated wit one tool.

## Wetin next

Review di [basic host](../../ext-apps/examples/basic-host/README.md) make you learn
how e dey render app interfaces.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->