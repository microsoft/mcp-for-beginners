# Run the MCP App sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a local MCP server that provides interactive app interfaces to a compatible
host.

## What you'll learn

Start the server, connect a host, and inspect a tool result and its interface.

## Prerequisites

Complete the [MCP Apps lesson](../../README.md), use Node.js 26.14.0 LTS, and
start from a full repository clone. You'll need VS Code with Copilot or the
included basic host and a browser.

## Install

1. Navigate to the *my-app* folder
1. Run `npm ci` to install the locked frontend and backend dependencies.

Build the backend declarations and frontend UI before starting the server:

```sh
npm run build
```

The build type-checks the backend and writes the UI bundle to `dist/mcp-app.html`.
Generated output isn't committed. Run `npm test` to rebuild and exercise the
server without a UI-capable host.

## Run backend

`npm start` runs two processes: Vite rebuilds the app UI (`mcp-app.html`)
on changes, and `tsx` runs the server (`main.ts`). The script also works on
Windows.

This app has two parts, a backend part and a host part.

Start the backend by calling:

```sh
npm start
```

This starts the backend on `http://127.0.0.1:3001/mcp`. It exposes `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, and the application
tool named `ping` (not the removed protocol ping method). All but `ping`
link to a UI resource (`ui://...`) that a host renders.

The sample is loopback-only and allows browser origins `http://127.0.0.1:8080`
and `http://localhost:8080`. Don't make a forwarded port public. A remote
deployment needs explicit trusted Host/Origin settings, HTTPS, and
authentication; deployment isn't part of this local exercise.

## Option 1: Test the app in Visual Studio Code

With the backend running, select **Copilot** as the VS Code session target.
Run **MCP: Add Server**, choose **HTTP**, and enter
`http://127.0.0.1:3001/mcp`. Name the server, choose **Global** >
**Copilot Global**, and review any trust prompts.

Ask Copilot to use the server's `get-faq` tool and inspect the tool result.
An MCP Apps-capable host can render the associated interface, like this
earlier VS Code example:

![FAQ interface showing a warranty response and a query field.](../../../../../../translated_images/en/vscode-ui.f2771dcfce25ca0f.webp)

## Option 2: Test the app with a host

This lesson includes a copy of the basic host from
<https://github.com/modelcontextprotocol/ext-apps> in
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
It installs and builds on its own, so you don't need to clone the upstream
repo. That repo contains more hosts if you want to try others.

Keep the backend from the previous step running, then in a separate terminal:

1. Navigate to *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Install dependencies:

    ```sh
    npm ci
    ```

1. Build and start the host:

    ```sh
    npm start
    ```

    This serves the host on `http://localhost:8080` (and its sandbox on port
    8081). Open it in your browser; it connects to the backend at
    `http://127.0.0.1:3001/mcp`. The host shows a server and tool selector:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/en/mcp-app.50dd20a779bea32f.webp)

The included host pins `2026-07-28` and doesn't retry with a legacy SSE
transport. Use Node.js 26.14.0 LTS and an MCP Apps host that supports this
protocol revision.

## Test out the app

Try the app in the following way:

- Select the **Call Tool** button with `get-time` selected. The returned
  timestamp varies:

    ![Tool result displaying a timestamp and a loading indicator for the interface.](../../../../../../translated_images/en/tool-result.cfec4814ce8e0146.webp)

Check the tool result and the rendered interface before continuing.

## Troubleshooting

If the host can't connect, check that the backend is still running at
`http://127.0.0.1:3001/mcp`. If the interface doesn't appear, confirm that
your host supports MCP Apps and inspect the tool result.

## Check your understanding

Does the local app example provide production authentication? No. It binds to
loopback and needs additional controls before remote deployment.

## Summary

An MCP Apps host can render the UI resource associated with a tool.

## What's next

Review the [basic host](../../ext-apps/examples/basic-host/README.md) to learn
how it renders app interfaces.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->