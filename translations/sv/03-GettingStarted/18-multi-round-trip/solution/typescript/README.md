# Indata med flera rundresor i TypeScript

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig typade hjälpverktyg för elicitering, signerat tillstånd, explicit användarinmatning och ett nytt försök
med ett nytt ID. Läs om [gränserna för identitet och återuppspelning](../../README.md#protect-continuation-state).

## Förkunskaper och konfiguration

Använd Node.js 26.14.0 och Python 3.13.17 för testköraren som använder standardbiblioteket.
I den här katalogen:

```powershell
npm ci
npm run build
```

modulär klient/server/kärnpaketen är låsta till 2.4.0, Node-adaptern till
2.1.2, Zod till 4.6.7 och TypeScript till 6.0.3. Den lägsta SDK-versionen som stöds
är 2.0.0; det här exemplet använder det nyare målet för kodförvaret.

Åsidosättningen `cross-spawn` låser fast upstream-utgåvans commit för 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i enlighet med kodförvarets konvention
för det korrigerade Windows-beroendet för processstart. npm verifierar arkivets integritet i
låsfilen; någon förbikoppling av TLS behövs inte.

## Kör

```powershell
npm run client
```

Förvänta dig `input_required: original request has ended`. Skriv `brief` när
du blir ombedd. Objektets `complete:` innehållsarray innehåller `brief note about MCP`.
Upprepa med `decline` eller `cancel`; förvänta dig ett felresultat utan någon notering.

För HTTP ska servern fortsätta köras:

```powershell
npm start -- --http
```

I en annan terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interaktionen är densamma. Stoppa servern med Ctrl+C.

## Verifiera

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Förvänta dig fem godkända tester och `preview_note` verktyget. Testerna startar och stoppar
sina egna servrar. Inspector kontrollerar upptäckten; SDK-klienttesterna provar
hela rundresan. Se [API-källor och belägg](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->