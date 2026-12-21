# Kivi-paber-käärid rakenduse ülesanne

See õppetund järgib [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on stdio algmall, mitte failikogum, mida mõnda teise projekti kopeerida.

## Mida õpid

MCP rakenduses tööriistatulemuse esituse laiendamine.

## Eeldused

Vaadake üle [MCP Apps õppetund](../../README.md) ja kasutage Node.js 26.14.0 LTS-i
koos kogu hoidla klooniga.

## Ehitamine ja käivitamine

Sellest kataloogist:

```sh
cd my-app
npm ci
npm run build
```

Käitage käsuga `my-app`tänapäevane MCP Appsiga ühilduv host serveri käivitamiseks
Käsuga `node --import tsx main.ts`, või kasutage serveri käivitamiseks ja selle tööriista kutsumiseks Inspectorit:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Tulemus näitab võitu, kaotust või viiki; serveri valik on juhuslik.
Host või Inspector käivitab serveri standardse sisendi ja väljundi kaudu
(stdio), seega ärge käivitage selle ühenduse jaoks eraldi `npm start` selle ühenduse jaoks.

## Rakenduse laiendamine

Tööriist `play-rps` viitab komplektis olevale `ui://get-time/mcp-app.html` ressursile.
Laiendage tulemuse esitust failis `src/mcp-app.ts`, seejärel ehitage uuesti. Kasutage
[täielikku HTTP näidet](../../code/typescript/README.md) kaasasoleva
brauseri hostiga ühenduse loomiseks, selle asemel et seadistada töölaua stdio host.

## Tõrkeotsing

Kui kasutajaliidese ressurssi ei saa laadida, ehitage uuesti kataloogist `my-app` HTML-i loomiseks.
Kui Inspector ei saa teie registrist installida, vaadake
[lähtekoodist ehitamise alternatiivi](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Kontrolli oma arusaamist

Kas see stdio algmall sisaldab brauseri hosti? Ei. Kasutage lingitud HTTP
näidet ja selle hosti brauseris testimiseks.

## Kokkuvõte

Host renderdab tööriistaga seotud rakenduse ressursi `play-rps` tööriistaga.

## Järgmisena

Võrrelge oma muudatusi [täieliku HTTP näitega](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->