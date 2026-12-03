# Run the MCP App sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Install 

1. Navigate to the *my-app* folder
1. Run `npm ci` to install the locked frontend and backend dependencies.

Verify the backend compiles by running:

```sh
npx tsc --noEmit
```

There should be no output if everything is fine.

## Run backend

> `npm start` runs two processes with the `concurrently` package: Vite rebuilds the app UI (`mcp-app.html`) on changes, and `tsx` runs the server (`main.ts`). `concurrently` and `cross-env` are cross-platform, so this also works on Windows:

```json
{
  "scripts": {
    "start": "concurrently \"cross-env NODE_ENV=development INPUT=mcp-app.html vite build --watch\" \"tsx watch main.ts\""
  }
}
```

This app has two parts, a backend part and a host part.

Start the backend by calling:

```sh
npm start
```

This starts the backend on `http://127.0.0.1:3001/mcp`. It exposes `get-time`, `get-faq`, `play-rps`, `get-app-info`, `simple-click`, and the application tool named `ping` (not the removed protocol ping method). All but `ping` link to a UI resource (`ui://...`) that a host renders.

The sample is loopback-only and allows browser origins `http://127.0.0.1:8080` and `http://localhost:8080`. Don't make a forwarded port public. A remote deployment needs explicit trusted Host/Origin settings, HTTPS, and authentication; deployment is not part of this local exercise.

## Choice -1 Test the app in Visual Studio Code

To test the solution in Visual Studio Code, do the following:

- Add a server entry to `mcp.json` like so:

    ```json
    {
        "servers": {
            "my-mcp-server-7178eca7": {
                "url": "http://localhost:3001/mcp",
                "type": "http"
            }
        },
        "inputs": []
    }
    ```

1. Click the "start" button in *mcp.json*
1. Make sure a chat window is open and type `get-faq`, you should see a result like so:

    ![Visual Studio Code MCP Apps](../../assets/vscode-ui.png)

## Choice -2- Test the app with a host

This lesson includes a copy of the basic host from <https://github.com/modelcontextprotocol/ext-apps> in [*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/). It installs and builds on its own, so you don't need to clone the upstream repo. That repo contains more hosts if you want to try others.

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

    This serves the host on `http://localhost:8080` (and its sandbox on port 8081). Open it in your browser; it connects to the backend at `http://localhost:3001/mcp` and you should see the app running like so:

    ![App running](../../assets/mcp-app.png)

The included host pins `2026-07-28` and doesn't retry with a legacy SSE transport. Use Node.js 26.14.0 LTS and an MCP Apps host that supports this protocol revision.

## Test out the app

Try the app in the following way:

- Select "Call Tool" button and you should see the results like so:

    ![Tool result](../../assets/tool-result.png)

Great, it's all working.

## Check your understanding

Does the local app example provide production authentication? No. It binds to
loopback and needs additional controls before remote deployment.

## What's next

Review the [basic host](../../ext-apps/examples/basic-host/README.md) to learn
how it renders app interfaces.
